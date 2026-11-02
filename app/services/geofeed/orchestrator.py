"""Collection orchestrator for geofeed pipeline."""

from __future__ import annotations

import logging
from dataclasses import replace
from pathlib import Path
import json
from datetime import datetime, timedelta, timezone
import re
from typing import Any
from urllib.parse import urlparse

from app.core.progress import progress_bar
from app.services.llm.client import LLMClient
from app.services.llm.prompts import geofeed as geofeed_prompts
from app.services.geofeed.analysis import NOT_SPECIFIED, analyze, assess, decision, headline_key, is_on_topic, sort_key, split_publisher
from app.services.geofeed.classifier import classify_domain, escalation_score, infer_event_type, summary_metrics
from app.services.geofeed.comparator import attach_comparison_flags, changed_count
from app.services.geofeed.config import GeoFeedConfig
from app.services.geofeed.history import compare_with_history
from app.services.geofeed.rss_client import GeoFeedEntry, fetch_entries
from app.services.geofeed.stories import group_stories
from app.reporting.builders.pdf_layout import organization_name
from app.storage.repository import Repository
from app.storage.run_windows import collection_window_hours
from app.utils.healthcare_relevance import compute_financial_relevance, compute_healthcare_relevance


CATEGORY = "geofeed"
_SIGNAL_DOMAINS = {"naval": "maritime", "blockade": "maritime", "air": "air", "airspace": "air", "strike": "", "ground": "land"}
_MAX_OTHER_HEADLINES = 8  # of one story, given to the LLM as extra evidence


