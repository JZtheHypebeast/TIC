"""Collection orchestrator for geofeed pipeline."""

from __future__ import annotations

import logging
from pathlib import Path
import json
from datetime import datetime, timedelta, timezone
from typing import Any
from urllib.parse import urlparse

from app.services.llm.client import LLMClient
from app.services.llm.prompts import geofeed as geofeed_prompts
from app.services.geofeed.classifier import (
    classify_domain,
    decision_label,
    escalation_score,
    infer_event_type,
    risk_level,
    summary_metrics,
)
from app.services.geofeed.comparator import attach_comparison_flags, changed_count
from app.services.geofeed.config import GeoFeedConfig
from app.services.geofeed.rss_client import GeoFeedEntry, fetch_entries
from app.storage.repository import Repository


CATEGORY = "geofeed"


def collect(
    config: dict[str, Any],
    logger: logging.Logger,
    run_dir: Path | None = None,
    repository: Repository | None = None,
) -> dict[str, Any]:
    """Run geofeed collection and scoring using geofeed-only sources."""
    cfg = GeoFeedConfig.from_app_config(config)
    end = datetime.now(timezone.utc)
    start = end - timedelta(hours=cfg.lookback_hours)

    feed_entries = fetch_entries(
        cfg.rss_feeds,
        logger,
        cfg.allow_network,
        cfg.max_items_per_feed,
    )
    filtered = _filter_by_window(feed_entries, start)

    enriched: list[dict[str, Any]] = []
    llm_enriched = 0
    llm_enabled = bool(config.get("geofeed", {}).get("llm_summary_enabled", False))
    llm_client = _llm_client_from_config(config) if llm_enabled else None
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
            progress={"processed": 0, "total": len(filtered)},
        ),
    )

    for index, entry in enumerate(filtered, start=1):
        text = f"{entry.title}\n{entry.summary}".strip()
        score, reasons = escalation_score(text, cfg.signal_weights, cfg.amplifiers, cfg.dampeners)
        risk = risk_level(score)
        llm_summary: dict[str, Any] | None = None
        if llm_client is not None:
            prompt = geofeed_prompts.build_situation_summary_prompt(entry.title, text)
            llm_summary = llm_client.generate_json(prompt=prompt, schema="json", temperature=0.0)
            if isinstance(llm_summary, dict):
                llm_enriched += 1
                risk = str(llm_summary.get("risk_level") or risk)

        record = {
            "title": entry.title,
            "url": entry.url,
            "source": entry.feed,
            "source_feed": entry.feed,
            "source_verified": _is_verified_source(entry.url, entry.feed, cfg.rss_feeds),
            "published": entry.published.isoformat() if entry.published else None,
            "domain": classify_domain(text),
            "event_type": infer_event_type(text),
            "score": round(score, 2),
            "risk_level": risk,
            "decision": decision_label(risk, score),
            "signals": reasons,
            "summary": entry.summary,
            "llm": llm_summary,
        }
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
                progress={"processed": index, "total": len(filtered)},
            ),
        )

    compared = attach_comparison_flags(enriched)
    if not compared:
        compared = [_offline_placeholder(end)]
        _append_partial_entry(run_dir=run_dir, record=compared[0])

    comparison_markdown = None
    comparison_error = None
    if cfg.compare_enabled:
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
    )
    _write_partial_snapshot(run_dir=run_dir, repository=repository, payload=payload)
    return payload


def _filter_by_window(entries: list[GeoFeedEntry], cutoff: datetime) -> list[GeoFeedEntry]:
    """Keep geofeed entries that fall inside time window."""
    output: list[GeoFeedEntry] = []
    for entry in entries:
        if entry.published is None or entry.published >= cutoff:
            output.append(entry)
    return output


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
        temperature=float(llm_cfg.get("temperature", 0.2)),
    )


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
) -> dict[str, Any]:
    """Build normalized geofeed payload for final and checkpoint writes."""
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
            "start": start.isoformat(timespec="seconds"),
            "end": generated_at.isoformat(timespec="seconds"),
        },
        "sources": {
            "rss_feeds": cfg.rss_feeds,
            "network_enabled": cfg.allow_network,
            "fetched_entries": len(feed_entries),
        },
        "summary": summary,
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