def collect(
    config: dict[str, Any],
    logger: logging.Logger,
    run_dir: Path | None = None,
    repository: Repository | None = None,
) -> dict[str, Any]:
    """Run geofeed collection and scoring using geofeed-only sources."""
    cfg = GeoFeedConfig.from_app_config(config)
    active_profile = _active_profile_name(config)
    end = datetime.now(timezone.utc)
    requested_hours = cfg.lookback_hours
    cfg = replace(cfg, lookback_hours=collection_window_hours(repository, CATEGORY, requested_hours, end, max_hours=cfg.catch_up_max_hours))
    start = end - timedelta(hours=cfg.lookback_hours)
    if cfg.lookback_hours != requested_hours:
        logger.info("GeoFeed: window extended to %s hours to cover the time since the last finished run", cfg.lookback_hours)
    progress_bar(0, 100, prefix="GeoFeed", status="initializing")
    progress_bar(100, 100, prefix="GeoFeed", status="initializing done")

    logger.info("GeoFeed: fetching RSS feeds=%s", len(cfg.rss_feeds))
    total_feeds = max(len(cfg.rss_feeds), 1)
    progress_bar(0, total_feeds, prefix="GeoFeed", status=f"fetching RSS feeds 0/{len(cfg.rss_feeds)}")
    feed_health: list[dict[str, Any]] = []
    feed_entries = fetch_entries(
        cfg.rss_feeds,
        logger,
        cfg.allow_network,
        cfg.max_items_per_feed,
        on_feed_progress=lambda current, total, _feed: progress_bar(
            current,
            total if total > 0 else 1,
            prefix="GeoFeed",
            status=f"fetching RSS feeds {current}/{total}",
        ),
        health=feed_health,
    )
    logger.info("GeoFeed: fetched feed entries=%s", len(feed_entries))
    progress_bar(100, 100, prefix="GeoFeed", status=f"RSS fetch done ({len(feed_entries)} entries)")
    progress_bar(0, 100, prefix="GeoFeed", status="filtering by lookback window")
    filtered = _filter_by_window(feed_entries, start)
    logger.info("GeoFeed: filtered entries in window=%s", len(filtered))
    progress_bar(100, 100, prefix="GeoFeed", status=f"filtering done ({len(filtered)} kept)")
    progress_bar(0, 100, prefix="GeoFeed", status="relevance filtering")
    relevant, excluded = _filter_non_intel_entries(
        entries=filtered,
        exclude_terms=cfg.relevance_exclude_terms,
        enabled=cfg.relevance_filter_enabled,
    )
    logger.info("GeoFeed: relevance filter kept=%s excluded=%s", len(relevant), len(excluded))
    if excluded:
        for term, title in excluded[:15]:
            logger.info("GeoFeed: excluded non-intel entry term=%s title=%s", term, title[:160])
    filtering = {"fetched": len(feed_entries), "in_window": len(relevant) + len(excluded), "excluded_terms": len(excluded)}
    filtered, filtering["duplicates"] = _dedupe(relevant)
    on_topic = [entry for entry in filtered if is_on_topic(_entry_text(entry))]
    filtering["off_topic"] = len(filtered) - len(on_topic)
    stories = group_stories(on_topic, _headline)
    filtering["same_story"] = len(on_topic) - len(stories)
    filtering["analysed"] = len(stories)
    logger.info(
        "GeoFeed: removed duplicates=%s off-topic=%s; merged same-story reports=%s; analysing=%s",
        filtering["duplicates"],
        filtering["off_topic"],
        filtering["same_story"],
        len(stories),
    )
    progress_bar(100, 100, prefix="GeoFeed", status=f"relevance filter done ({len(stories)} stories)")
    organization = organization_name(config)

    enriched: list[dict[str, Any]] = []
    llm_enriched = 0
    llm_failures = 0
    llm_client = _llm_client_from_config(config)
    progress_bar(0, 100, prefix="GeoFeed", status="running LLM preflight")
    llm_client.ensure_ready()
    logger.info("GeoFeed: LLM preflight OK provider=%s model=%s", llm_client.provider, llm_client.model)
    progress_bar(100, 100, prefix="GeoFeed", status="LLM preflight done")
    _write_partial_snapshot(
        run_dir=run_dir,
        repository=repository,
        payload=_build_payload(
            generated_at=end,
            start=start,
            cfg=cfg,
            feed_entries=feed_entries,
            items=[],
            llm_enriched=llm_enriched,
            comparison_markdown=None,
            comparison_error=None,
            progress={"processed": 0, "total": len(stories)},
            filtering=filtering,
        ),
    )

    progress_bar(0, max(len(stories), 1), prefix="GeoFeed", status=f"LLM enrichment 0/{len(stories)}")
    llm_start = datetime.now(timezone.utc)
    for index, story in enumerate(stories, start=1):
        entry = _lead_report(story)
        _render_entry_progress(index - 1, len(stories), llm_start, entry.title or "Untitled")
        headline, feed_summary, publisher = _report_parts(entry)
        reports = _story_reports(story)
        # Every outlet's headline is evidence: one names the attacker, another the place or the toll.
        evidence = _story_text(story, headline, feed_summary)
        text = f"{headline}\n{evidence}".strip()
        score, reasons = escalation_score(text, cfg.signal_weights, cfg.amplifiers, cfg.dampeners)
        prompt = geofeed_prompts.build_assessment_prompt(
            headline,
            text,
            organization=organization,
            profile_context=active_profile,
        )
        llm_summary: dict[str, Any] | None = None
        try:
            llm_summary = llm_client.generate_json(prompt=prompt, schema="json", temperature=0.0)
            if isinstance(llm_summary, dict):
                llm_enriched += 1
            else:
                llm_summary = None
        except Exception as exc:
            llm_failures += 1
            logger.warning(
                "GeoFeed: LLM enrichment failed for entry %s/%s (%s): %s",
                index,
                len(stories),
                (entry.title or "untitled")[:120],
                exc,
            )
            _append_llm_failure(
                run_dir=run_dir,
                entry=entry,
                error=str(exc),
                index=index,
                total=len(stories),
            )

        analysis = analyze(headline, evidence, llm_summary, headlines=[report["title"] for report in reports])
        actors = [name for name in (analysis["aggressor"], analysis["target"]) if name != NOT_SPECIFIED]
        signal_domains = {_SIGNAL_DOMAINS[signal["type"]] for signal in analysis["war_signals"]} - {""}

        record = {
            "title": entry.title,
            "url": entry.url,
            "source": entry.feed,
            "source_feed": entry.feed,
            "source_verified": _is_verified_source(entry.url, entry.feed, cfg.rss_feeds),
            "published": entry.published.isoformat() if entry.published else None,
            "domain": ("multi" if len(signal_domains) > 1 else signal_domains.pop()) if signal_domains else classify_domain(text),
            "event_type": analysis["event"] if analysis["event"] != "other" else infer_event_type(text),
            "score": round(score, 2),
            "risk_level": analysis["risk_level"],
            "decision": decision(analysis["cba"]["level"], analysis["risk_level"]),
            "signals": reasons,
            "publisher": publisher,
            "feed_summary": feed_summary,
            "reports": reports,
            "report_count": len(reports),
            "summary": analysis["summary"] or feed_summary or headline or NOT_SPECIFIED,
            "primary_actors": ", ".join(actors) or ", ".join(analysis["countries"][:3]) or NOT_SPECIFIED,
            "countries_involved": ", ".join(analysis["countries"]) or NOT_SPECIFIED,
            **{key: value for key, value in analysis.items() if key not in {"summary", "risk_level"}},
            "nl_healthcare_relevance": _extract_nl_healthcare_relevance(
                llm_payload=llm_summary,
                profile_name=active_profile,
            ),
            "llm": llm_summary,
        }
        healthcare_relevance = compute_healthcare_relevance(
            profile_name=active_profile,
            title=str(record.get("title") or ""),
            text=text,
            nl_healthcare_relevance=str(record.get("nl_healthcare_relevance") or ""),
            iocs=[],
            vulnerabilities=[],
            threat_actors=[],
            llm_payload=llm_summary if isinstance(llm_summary, dict) else {},
        )
        if isinstance(healthcare_relevance, dict):
            record["healthcare_relevance"] = healthcare_relevance
        financial_relevance = compute_financial_relevance(
            profile_name=active_profile,
            title=str(record.get("title") or ""),
            text=text,
            iocs=[],
            vulnerabilities=[],
            threat_actors=[],
            llm_payload=llm_summary if isinstance(llm_summary, dict) else {},
        )
        if isinstance(financial_relevance, dict):
            record["financial_relevance"] = financial_relevance
        enriched.append(record)
        _append_partial_entry(run_dir=run_dir, record=record)
        _write_partial_snapshot(
            run_dir=run_dir,
            repository=repository,
            payload=_build_payload(
                generated_at=end,
                start=start,
                cfg=cfg,
                feed_entries=feed_entries,
                items=enriched,
                llm_enriched=llm_enriched,
                comparison_markdown=None,
                comparison_error=None,
                progress={"processed": index, "total": len(stories)},
                filtering=filtering,
            ),
        )
        _render_entry_progress(index, len(stories), llm_start, entry.title or "Untitled")
    progress_bar(
        100,
        100,
        prefix="GeoFeed",
        status=f"LLM enrichment done ({llm_enriched} ok, {llm_failures} failed)",
    )

    compared = attach_comparison_flags(sorted(enriched, key=sort_key))
    if not compared:
        compared = [_offline_placeholder(end)]
        _append_partial_entry(run_dir=run_dir, record=compared[0])
    history = compare_with_history(
        compared,
        assess(compared),
        repository.results_root if repository is not None else None,
        now=end,
        exclude_dir=run_dir,
    )

    comparison_markdown = None
    comparison_error = None
    if cfg.compare_enabled:
        progress_bar(0, 100, prefix="GeoFeed", status="running comparison")
        baseline_entries, label = _load_baseline_entries(
            config,
            mode=cfg.compare_mode,
            now=end,
            exclude_day=end.strftime("%Y%m%d"),
            exclude_time=end.strftime("%H%M%S"),
        )
        if baseline_entries:
            anchors = _build_comparison_anchors(compared, baseline_entries, label)
            compare_client = _llm_client_from_config(config)
            comparison_markdown, comparison_error = _generate_comparison_markdown(
                client=compare_client,
                current_entries=_trim_entries_for_prompt(compared),
                baseline_entries=_trim_entries_for_prompt(baseline_entries),
                label=label,
                strict=cfg.compare_strict,
                anchors=anchors,
            )
        else:
            comparison_error = "no_baseline_entries"
        progress_bar(100, 100, prefix="GeoFeed", status="comparison done")
    else:
        progress_bar(0, 100, prefix="GeoFeed", status="comparison skipped")
        progress_bar(100, 100, prefix="GeoFeed", status="comparison skipped")

    payload = _build_payload(
        generated_at=end,
        start=start,
        cfg=cfg,
        feed_entries=feed_entries,
        items=compared,
        llm_enriched=llm_enriched,
        comparison_markdown=comparison_markdown,
        comparison_error=comparison_error,
        progress={"processed": len(compared), "total": len(compared)},
        filtering=filtering,
    )
    payload["sources"]["feed_health"] = feed_health
    payload["history"] = history
    progress_bar(0, 100, prefix="GeoFeed", status="writing outputs")
    _write_partial_snapshot(run_dir=run_dir, repository=repository, payload=payload)
    progress_bar(100, 100, prefix="GeoFeed", status="done")
    return payload


def _entry_text(entry: GeoFeedEntry) -> str:
    """Build model/classifier text from normalized title and summary."""
    parts = [entry.title.strip(), entry.summary.strip()]
    return "\n".join(part for part in parts if part).strip()


def _report_parts(entry: GeoFeedEntry) -> tuple[str, str, str]:
    """(headline, summary, publisher); news aggregators append the publisher to the title and summary."""
    if "news.google." in entry.url:
        return split_publisher(entry.title, entry.summary)
    return entry.title.strip(), entry.summary.strip(), ""


def _headline(entry: GeoFeedEntry) -> str:
    return _report_parts(entry)[0]


def _lead_report(story: list[GeoFeedEntry]) -> GeoFeedEntry:
    """The report that says most about the story, newest first among equals."""
    return max(story, key=lambda entry: (len(_report_parts(entry)[1]), entry.published.timestamp() if entry.published else 0.0))


def _story_text(story: list[GeoFeedEntry], headline: str, summary: str) -> str:
    """The lead's summary and the other outlets' headlines and summaries, each said once."""
    parts = [summary]
    for entry in story:
        other_headline, other_summary, _publisher = _report_parts(entry)
        parts.extend((other_headline, other_summary))
    unique = [part for part in dict.fromkeys(part.strip() for part in parts) if part and part != headline]
    return "\n".join(unique[: _MAX_OTHER_HEADLINES + 1])


def _story_reports(story: list[GeoFeedEntry]) -> list[dict[str, Any]]:
    return [
        {
            "title": _report_parts(entry)[0],
            "url": entry.url,
            "publisher": _report_parts(entry)[2] or (urlparse(entry.url).hostname or "").removeprefix("www."),
            "published": entry.published.isoformat() if entry.published else None,
        }
        for entry in story
    ]


def _filter_by_window(entries: list[GeoFeedEntry], cutoff: datetime) -> list[GeoFeedEntry]:
    """Keep geofeed entries that fall inside time window."""
    output: list[GeoFeedEntry] = []
    for entry in entries:
        if entry.published is None or entry.published >= cutoff:
            output.append(entry)
    return output


def _dedupe(entries: list[GeoFeedEntry]) -> tuple[list[GeoFeedEntry], int]:
    """Keep the first copy of each story; news searches overlap, so one headline often arrives several times."""
    seen: set[str] = set()
    unique: list[GeoFeedEntry] = []
    for entry in entries:
        keys = {key for key in (headline_key(entry.title), entry.url.strip().lower()) if key}
        if keys & seen:
            continue
        seen |= keys
        unique.append(entry)
    return unique, len(entries) - len(unique)


def _filter_non_intel_entries(
    entries: list[GeoFeedEntry],
    exclude_terms: list[str],
    enabled: bool,
) -> tuple[list[GeoFeedEntry], list[tuple[str, str]]]:
    """Remove obvious non-intelligence content (entertainment/sports/etc.)."""
    if not enabled:
        return entries, []

    keep: list[GeoFeedEntry] = []
    excluded: list[tuple[str, str]] = []
    for entry in entries:
        text = _entry_text(entry).lower()
        matched = _match_exclusion_term(text, exclude_terms)
        if matched:
            excluded.append((matched, entry.title or "Untitled"))
            continue
        keep.append(entry)
    return keep, excluded


def _match_exclusion_term(text: str, terms: list[str]) -> str | None:
    """Return first matched exclusion term, using boundary-aware matching."""
    for term in terms:
        normalized = term.strip().lower()
        if not normalized:
            continue
        pattern = r"(?<![a-z0-9])" + re.escape(normalized) + r"(?![a-z0-9])"
        if re.search(pattern, text):
            return normalized
    return None


def _offline_placeholder(now: datetime) -> dict[str, Any]:
    """Create deterministic offline fallback geofeed record."""
    return {
        "title": "Offline placeholder geofeed item",
        "url": "https://example.invalid/geofeed-placeholder",
        "source": "geofeed_stub",
        "source_feed": "geofeed_stub",
        "source_verified": False,
        "published": now.isoformat(timespec="seconds"),
        "domain": "unknown",
        "event_type": "unspecified",
        "score": 0.0,
        "risk_level": "Low",
        "decision": "Monitor",
        "signals": [],
        "summary": "Offline mode is enabled. Set geofeed.allow_network=true to fetch real feeds.",
        "entry_id": "placeholder",
        "status": "new",
        "llm": None,
    }


def _llm_client_from_config(config: dict[str, Any]) -> LLMClient:
    """Create shared LLM client from app config."""
    llm_cfg = config.get("llm", {})
    return LLMClient(
        provider=str(llm_cfg.get("provider", "stub")),
        model=str(llm_cfg.get("model", "local-placeholder")),
        enabled=bool(llm_cfg.get("enabled", False)),
        host=str(llm_cfg.get("host", "http://localhost:11434")),
        timeout_seconds=int(llm_cfg.get("timeout_seconds", 120)),
        num_ctx=int(llm_cfg.get("num_ctx", 12288)),
        num_predict=int(llm_cfg.get("num_predict", 3072)),
        temperature=float(llm_cfg.get("temperature", 0.2)),
    )


def _active_profile_name(config: dict[str, Any]) -> str:
    """Read active source profile name from runtime config metadata."""
    runtime = config.get("runtime")
    if isinstance(runtime, dict):
        value = str(runtime.get("active_profile") or "").strip()
        if value:
            return value
    return "standard"


def _extract_nl_healthcare_relevance(*, llm_payload: dict[str, Any] | None, profile_name: str) -> str:
    """Extract Dutch healthcare relevance only for healthcare profile runs."""
    if str(profile_name).strip().lower() != "healthcare":
        return ""
    if not isinstance(llm_payload, dict):
        return "Not applicable"
    value = str(llm_payload.get("nl_healthcare_relevance") or "").strip()
    return value or "Not applicable"


def _is_verified_source(url: str, feed: str, configured_feeds: list[str]) -> bool:
    """Return True for entries whose URL and feed are structurally valid and configured."""
    feed_ok = feed in configured_feeds
    try:
        parsed = urlparse(url)
        url_ok = parsed.scheme in {"http", "https"} and bool(parsed.netloc)
    except ValueError:
        url_ok = False
    return feed_ok and url_ok


def _build_payload(
    *,
    generated_at: datetime,
    start: datetime,
    cfg: GeoFeedConfig,
    feed_entries: list[GeoFeedEntry],
    items: list[dict[str, Any]],
    llm_enriched: int,
    comparison_markdown: str | None,
    comparison_error: str | None,
    progress: dict[str, int] | None = None,
    filtering: dict[str, int] | None = None,
) -> dict[str, Any]:
    """Build normalized geofeed payload for final and checkpoint writes."""
    items = sorted(items, key=sort_key)
    summary = summary_metrics(items)
    summary["changed"] = changed_count(items)
    summary["llm_enriched"] = llm_enriched
    summary["comparison_enabled"] = cfg.compare_enabled
    summary["comparison_available"] = bool(comparison_markdown)
    summary["records_checked"] = len(items)

    payload: dict[str, Any] = {
        "category": CATEGORY,
        "generated_at": generated_at.isoformat(timespec="seconds"),
        "window": {
            "hours": cfg.lookback_hours,
            "caught_up": cfg.lookback_hours > 24,
            "start": start.isoformat(timespec="seconds"),
            "end": generated_at.isoformat(timespec="seconds"),
        },
        "sources": {
            "rss_feeds": cfg.rss_feeds,
            "network_enabled": cfg.allow_network,
            "fetched_entries": len(feed_entries),
            "filtering": filtering or {},
        },
        "summary": summary,
        "assessment": assess(items),
        "items": items,
        "comparison": {
            "mode": cfg.compare_mode,
            "markdown": comparison_markdown,
            "error": comparison_error,
        },
    }
    if progress is not None:
        payload["progress"] = progress
    return payload


def _append_partial_entry(run_dir: Path | None, record: dict[str, Any]) -> None:
    """Append one processed geofeed entry to JSONL checkpoint file."""
    if run_dir is None:
        return
    path = run_dir / "geofeed.entries.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=True) + "\n")


def _append_llm_failure(
    *,
    run_dir: Path | None,
    entry: GeoFeedEntry,
    error: str,
    index: int,
    total: int,
) -> None:
    """Append one LLM failure row for operational troubleshooting."""
    if run_dir is None:
        return
    path = run_dir / "llm_failures.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    row = {
        "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "index": index,
        "total": total,
        "feed": entry.feed,
        "title": entry.title,
        "url": entry.url,
        "error": error,
    }
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(row, ensure_ascii=True) + "\n")


def _write_partial_snapshot(
    *,
    run_dir: Path | None,
    repository: Repository | None,
    payload: dict[str, Any],
) -> None:
    """Write full in-progress geofeed snapshot for recovery visibility."""
    if run_dir is None:
        return
    path = run_dir / "geofeed.partial.json"
    if repository is not None:
        repository.write_json(path, payload)
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")


def _results_root(config: dict[str, Any]) -> Path:
    """Resolve results root path from app config."""
    base = str(config.get("results", {}).get("base_dir", "results"))
    return Path(base)


def _load_baseline_entries(
    config: dict[str, Any],
    *,
    mode: str,
    now: datetime,
    exclude_day: str,
    exclude_time: str,
) -> tuple[list[dict[str, Any]], str]:
    """Load baseline geofeed entries from latest previous run."""
    root = _results_root(config) / "geofeed"
    if not root.exists():
        return [], "most recent report"

    cutoff = None
    label = "most recent report"
    if mode in {"2d", "7d"}:
        days = int(mode.replace("d", ""))
        cutoff = now - timedelta(days=days)
        label = f"last {days} days"

    candidates: list[Path] = []
    for date_dir in sorted(root.glob("*")):
        if not date_dir.is_dir():
            continue
        if cutoff is not None:
            try:
                dt_day = datetime.strptime(date_dir.name, "%Y%m%d").replace(tzinfo=timezone.utc)
                if dt_day < cutoff:
                    continue
            except ValueError:
                continue
        for time_dir in sorted(date_dir.glob("*")):
            if not time_dir.is_dir():
                continue
            if date_dir.name == exclude_day and time_dir.name == exclude_time:
                continue
            payload = time_dir / "geofeed.json"
            if payload.exists():
                candidates.append(payload)
    if not candidates:
        return [], label

    selected = [sorted(candidates)[-1]] if mode == "latest" else sorted(candidates)
    merged: list[dict[str, Any]] = []
    seen_keys: set[str] = set()
    for path in selected:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            continue
        items = data.get("items", [])
        if not isinstance(items, list):
            continue
        for item in items:
            if not isinstance(item, dict):
                continue
            key = str(item.get("entry_id") or item.get("url") or item.get("title") or "").strip().lower()
            if not key or key in seen_keys:
                continue
            seen_keys.add(key)
            merged.append(item)
    return merged, label


def _count_signal(entries: list[dict[str, Any]], keyword: str) -> int:
    """Count entries whose signals include a keyword."""
    count = 0
    for entry in entries:
        signals = entry.get("signals", [])
        if not isinstance(signals, list):
            continue
        normalized = [str(sig).lower() for sig in signals]
        if any(keyword in sig for sig in normalized):
            count += 1
    return count


def _build_comparison_anchors(current_entries: list[dict[str, Any]], baseline_entries: list[dict[str, Any]], label: str) -> list[str]:
    """Build anchor lines consistent with legacy comparison prompt usage."""
    return [
        f"Counts (current vs {label}): sanctions_tariffs={_count_signal(current_entries, 'sanction')} vs {_count_signal(baseline_entries, 'sanction')}.",
        f"Counts (current vs {label}): maritime_seizure={_count_signal(current_entries, 'seiz')} vs {_count_signal(baseline_entries, 'seiz')}.",
        f"Counts (current vs {label}): war_powers_politics={_count_signal(current_entries, 'war')} vs {_count_signal(baseline_entries, 'war')}.",
        f"Counts (current vs {label}): kinetic_attack={_count_signal(current_entries, 'strike')} vs {_count_signal(baseline_entries, 'strike')}.",
        f"Counts (current vs {label}): shipping_trade={_count_signal(current_entries, 'shipping')} vs {_count_signal(baseline_entries, 'shipping')}.",
    ]


def _trim_entries_for_prompt(entries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Trim entry fields to keep LLM comparison prompts compact."""
    trimmed: list[dict[str, Any]] = []
    for entry in entries:
        if not isinstance(entry, dict):
            continue
        trimmed.append(
            {
                "title": str(entry.get("title", ""))[:260],
                "summary": str(entry.get("summary", ""))[:260],
                "risk_level": entry.get("risk_level"),
                "decision": entry.get("decision"),
                "signals": entry.get("signals", []),
                "domain": entry.get("domain"),
                "event_type": entry.get("event_type"),
                "status": entry.get("status"),
            }
        )
    return trimmed


def _generate_comparison_markdown(
    *,
    client: LLMClient,
    current_entries: list[dict[str, Any]],
    baseline_entries: list[dict[str, Any]],
    label: str,
    strict: bool,
    anchors: list[str],
) -> tuple[str | None, str | None]:
    """Generate robust comparison markdown with repair/retry fallback."""
    schema = {
        "type": "object",
        "properties": {"comparison_markdown": {"type": "string"}},
        "required": ["comparison_markdown"],
        "additionalProperties": False,
    }
    prompt = geofeed_prompts.build_comparison_prompt(
        current_entries=current_entries,
        baseline_entries=baseline_entries,
        label=label,
        strict=strict,
        anchors=anchors,
    )
    payload = client.generate_json(prompt=prompt, schema=schema, temperature=0.0)
    markdown = _extract_comparison_markdown(payload, label)
    if markdown:
        return markdown, None

    repair_prompt = geofeed_prompts.build_comparison_repair_prompt(str(payload), label)
    repaired_payload = client.generate_json(prompt=repair_prompt, schema=schema, temperature=0.0)
    repaired = _extract_comparison_markdown(repaired_payload, label)
    if repaired:
        return repaired, "repaired_from_bad_json"

    retry_prompt = geofeed_prompts.build_comparison_retry_min_prompt(current_entries, baseline_entries, label)
    retry_payload = client.generate_json(prompt=retry_prompt, schema=schema, temperature=0.0)
    retry = _extract_comparison_markdown(retry_payload, label)
    if retry:
        return retry, "retry_from_bad_json"

    # Deterministic fallback keeps reporting usable when LLM fails.
    fallback = _build_comparison_fallback(current_entries, baseline_entries, label)
    return fallback, "fallback_generated"


def _extract_comparison_markdown(payload: dict[str, Any] | None, label: str) -> str | None:
    """Validate and normalize comparison_markdown payload."""
    if not isinstance(payload, dict):
        return None
    text = payload.get("comparison_markdown")
    if not isinstance(text, str):
        return None
    normalized = text.strip()
    if not normalized:
        return None
    if "|" in normalized:
        return None
    lines = [line for line in normalized.splitlines() if line.strip()]
    if any(line.lstrip().startswith("#") for line in lines):
        return None
    lowered = normalized.lower()
    if label.lower() not in lowered:
        return None
    if "aruba" not in lowered and "caribbean" not in lowered:
        return None
    return normalized + "\n"


def _build_comparison_fallback(current_entries: list[dict[str, Any]], baseline_entries: list[dict[str, Any]], label: str) -> str:
    """Build deterministic executive fallback comparison text."""
    cur_count = len(current_entries)
    base_count = len(baseline_entries)
    cur_high = sum(1 for entry in current_entries if str(entry.get("risk_level", "")).lower() == "high")
    base_high = sum(1 for entry in baseline_entries if str(entry.get("risk_level", "")).lower() == "high")
    cur_prepare_or_action = sum(
        1 for entry in current_entries if str(entry.get("decision", "")).lower() in {"prepare", "action required"}
    )
    base_prepare_or_action = sum(
        1 for entry in baseline_entries if str(entry.get("decision", "")).lower() in {"prepare", "action required"}
    )
    paragraphs = [
        f"Compared with {label}, the current geofeed snapshot contains {cur_count} tracked items versus {base_count} baseline items, indicating a {'higher' if cur_count > base_count else 'similar or lower'} volume of monitored developments.",
        f"High-risk signals are {'elevated' if cur_high > base_high else 'not elevated'} in the current set ({cur_high}) relative to the baseline ({base_high}), while operational decisions in Prepare/Action Required are {cur_prepare_or_action} versus {base_prepare_or_action}.",
        "Event-domain distribution remains focused on the same tracked channels, with maritime, air, and land indicators mapped through deterministic scoring and decision rules.",
        "No additional narrative claims are introduced in this fallback path; the comparison is limited to observed counts and explicit classification labels present in stored entries.",
        "Operationally, this fallback should be treated as a stable baseline narrative until LLM-generated comparison text is available again for richer executive context.",
        "From an Aruba/Caribbean perspective, continue monitoring shipping, sanctions, and military-signal shifts because those categories dominate regional risk interpretation in this pipeline.",
    ]
    return "\n\n".join(paragraphs) + "\n"


def _render_entry_progress(current: int, total: int, start_ts: datetime, title: str) -> None:
    """Render per-entry geofeed progress with ETA and current title."""
    now = datetime.now(timezone.utc)
    elapsed = max((now - start_ts).total_seconds(), 0.001)
    remaining = 0.0
    if current > 0 and total > 0:
        remaining = (total - current) * (elapsed / current)
    label = _shorten_label(title, 48)
    status = f"total entries: {current}/{total} | time left: {_format_eta(remaining)} | item: {label}"
    progress_bar(current, total if total > 0 else 1, prefix="GeoFeed", status=status, item=" ".join(title.split()))


def _format_eta(seconds: float) -> str:
    """Format ETA as compact legacy-style string."""
    if seconds <= 0:
        return "ETA 00s"
    mins, secs = divmod(int(seconds), 60)
    hours, mins = divmod(mins, 60)
    if hours:
        return f"ETA {hours}h{mins:02d}m"
    if mins:
        return f"ETA {mins:02d}m{secs:02d}s"
    return f"ETA {secs:02d}s"


def _shorten_label(value: str, limit: int) -> str:
    """Shorten long item labels for terminal progress rendering."""
    text = " ".join(value.split())
    if len(text) <= limit:
        return text
    if limit <= 3:
        return text[:limit]
    return text[: limit - 3] + "..."
