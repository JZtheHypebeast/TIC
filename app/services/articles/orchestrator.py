"""Collection orchestrator for articles pipeline."""

from __future__ import annotations

import logging
import json
import ipaddress
import re
from collections import Counter
from functools import lru_cache
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

from app.core.http import map_concurrently
from app.core.progress import progress_bar
from app.services.llm.client import LLMClient
from app.services.llm.normalizers import normalize_article_payload
from app.services.llm.prompts import articles as article_prompts
from app.services.articles.article_fetcher import fetch_page
from app.services.articles.classifier import (
    HASH_ALGORITHMS,
    _valid_host,
    classify_article,
    compute_priority,
    extract_iocs,
    ioc_boost_score,
    refang,
)
from app.services.articles.cleaner import clean_article_text, find_article_links
from app.services.articles.config import ArticlesConfig
from app.services.articles.dedupe import dedupe_records
from app.services.articles.rss_client import FeedEntry, fetch_entries
from app.storage.repository import Repository
from app.utils.healthcare_relevance import compute_financial_relevance, compute_healthcare_relevance


CATEGORY = "articles"
_MAX_CONSECUTIVE_LLM_FAILURES = 3
_MITRE_STOPWORDS = {
    "attack",
    "technique",
    "tactic",
    "malware",
    "actor",
    "group",
    "against",
    "using",
    "used",
    "from",
    "with",
    "that",
    "this",
    "their",
}
_MITRE_KEYWORD_HINTS: dict[str, tuple[str, ...]] = {
    "T1204": ("user execution", "trick victims", "social engineering", "job lure", "project proposal"),
    "T1574.001": ("dll hijacking", "dll search order hijacking", "msimg32.dll"),
    "T1547.001": ("currentversion\\run", "run\\", "registry key"),
    "T1053.005": ("scheduled task", "schtasks"),
    "T1055": ("injecting", "process injection", "injected into"),
    "T1059.001": ("powershell", "base64-encoded powershell"),
    "T1059.006": ("pythonw.exe", "python-based", "python script", "python backdoor"),
    "T1622": ("isdebuggerpresent", "anti-analysis checks", "debugging is detected"),
    "T1027": ("xor key", "base64", "gzip", "obfuscated"),
    "T1485": ("wipes all", "deletes all top-level directories", "rm -rf /", "--no-preserve-root", "destructive payload"),
    "T1543.002": ("systemd service", "installs it as a systemd service"),
    "T1609": ("daemonset", "kubernetes-native lateral movement"),
    "T1021.004": ("ssh propagation", "stricthostkeychecking+no", "outbound ssh connections"),
}


def collect(
    config: dict[str, Any],
    logger: logging.Logger,
    run_dir: Path | None = None,
    repository: Repository | None = None,
) -> dict[str, Any]:
    """Run articles collection and enrichment using article-only source feeds."""
    cfg = ArticlesConfig.from_app_config(config)
    actor_catalog = _build_actor_alias_catalog(config)
    mitre_catalog = _load_mitre_catalog()
    active_profile = _active_profile_name(config)
    end = datetime.now(timezone.utc)
    start = end - timedelta(hours=cfg.lookback_hours)
    progress_bar(0, 100, prefix="Articles", status="initializing")
    progress_bar(100, 100, prefix="Articles", status="initializing done")

    logger.info("Articles: fetching RSS feeds=%s", len(cfg.rss_feeds))
    total_feeds = max(len(cfg.rss_feeds), 1)
    progress_bar(0, total_feeds, prefix="Articles", status=f"fetching RSS feeds 0/{len(cfg.rss_feeds)}")
    feed_health: list[dict[str, Any]] = []
    feed_entries = fetch_entries(
        cfg.rss_feeds,
        logger,
        cfg.allow_network,
        on_feed_progress=lambda current, total, _feed: progress_bar(
            current,
            total if total > 0 else 1,
            prefix="Articles",
            status=f"fetching RSS feeds {current}/{total}",
        ),
        health=feed_health,
    )
    logger.info("Articles: fetched feed entries=%s", len(feed_entries))
    # Items that all link to one page (e.g. ZDI "upcoming advisories") point at a listing, not an
    # article; their RSS summary is the useful content.
    link_counts = Counter((entry.feed, entry.url) for entry in feed_entries)
    listing_links = {key for key, count in link_counts.items() if count > 1}

    progress_bar(0, 100, prefix="Articles", status="filtering by lookback window")
    filtered = _filter_entries(feed_entries, start, cfg.include_entries_without_date)
    logger.info("Articles: filtered entries in window=%s", len(filtered))
    progress_bar(100, 100, prefix="Articles", status=f"filtering done ({len(filtered)} kept)")

    progress_bar(0, max(len(filtered), 1), prefix="Articles", status=f"building records 0/{len(filtered)}")
    candidate_records: list[dict[str, Any]] = []
    fetch_start = datetime.now(timezone.utc)

    def fetch_entry(entry: FeedEntry) -> tuple[str, list[tuple[str, list[dict[str, Any]] | None]]]:
        # Network only: the article page, then IOCs from the vendor reports it cites.
        is_listing = (entry.feed, entry.url) in listing_links
        raw_body = fetch_page(entry.url, logger) if cfg.allow_network and not is_listing else ""
        cited: list[tuple[str, list[dict[str, Any]] | None]] = []
        if raw_body and cfg.follow_cited_reports and cfg.max_cited_reports:
            for cited_url in _cited_report_urls(raw_body, entry.url, cfg.cited_report_sources, cfg.max_cited_reports):
                cited.append((cited_url, _cited_report_iocs(cited_url, [entry.url, entry.feed], cfg.min_text_words, logger)))
        return raw_body, cited

    for index, (entry, (raw_body, cited)) in enumerate(zip(filtered, map_concurrently(fetch_entry, filtered)), start=1):
        _render_entry_progress(index - 1, len(filtered), fetch_start, entry.title or "Untitled", stage="fetch")
        fetched_text = clean_article_text(raw_body, min_words=cfg.min_text_words) if raw_body else ""
        if fetched_text and _looks_like_navigation_noise(fetched_text):
            logger.info(
                "Articles: fetched body detected as navigation-noise, fallback enabled for %s",
                (entry.title or "untitled")[:120],
            )
            fetched_text = ""

        summary_text = clean_article_text(entry.summary, min_words=5)
        text = _select_best_article_text(
            fetched_text=fetched_text,
            summary_text=summary_text,
            title=entry.title or "",
        )
        if not text:
            text = summary_text or fetched_text

        iocs = extract_iocs(text, source_urls=[entry.url, entry.feed])
        cited_reports: list[str] = []
        for cited_url, cited_iocs in cited:
            if cited_iocs is None:
                continue
            cited_reports.append(cited_url)
            iocs = _merge_cited_iocs(iocs, cited_iocs)
        classification, class_score, class_reasons = classify_article(
            text,
            cfg.classification_weights,
            min_score=cfg.classification_min_score,
        )
        score = class_score + ioc_boost_score(iocs, cfg.ioc_boosts)
        candidate_records.append(
            {
                "title": entry.title or "Untitled",
                "source": "articles_rss",
                "source_feed": entry.feed,
                "source_verified": _is_verified_source(entry.url, entry.feed, cfg.rss_feeds),
                "url": entry.url,
                "published": entry.published.isoformat() if entry.published else None,
                "classification": classification,
                "classification_score": round(score, 2),
                "classification_signals": class_reasons,
                "priority": compute_priority(score, cfg.priority_thresholds),
                "iocs": iocs,
                "cited_reports": cited_reports,
                "text_preview": text[:2200] if text else "",
                "raw_text": text[:30000] if text else "",
                "llm_text": _build_llm_input_text(entry.title or "Untitled", text),
                "profile_context": active_profile,
            }
        )
        _render_entry_progress(index, len(filtered), fetch_start, entry.title or "Untitled", stage="fetch")

    progress_bar(0, 100, prefix="Articles", status="deduplicating records")
    deduped = dedupe_records(candidate_records)
    logger.info("Articles: deduped entries=%s", len(deduped))
    progress_bar(100, 100, prefix="Articles", status=f"dedupe done ({len(deduped)} records)")
    processed_records: list[dict[str, Any]] = []
    _write_partial_snapshot(
        run_dir=run_dir,
        repository=repository,
        payload=_build_payload(
            generated_at=end,
            start=start,
            cfg=cfg,
            feed_entries=feed_entries,
            filtered=filtered,
            items=processed_records,
            llm_enriched=0,
        ),
    )
    llm_enriched = 0
    if bool(config.get("articles", {}).get("llm_enrichment_enabled", False)) and deduped:
        llm_client = _llm_client_from_config(config)
        llm_client.ensure_ready()
        logger.info("Articles: LLM preflight OK")
        progress_bar(0, max(len(deduped), 1), prefix="Articles", status=f"LLM enrichment 0/{len(deduped)}")
        llm_start = datetime.now(timezone.utc)
        consecutive_failures = 0
        for index, record in enumerate(deduped, start=1):
            _render_entry_progress(index - 1, len(deduped), llm_start, str(record.get("title") or "Untitled"), stage="llm")
            prompt = article_prompts.build_prompt_from_raw(record)
            try:
                payload = llm_client.generate_json(
                    prompt=prompt,
                    system_instruction=article_prompts.SYSTEM_INSTRUCTION,
                    schema=None,
                    temperature=float(config.get("llm", {}).get("temperature", 0.2)),
                )
                consecutive_failures = 0
            except RuntimeError as exc:
                # One unparseable or slow article must not discard the whole run; keep it unenriched.
                # Repeated failures mean Ollama itself is unhealthy, so stop instead of timing out on every record.
                consecutive_failures += 1
                if consecutive_failures >= _MAX_CONSECUTIVE_LLM_FAILURES:
                    raise
                logger.warning(
                    "Articles: LLM enrichment failed for entry %s/%s (%s): %s",
                    index,
                    len(deduped),
                    str(record.get("title") or "untitled")[:120],
                    exc,
                )
                record["llm_error"] = str(exc)
                payload = None
            if isinstance(payload, dict):
                normalized_llm = normalize_article_payload(payload)
                if isinstance(normalized_llm, dict):
                    normalized_llm["summary"] = _sanitize_llm_summary(normalized_llm.get("summary"))
                    normalized_llm["technical_analysis"] = _sanitize_llm_technical_analysis(
                        normalized_llm.get("technical_analysis"),
                        raw_text=str(record.get("raw_text") or ""),
                    )
                record["llm"] = normalized_llm
                record["threat_actors"] = _extract_threat_actors(record, normalized_llm, actor_catalog)
                record["vulnerabilities"] = _extract_vulnerabilities(record, normalized_llm)
                record["mitre_techniques"] = _extract_mitre_techniques(record, normalized_llm, mitre_catalog)
                record["nl_healthcare_relevance"] = _extract_nl_healthcare_relevance(
                    llm_payload=normalized_llm,
                    profile_name=active_profile,
                )
                record["iocs"] = _merge_validated_llm_iocs(
                    base_iocs=record.get("iocs", []),
                    llm_iocs=normalized_llm.get("iocs"),
                    raw_text=str(record.get("raw_text") or ""),
                )
                llm_class = _map_llm_category_to_classification(normalized_llm.get("category"))
                if llm_class:
                    record["classification"] = llm_class
                record["classification"] = _refine_classification(record)
                llm_priority = _map_llm_priority(normalized_llm.get("priority"))
                if llm_priority:
                    record["priority"] = llm_priority
                record["priority"] = _refine_priority(record)
                record["detection_artifacts"] = _extract_detection_artifacts(normalized_llm, record)
                llm_enriched += 1
            _apply_profile_relevance(record, active_profile)
            processed_records.append(record)
            _append_partial_entry(run_dir=run_dir, record=record)
            _write_partial_snapshot(
                run_dir=run_dir,
                repository=repository,
                payload=_build_payload(
                    generated_at=end,
                    start=start,
                    cfg=cfg,
                    feed_entries=feed_entries,
                    filtered=filtered,
                    items=processed_records,
                    llm_enriched=llm_enriched,
                    progress={"processed": index, "total": len(deduped)},
                ),
            )
            _render_entry_progress(
                index,
                len(deduped),
                llm_start,
                str(record.get("title") or "Untitled"),
                stage="llm",
            )
        progress_bar(100, 100, prefix="Articles", status=f"LLM enrichment done ({llm_enriched})")
    else:
        processed_records = list(deduped)
        progress_bar(0, max(len(processed_records), 1), prefix="Articles", status=f"processing records 0/{len(processed_records)}")
        proc_start = datetime.now(timezone.utc)
        for index, record in enumerate(processed_records, start=1):
            _apply_profile_relevance(record, active_profile)
            _append_partial_entry(run_dir=run_dir, record=record)
            _write_partial_snapshot(
                run_dir=run_dir,
                repository=repository,
                payload=_build_payload(
                    generated_at=end,
                    start=start,
                    cfg=cfg,
                    feed_entries=feed_entries,
                    filtered=filtered,
                    items=processed_records[:index],
                    llm_enriched=llm_enriched,
                    progress={"processed": index, "total": len(processed_records)},
                ),
            )
            _render_entry_progress(
                index,
                len(processed_records),
                proc_start,
                str(record.get("title") or "Untitled"),
                stage="process",
            )
        progress_bar(100, 100, prefix="Articles", status=f"processing done ({len(processed_records)})")

    if not processed_records and not cfg.allow_network:
        processed_records = [_offline_placeholder(end)]
        _append_partial_entry(run_dir=run_dir, record=processed_records[0])

    final_payload = _build_payload(
        generated_at=end,
        start=start,
        cfg=cfg,
        feed_entries=feed_entries,
        filtered=filtered,
        items=processed_records,
        llm_enriched=llm_enriched,
        progress={"processed": len(processed_records), "total": len(processed_records)},
    )
    final_payload["sources"]["feed_health"] = feed_health
    progress_bar(0, 100, prefix="Articles", status="writing outputs")
    _write_partial_snapshot(run_dir=run_dir, repository=repository, payload=final_payload)
    progress_bar(100, 100, prefix="Articles", status="done")
    return final_payload


def _cited_report_urls(raw_html: str, article_url: str, sources: tuple[str, ...], limit: int) -> list[str]:
    """Links in the article body that point to a known vendor research report (not its homepage)."""
    article_host = _bare_host(article_url)
    picked: list[str] = []
    for link in find_article_links(raw_html, article_url):
        parsed = urlparse(link)
        host = _bare_host(link)
        if not host or host == article_host:
            continue
        location = f"{host}{parsed.path}".lower()
        for prefix in sources:
            if location.startswith(prefix) and len(location) - len(prefix) > 6:
                clean = link.split("#", 1)[0]
                if clean not in picked:
                    picked.append(clean)
                break
        if len(picked) >= limit:
            break
    return picked


def _cited_report_iocs(url: str, citing_urls: list[str], min_words: int, logger: logging.Logger) -> list[dict[str, Any]] | None:
    """Extract IOCs from a cited report; None when the page could not be read."""
    page = fetch_page(url, logger)
    text = clean_article_text(page, min_words=min_words) if page else ""
    if not text:
        return None
    iocs = extract_iocs(text, source_urls=[url, *citing_urls])
    for ioc in iocs:
        ioc["source"] = url
    return iocs


def _merge_cited_iocs(base: list[dict[str, Any]], cited: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Append cited-report IOCs that the article itself did not already contain."""
    seen = {(item.get("type"), item.get("value")) for item in base}
    merged = list(base)
    for item in cited:
        key = (item.get("type"), item.get("value"))
        if key not in seen:
            seen.add(key)
            merged.append(item)
    return merged


def _bare_host(url: str) -> str:
    try:
        host = (urlparse(url).hostname or "").lower()
    except ValueError:
        return ""
    return host.removeprefix("www.")


def _active_profile_name(config: dict[str, Any]) -> str:
    """Resolve active profile name from runtime/source_profile config blocks."""
    runtime = config.get("runtime", {})
    if isinstance(runtime, dict):
        value = str(runtime.get("active_profile") or "").strip()
        if value:
            return value
    source_profile = config.get("source_profile", {})
    if isinstance(source_profile, dict):
        value = str(source_profile.get("name") or "").strip()
        if value:
            return value
    return "standard"


def _apply_profile_relevance(record: dict[str, Any], active_profile: str) -> None:
    """Score healthcare and financial relevance from the record, using its LLM payload when present."""
    llm_payload = record.get("llm") if isinstance(record.get("llm"), dict) else {}
    iocs = record.get("iocs") if isinstance(record.get("iocs"), list) else []
    vulnerabilities = record.get("vulnerabilities") if isinstance(record.get("vulnerabilities"), list) else []
    threat_actors = record.get("threat_actors") if isinstance(record.get("threat_actors"), list) else []
    healthcare_relevance = compute_healthcare_relevance(
        profile_name=active_profile,
        title=str(record.get("title") or ""),
        text=str(record.get("raw_text") or record.get("text_preview") or ""),
        nl_healthcare_relevance=str(record.get("nl_healthcare_relevance") or ""),
        iocs=iocs,
        vulnerabilities=vulnerabilities,
        threat_actors=threat_actors,
        llm_payload=llm_payload,
    )
    if isinstance(healthcare_relevance, dict):
        record["healthcare_relevance"] = healthcare_relevance
    financial_relevance = compute_financial_relevance(
        profile_name=active_profile,
        title=str(record.get("title") or ""),
        text=str(record.get("raw_text") or record.get("text_preview") or ""),
        iocs=iocs,
        vulnerabilities=vulnerabilities,
        threat_actors=threat_actors,
        llm_payload=llm_payload,
    )
    if isinstance(financial_relevance, dict):
        record["financial_relevance"] = financial_relevance


def _extract_nl_healthcare_relevance(*, llm_payload: dict[str, Any], profile_name: str) -> str:
    """Return profile-specific Dutch healthcare relevance output when applicable."""
    if profile_name != "healthcare":
        return ""
    value = str(llm_payload.get("nl_healthcare_relevance") or "").strip()
    if value:
        return value
    return "Not applicable"


def _filter_entries(entries: list[FeedEntry], cutoff: datetime, include_without_date: bool) -> list[FeedEntry]:
    """Filter feed entries by lookback period."""
    filtered: list[FeedEntry] = []
    for entry in entries:
        if entry.published is None:
            if include_without_date:
                filtered.append(entry)
            continue
        if entry.published >= cutoff:
            filtered.append(entry)
    return filtered


def _offline_placeholder(now: datetime) -> dict[str, Any]:
    """Build deterministic offline placeholder article record."""
    return {
        "title": "Offline placeholder article",
        "source": "articles_stub",
        "source_feed": "articles_stub",
        "source_verified": False,
        "url": "https://example.invalid/articles-placeholder",
        "published": now.isoformat(timespec="seconds"),
        "classification": "informational",
        "priority": "low",
        "iocs": [],
        "text_preview": "Offline mode is enabled. Set articles.allow_network=true to fetch real feeds.",
    }


def _llm_client_from_config(config: dict[str, Any]) -> LLMClient:
    """Create LLM client using shared app llm settings."""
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
    cfg: ArticlesConfig,
    feed_entries: list[FeedEntry],
    filtered: list[FeedEntry],
    items: list[dict[str, Any]],
    llm_enriched: int,
    progress: dict[str, int] | None = None,
) -> dict[str, Any]:
    """Build normalized payload for final and checkpoint writes."""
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
        },
        "summary": {
            "fetched": len(feed_entries),
            "filtered": len(filtered),
            "deduped": len(items),
            "active_exploitation": sum(1 for r in items if r.get("classification") == "active_exploitation"),
            "malware_campaign": sum(1 for r in items if r.get("classification") == "malware_campaign"),
            "vulnerability": sum(1 for r in items if r.get("classification") == "vulnerability"),
            "classification_counts": _classification_counts(items),
            "llm_enriched": llm_enriched,
        },
        "items": items,
    }
    if progress is not None:
        payload["progress"] = progress
    return payload


def _extract_threat_actors(
    record: dict[str, Any],
    llm_payload: dict[str, Any],
    actor_catalog: dict[str, str],
) -> list[dict[str, str]]:
    """Extract normalized threat actor names from LLM output, validated by actor catalog."""
    text = _actor_evidence_text(record, llm_payload)
    out: list[dict[str, str]] = []
    seen: set[str] = set()

    raw_actors = llm_payload.get("threat_actors")
    if isinstance(raw_actors, list):
        for actor in raw_actors:
            if isinstance(actor, dict):
                raw_name = str(actor.get("name") or "").strip()
            else:
                raw_name = str(actor or "").strip()
            for name in _normalize_actor_candidates(raw_name, actor_catalog):
                if not _actor_in_catalog(name, actor_catalog):
                    continue
                if not _actor_has_text_evidence(name, text):
                    continue
                if not _actor_has_context_evidence(name, text, actor_catalog):
                    continue
                key = name.casefold()
                if key in seen:
                    continue
                seen.add(key)
                out.append({"name": name})

    if not out:
        return out
    filtered: list[dict[str, str]] = []
    for item in out:
        name = str(item.get("name") or "").strip()
        if not name:
            continue
        if not _actor_is_curated_or_identifier(name, actor_catalog):
            if not _actor_has_context_evidence(name, text, actor_catalog):
                continue
        if _actor_is_historical_or_unconfirmed(name, text):
            continue
        filtered.append(item)
    return filtered


def _actor_in_catalog(name: str, actor_catalog: dict[str, str]) -> bool:
    """Return True when actor matches configured alias/canonical actor catalog."""
    key = name.casefold()
    if key in actor_catalog:
        return True
    canonical_values = {value.casefold() for value in actor_catalog.values()}
    return key in canonical_values


def _extract_vulnerabilities(record: dict[str, Any], llm_payload: dict[str, Any]) -> list[dict[str, str]]:
    """Collect CVE vulnerabilities from LLM payload plus deterministic text fallback."""
    out: list[dict[str, str]] = []
    seen: set[str] = set()

    raw_cves = llm_payload.get("cves")
    if isinstance(raw_cves, list):
        for entry in raw_cves:
            if not isinstance(entry, dict):
                continue
            cve_id = _normalize_cve_id(str(entry.get("id") or ""))
            if not cve_id:
                continue
            key = cve_id.casefold()
            if key in seen:
                continue
            seen.add(key)
            item: dict[str, str] = {"id": cve_id}
            severity = str(entry.get("severity") or "").strip()
            cvss = str(entry.get("cvss") or "").strip()
            if severity:
                item["severity"] = severity
            if cvss:
                item["cvss"] = cvss
            out.append(item)

    text = " ".join(
        [
            str(record.get("title") or ""),
            str(record.get("text_preview") or ""),
            str(record.get("raw_text") or ""),
        ]
    )
    for cve_id in _extract_cves_from_text(text):
        key = cve_id.casefold()
        if key in seen:
            continue
        seen.add(key)
        out.append({"id": cve_id})

    return out


def _sanitize_llm_summary(value: Any) -> str:
    """Drop low-quality page-chrome summaries and keep concise analyst output."""
    text = str(value or "").strip()
    if not text:
        return ""
    lowered = text.casefold()
    nav_markers = (
        "follow us on linkedin",
        "facebook",
        "twitter",
        "pinterest",
        "home",
        "search",
        "top 10",
        "rss",
        "min.  read",
    )
    marker_hits = sum(1 for marker in nav_markers if marker in lowered)
    if marker_hits >= 3:
        return ""
    if text.count("\n") >= 8 and marker_hits >= 2:
        return ""
    if len(text.split()) > 140 and marker_hits >= 1:
        return ""
    return " ".join(text.split())


def _sanitize_llm_technical_analysis(value: Any, *, raw_text: str) -> str:
    """Normalize technical analysis and enrich key mechanism details when evidenced."""
    text = " ".join(str(value or "").split()).strip()
    lowered_raw = raw_text.casefold()
    if not text:
        return _build_toolchain_analysis(raw_text)

    # For AitM/reverse-proxy phishing coverage, add missing but evidenced mechanism details.
    if "reverse proxy" in lowered_raw and "reverse proxy" not in text.casefold():
        text = (
            text
            + " The phishing flow uses a reverse-proxy intermediary to capture credentials and active session artifacts."
        )
    if "session cookies" in lowered_raw and "session cookie" not in text.casefold():
        text = text + " Captured session cookies can enable account hijack even when MFA is enabled."

    toolchain_tail = _build_toolchain_analysis(raw_text)
    if toolchain_tail:
        lowered_text = text.casefold()
        if "toolchain includes" not in lowered_text and toolchain_tail.casefold() not in lowered_text:
            text = f"{text} {toolchain_tail}".strip()
    return text[:1400]


def _build_toolchain_analysis(raw_text: str) -> str:
    """Build deterministic one-line toolchain summary from explicit source text markers."""
    if not raw_text:
        return ""
    lowered = raw_text.casefold()
    known_tools = (
        "uploader_client.exe",
        "hrsword",
        "pchunter",
        "gmer",
        "ydark",
        "wktools",
        "dumpguard",
        "stpprocessmonitorbyovd",
        "powerrun",
        "anydesk",
        "mimikatz",
        "nirsoft",
    )
    observed: list[str] = []
    for tool in known_tools:
        if tool in lowered:
            observed.append(tool)
    if not observed:
        return ""
    display = ", ".join(dict.fromkeys(observed))
    return f"Observed supporting toolchain includes: {display}."


def _looks_like_navigation_noise(text: str) -> bool:
    """Detect feed/webpage chrome dumps that are not real article body content."""
    lowered = text.casefold()
    markers = (
        "featured",
        "latest",
        "popular",
        "tutorials",
        "webinars",
        "downloads",
        "most downloaded",
        "deals",
        "categories",
        "how to",
        "follow us",
        "top 10",
    )
    hits = sum(1 for marker in markers if marker in lowered)
    if hits >= 5:
        return True
    if hits >= 3 and "news\nfeatured\nlatest\npopular" in lowered:
        return True
    return False


def _select_best_article_text(*, fetched_text: str, summary_text: str, title: str) -> str:
    """Pick highest-signal text and preserve IOC-rich fallback content when needed."""
    fetched = fetched_text.strip()
    summary = summary_text.strip()
    if not fetched and not summary:
        return ""
    if fetched and not summary:
        return fetched
    if summary and not fetched:
        return summary

    fetched_score = _article_text_signal_score(fetched, title)
    summary_score = _article_text_signal_score(summary, title)
    primary = fetched if fetched_score >= summary_score else summary
    secondary = summary if primary == fetched else fetched

    if _has_ioc_signal(secondary) and not _has_ioc_signal(primary):
        return f"{primary}\n{secondary}".strip()
    return primary


def _article_text_signal_score(text: str, title: str) -> int:
    """Heuristic quality score for selecting article content source."""
    lowered = text.casefold()
    score = 0
    if title and title.casefold() in lowered:
        score += 2
    indicators = (
        "cve-",
        "phishing",
        "ransomware",
        "malware",
        "vulnerability",
        "exploit",
        "campaign",
        "reverse proxy",
        "session cookies",
        "cloudflare turnstile",
        "google storage",
    )
    score += sum(1 for token in indicators if token in lowered)
    penalties = ("featured", "popular", "tutorials", "downloads", "most downloaded", "how to")
    score -= sum(1 for token in penalties if token in lowered)
    score += min(len(text.split()) // 80, 4)
    return score


def _has_ioc_signal(text: str) -> bool:
    """Return True when text contains explicit IOC-like patterns."""
    if not text:
        return False
    lowered = text.casefold()
    if refang(text)[1]:
        return True  # defanged indicators ([.], hxxp, [@] ...)
    if "http://" in lowered or "https://" in lowered:
        return True
    if re.search(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", text):
        return True
    if re.search(r"\b[a-fA-F0-9]{32,128}\b", text):
        return True
    return False


def _actor_evidence_text(record: dict[str, Any], llm_payload: dict[str, Any]) -> str:
    """Build narrower actor evidence text to avoid contamination from noisy page sections."""
    parts = [
        str(record.get("title") or ""),
        str(record.get("text_preview") or ""),
        str(record.get("llm_text") or ""),
        str(llm_payload.get("summary") or ""),
        str(llm_payload.get("technical_analysis") or ""),
    ]
    return "\n".join(part for part in parts if part).strip()


def _extract_mitre_techniques(
    record: dict[str, Any],
    llm_payload: dict[str, Any],
    mitre_catalog: dict[str, str],
) -> list[dict[str, str]]:
    """Collect MITRE ATT&CK techniques with strict anti-hallucination validation."""
    raw = llm_payload.get("mitre_techniques")
    llm_items = raw if isinstance(raw, list) else []

    text = " ".join(
        [
            str(record.get("title") or ""),
            str(record.get("text_preview") or ""),
            str(record.get("raw_text") or ""),
        ]
    ).lower()
    out: list[dict[str, str]] = []
    seen: set[str] = set()
    for item in llm_items:
        if not isinstance(item, dict):
            continue
        technique_id = _normalize_mitre_id(str(item.get("id") or ""))
        name = str(item.get("name") or "").strip()
        tactic = str(item.get("tactic") or "").strip()
        reason = str(item.get("reason") or "").strip()
        confidence = _to_float(item.get("confidence"))

        # Reliability guardrails:
        # 1) Require valid ATT&CK technique/sub-technique ID.
        # 2) Require minimum confidence.
        # 3) Require contextual evidence in article text.
        if not technique_id:
            continue
        if technique_id not in mitre_catalog:
            continue
        # High-precision mode: accept only IDs with explicit behavior hints
        # (or explicit ID mention in text) to suppress weak/hallucinated mappings.
        if technique_id.lower() not in text and technique_id not in _MITRE_KEYWORD_HINTS:
            continue
        if confidence is not None and confidence < 0.70:
            continue
        if not _mitre_has_evidence(text=text, technique_id=technique_id, name=name, reason=reason):
            continue

        key = technique_id.casefold()
        if key in seen:
            continue
        seen.add(key)
        entry: dict[str, str] = {"id": technique_id}
        catalog_name = mitre_catalog.get(technique_id, "")
        if catalog_name:
            entry["name"] = catalog_name
        elif name:
            entry["name"] = name
        if tactic:
            entry["tactic"] = tactic
        out.append(entry)

    # Deterministic MITRE fallback from explicit behavior phrases in source text.
    for technique_id in _derive_mitre_techniques_from_text(text, mitre_catalog):
        key = technique_id.casefold()
        if key in seen:
            continue
        seen.add(key)
        entry: dict[str, str] = {"id": technique_id}
        catalog_name = mitre_catalog.get(technique_id, "")
        if catalog_name:
            entry["name"] = catalog_name
        out.append(entry)
    return out


@lru_cache(maxsize=1)
def _load_mitre_catalog() -> dict[str, str]:
    """Load MITRE ATT&CK Enterprise technique catalog as id->name map."""
    root = Path(__file__).resolve().parents[3]
    path = root / "config" / "mitre" / "enterprise_attack_techniques.json"
    if not path.exists():
        return {}
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return {}
    raw = payload.get("techniques")
    if not isinstance(raw, list):
        return {}
    out: dict[str, str] = {}
    for item in raw:
        if not isinstance(item, dict):
            continue
        technique_id = _normalize_mitre_id(str(item.get("id") or ""))
        name = str(item.get("name") or "").strip()
        if not technique_id:
            continue
        out[technique_id] = name
    return out


def _extract_actor_names_from_text(text: str, actor_catalog: dict[str, str]) -> list[str]:
    """Find explicit actor/group names from raw text without hallucination."""
    if not text:
        return []
    patterns = [
        re.compile(r"\b(?:group|actor|campaign|gang)\s+([A-Z][A-Za-z0-9._-]{2,})"),
        re.compile(r"\b([A-Z][A-Za-z0-9._-]{2,})\s+(?:group|campaign|botnet|ransomware)\b"),
        re.compile(r"\b([A-Za-z][A-Za-z0-9_-]{2,})/[A-Za-z0-9._-]{2,}\b"),
    ]
    out: list[str] = []
    seen: set[str] = set()
    for pattern in patterns:
        for match in pattern.finditer(text):
            name = str(match.group(1) or "").strip(" .,:;()[]{}\"'")
            if not name or len(name) < 3:
                continue
            if "/" in match.group(0):
                if match.start() > 0 and text[match.start() - 1] == ".":
                    continue
                ctx_left = max(0, match.start() - 48)
                ctx = text[ctx_left : min(len(text), match.end() + 48)].lower()
                if not any(marker in ctx for marker in ("github", "gitlab", "repository", "repo")):
                    continue
                if name.lower() in {"raw", "blob", "tree"}:
                    continue
            for candidate in _normalize_actor_candidates(name, actor_catalog):
                key = candidate.casefold()
                if key in seen:
                    continue
                seen.add(key)
                out.append(candidate)

    # Explicitly parse botnet lists like "AISURU, Kimwolf, JackSkid, and Mossad".
    list_patterns = [
        re.compile(r"\bbotnets?\s+(?:like|including|such as)\s+([^\n.]{0,240})", re.IGNORECASE),
        re.compile(r"\bvariants?\s+(?:like|including|such as)\s+([^\n.]{0,240})", re.IGNORECASE),
    ]
    for pattern in list_patterns:
        for match in pattern.finditer(text):
            chunk = str(match.group(1) or "")
            chunk = re.split(r"\bas part of\b|\bpart of\b|\bused by\b", chunk, maxsplit=1, flags=re.IGNORECASE)[0]
            for candidate in re.split(r"[,]|(?:\band\b)", chunk, flags=re.IGNORECASE):
                for normalized in _normalize_actor_candidates(candidate, actor_catalog):
                    key = normalized.casefold()
                    if key in seen:
                        continue
                    seen.add(key)
                    out.append(normalized)

    # Parse alias constructs like "APT28 (aka Fancy Bear, Strontium)".
    alias_pattern = re.compile(r"\b([A-Za-z][A-Za-z0-9_-]{2,})\s*\(\s*aka\s+([^)]+)\)", re.IGNORECASE)
    for match in alias_pattern.finditer(text):
        primary = str(match.group(1) or "")
        aliases = str(match.group(2) or "")
        for candidate in [primary] + re.split(r"[,/]|(?:\band\b)", aliases, flags=re.IGNORECASE):
            for normalized in _normalize_actor_candidates(candidate, actor_catalog):
                key = normalized.casefold()
                if key in seen:
                    continue
                seen.add(key)
                out.append(normalized)

    # Capture explicit actor/campaign tokens common in roundup posts.
    token_patterns = [
        re.compile(r"\b(APT\d{1,3})\b", re.IGNORECASE),
        re.compile(r"\b(UNK_[A-Za-z0-9_-]{3,40})\b"),
        re.compile(r"\b(UNC[0-9]{4,6})\b"),
        re.compile(r"\b(UAC-\d{3,5})\b", re.IGNORECASE),
        re.compile(r"\b(TA\d{3,4})\b", re.IGNORECASE),
        re.compile(r"\b(FIN\d{1,3})\b", re.IGNORECASE),
    ]
    for pattern in token_patterns:
        for match in pattern.finditer(text):
            token = str(match.group(1) or "").strip()
            for normalized in _normalize_actor_candidates(token, actor_catalog):
                key = normalized.casefold()
                if key in seen:
                    continue
                seen.add(key)
                out.append(normalized)
    return out


def _actor_is_curated_or_identifier(name: str, actor_catalog: dict[str, str]) -> bool:
    """Return True when actor is in curated aliases or matches stable actor IDs."""
    key = name.casefold()
    if key in actor_catalog:
        return True
    if re.fullmatch(r"(?:APT\d{1,3}|UNC\d{4,6}|UAC-\d{3,5}|TA\d{3,4}|FIN\d{1,3}|UNK_[A-Za-z0-9_-]{3,40})", name, flags=re.IGNORECASE):
        return True
    return False


def _build_actor_alias_catalog(config: dict[str, Any]) -> dict[str, str]:
    """Build casefold alias->canonical actor lookup from config."""
    block = config.get("threat_actors", {})
    aliases_block = block.get("aliases", {}) if isinstance(block, dict) else {}
    catalog: dict[str, str] = {}
    if not isinstance(aliases_block, dict):
        return catalog

    for canonical_raw, aliases_raw in aliases_block.items():
        canonical = str(canonical_raw or "").strip().strip("\"'")
        if not canonical:
            continue
        canonical_key = canonical.casefold()
        if canonical_key not in catalog:
            catalog[canonical_key] = canonical
        if isinstance(aliases_raw, list):
            aliases = [str(alias).strip().strip("\"'") for alias in aliases_raw if str(alias).strip()]
        else:
            aliases = [part.strip().strip("\"'") for part in str(aliases_raw or "").split(",") if part.strip()]
        for alias in aliases:
            alias_key = alias.casefold()
            if alias_key not in catalog:
                catalog[alias_key] = canonical
    return catalog


def _canonicalize_actor_name(name: str, actor_catalog: dict[str, str]) -> str:
    """Map actor alias to configured canonical name when available."""
    key = name.casefold()
    return actor_catalog.get(key, name)


def _normalize_actor_candidates(raw_name: str, actor_catalog: dict[str, str]) -> list[str]:
    """Split and sanitize actor candidate strings into unique display names."""
    if not raw_name:
        return []
    normalized_input = raw_name.replace("(", ",").replace(")", ",")
    pieces = re.split(r"[,/]|(?:\band\b)|(?:\bor\b)|(?:\baka\b)", normalized_input, flags=re.IGNORECASE)
    out: list[str] = []
    seen: set[str] = set()
    for piece in pieces:
        name = piece.strip(" .,:;()[]{}\"'")
        if not name:
            continue
        name = re.sub(r"^(?:north\s+korean|russian|chinese|iranian|state[- ]backed|the)\s+", "", name, flags=re.IGNORECASE)
        name = re.sub(r"\s+(?:threat\s+)?group$", "", name, flags=re.IGNORECASE)
        name = name.strip(" .,:;()[]{}\"'")
        if not name:
            continue
        name = _canonicalize_actor_name(name, actor_catalog)
        if not name:
            continue
        if not _is_valid_actor_name(name):
            continue
        key = name.casefold()
        if key in seen:
            continue
        seen.add(key)
        out.append(name)
    return out


def _is_valid_actor_name(name: str) -> bool:
    """Apply guardrails to drop generic words and non-actor fragments."""
    lowered = name.casefold()
    if lowered in {
        "the",
        "unknown",
        "none",
        "n/a",
        "closed",
        "open",
        "authorities",
        "department",
        "justice",
        "internet",
        "things",
        "botnet",
        "botnets",
        "group",
        "groups",
        "ransomware",
        "raas",
        "variant",
        "variants",
        "mirai",
        "us",
        "u.s",
        "this",
        "that",
        "these",
        "those",
        "news",
        "report",
        "reports",
        "campaign",
        "threat actor",
        "researchers",
        "security researchers",
        "cybersecurity company",
        "weekly recap",
        "top news",
        "threat of the week",
        "conclusion",
        "whatsapp",
        "linkedin",
        "facebook",
        "twitter",
        "x",
        "pinterest",
        "google",
        "github",
        "gitlab",
        "microsoft",
        "reversinglabs",
        "bleepingcomputer",
        "the hacker news",
        "gbhackers",
        "securityweek",
        "tiktok",
        "google",
        "cloudflare",
        "nicenic",
        "schedule a call",
        "careers",
        "business",
        "threat",
        "trueconf",
        "checkpoint",
        "programdata",
        "javascript",
        "js",
        "powershell",
        "wscript",
        "msxml2.xmlhttp",
        "xmlhttp",
        "filesystemobject",
        "frombase64s",
        "frombase64string",
        "scriptblock",
        "invoke-expression",
        "base64",
        "xor",
        "utf-8",
        "endpoint",
        "network",
        "windows",
        "linux",
        "macos",
        "dll",
        "exe",
        "python",
        "node.js",
        "ultraav",
    }:
        return False
    if lowered.startswith("threat actor"):
        return False
    if lowered.endswith("-style") or lowered.endswith(" style"):
        return False
    if lowered.endswith("-based") or lowered.endswith(" based"):
        return False
    if "clickfix-style" in lowered:
        return False
    if len(name) < 3:
        return False
    if not re.search(r"[A-Za-z]", name):
        return False
    if len(name.split()) > 4:
        return False
    if re.search(r"(?:object|string|script|shell|module|function|api|http|dll|exe)$", lowered):
        return False
    return True


def _actor_has_context_evidence(name: str, text: str, actor_catalog: dict[str, str]) -> bool:
    """Require actor-like context unless the name is from known alias catalog."""
    if not text:
        return False
    lowered = text.lower()
    name_low = name.lower()

    # Catalog-backed aliases are already curated; presence in text is enough.
    catalog_keys = {k.casefold() for k in actor_catalog.keys()}
    if name_low in catalog_keys:
        return True

    markers = (
        "apt",
        "threat actor",
        "threat group",
        "group",
        "ransomware",
        "botnet",
        "campaign",
        "cluster",
        "operator",
        "affiliates",
        "attributed",
        "linked to",
        "aka",
        "also known as",
        "tracked as",
        "behind",
        "responsible for",
        "operator",
    )
    victim_markers = (
        "targeting",
        "targeted",
        "impersonates",
        "impersonating",
        "business accounts",
        "login page",
        "schedule a call",
        "for business",
    )
    non_actor_markers = (
        "activex",
        "object",
        "function",
        "script",
        "powershell",
        "javascript",
        "module",
        "api",
        "dll",
        "exe",
        "binary",
        "process",
    )
    for match in re.finditer(re.escape(name_low), lowered):
        left = max(0, match.start() - 80)
        right = min(len(lowered), match.end() + 80)
        window = lowered[left:right]
        if any(marker in window for marker in victim_markers):
            continue
        if any(marker in window for marker in non_actor_markers):
            continue
        if any(marker in window for marker in markers):
            return True
    return False


def _extract_cves_from_text(text: str) -> list[str]:
    """Extract explicit CVE IDs from text in normalized upper-case format."""
    pattern = re.compile(r"\bCVE[-\s]?(\d{4})[-\s]?(\d{4,7})\b", re.IGNORECASE)
    out: list[str] = []
    seen: set[str] = set()
    for match in pattern.finditer(text):
        cve_id = f"CVE-{match.group(1)}-{match.group(2)}"
        key = cve_id.casefold()
        if key in seen:
            continue
        seen.add(key)
        out.append(cve_id)
    return out


def _normalize_cve_id(value: str) -> str:
    """Normalize various CVE formats into canonical `CVE-YYYY-NNNN` style."""
    match = re.search(r"\bCVE[-\s]?(\d{4})[-\s]?(\d{4,7})\b", value.strip(), flags=re.IGNORECASE)
    if not match:
        return ""
    return f"CVE-{match.group(1)}-{match.group(2)}"


def _normalize_mitre_id(value: str) -> str:
    """Normalize MITRE ATT&CK ID to `T####` or `T####.###`."""
    match = re.search(r"\b(T\d{4}(?:\.\d{3})?)\b", value.strip(), flags=re.IGNORECASE)
    if not match:
        return ""
    return match.group(1).upper()


def _to_float(value: Any) -> float | None:
    """Best-effort float parsing helper."""
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _mitre_has_evidence(*, text: str, technique_id: str, name: str, reason: str) -> bool:
    """Return True when technique claim is supported by article wording."""
    if technique_id.lower() in text:
        return True
    hints = _MITRE_KEYWORD_HINTS.get(technique_id, ())
    if not hints:
        return False
    return any(hint in text for hint in hints)


def _derive_mitre_techniques_from_text(text: str, mitre_catalog: dict[str, str]) -> list[str]:
    """Infer MITRE techniques from explicit behavior terms in article text."""
    out: list[str] = []
    lowered = text.lower()
    for technique_id, hints in _MITRE_KEYWORD_HINTS.items():
        if technique_id not in mitre_catalog:
            continue
        if any(hint in lowered for hint in hints):
            out.append(technique_id)
    return out


def _build_llm_input_text(title: str, text: str) -> str:
    """Build compact LLM input while keeping full raw text for deterministic extraction."""
    if not text:
        return ""
    lowered = f"{title}\n{text}".lower()
    if not any(marker in lowered for marker in ("weekly recap", "threat of the week", "top news", "trending cves")):
        return text[:12000]

    sections = ["Threat of the Week", "Top News", "Trending CVEs", "Around the Cyber World"]
    picked: list[str] = []
    for section in sections:
        idx = text.lower().find(section.lower())
        if idx >= 0:
            picked.append(text[idx : idx + 2800])
    if not picked:
        return text[:14000]

    merged = "\n\n".join(picked)
    if len(merged) < 7000:
        merged = merged + "\n\n" + text[:4000]
    return merged[:16000]


def _map_llm_category_to_classification(value: Any) -> str:
    """Map legacy LLM category labels to internal article classification labels."""
    category = str(value or "").strip().lower()
    mapping = {
        "active exploitation": "active_exploitation",
        "malware/campaign": "malware_campaign",
        "tooling/kit": "tooling_kit",
        "vulnerability (no exploitation known)": "vulnerability",
        "patch": "patch_advisory",
        "product/feature update": "product_update",
        "opinion/editorial": "opinion_editorial",
        "research": "research",
        "other": "other",
    }
    return mapping.get(category, "")


def _map_llm_priority(value: Any) -> str:
    """Map LLM priority output into report priority labels."""
    if isinstance(value, dict):
        label = str(value.get("label") or "").strip().lower()
    else:
        label = str(value or "").strip().lower()
    if label in {"critical", "high", "medium", "low"}:
        return label
    if label == "informational":
        return "low"
    return ""


def _extract_detection_artifacts(llm_payload: dict[str, Any], record: dict[str, Any]) -> list[dict[str, str]]:
    """Normalize detections into compact report-ready detection artifacts."""
    raw = llm_payload.get("detections")
    if not isinstance(raw, list):
        return []
    text = " ".join(
        [
            str(record.get("title") or ""),
            str(record.get("text_preview") or ""),
            str(record.get("raw_text") or ""),
        ]
    ).lower()
    out: list[dict[str, str]] = []
    for item in raw:
        if not isinstance(item, dict):
            continue
        raw_name = str(item.get("name") or "").strip()
        raw_idea = str(item.get("idea") or "").strip()
        detector_type = str(item.get("type") or "").strip()
        if not raw_name and not raw_idea:
            continue
        if not _detection_has_evidence(name=raw_name, idea=raw_idea, text=text):
            continue
        name = _generalize_detection_name(raw_name, raw_idea)
        idea = _generalize_detection_idea(raw_idea)
        if not _is_relevant_detection_name(name, text):
            name = _derive_detection_name(idea)
        out.append({"name": name, "type": detector_type, "idea": idea})
    return out


def _is_relevant_detection_name(name: str, text: str) -> bool:
    """Return True when detection label tokens are present in article text."""
    candidate = name.strip().lower()
    if not candidate:
        return False
    if candidate.startswith("amos "):
        return False
    tokens = [t for t in re.findall(r"[a-z0-9]{4,}", candidate) if t not in {"detect", "detection", "monitor"}]
    if not tokens:
        return False
    return any(token in text for token in tokens)


def _derive_detection_name(idea: str) -> str:
    """Generate a concise deterministic detection name from idea text."""
    lowered = idea.lower()
    if any(token in lowered for token in ("phishing", "credential", "login", "session cookie")):
        return "Phishing and credential abuse detection"
    if any(token in lowered for token in ("postinstall", "dependency", "npm", "pypi", "package")):
        return "Supply chain execution anomaly detection"
    if any(token in lowered for token in ("powershell", "wscript", "cmd.exe", "shell", "script")):
        return "Suspicious script execution detection"
    if any(token in lowered for token in ("c2", "beacon", "outbound", "dns", "http post")):
        return "Command-and-control communication detection"
    if any(token in lowered for token in ("registry", "run key", "scheduled task", "startup")):
        return "Persistence mechanism detection"
    if any(token in lowered for token in ("dll", "injection", "side-loading", "process injection")):
        return "Process and DLL abuse detection"
    if any(token in lowered for token in ("file write", "download", "dropper", "payload")):
        return "Malicious file delivery detection"
    return "General threat activity detection"


def _generalize_detection_name(name: str, idea: str) -> str:
    """Force generalized detection naming and remove article-specific labels."""
    candidate = " ".join(str(name or "").split()).strip()
    if not candidate:
        return _derive_detection_name(idea)
    lowered = candidate.lower()
    if any(token in lowered for token in ("cve-", "apt", "unc", "team", "campaign", "ransomware")):
        return _derive_detection_name(idea)
    if any(token in lowered for token in ("axios", "trueconf", "tiktok", "langflow", "nginx", "chrome", "cisco")):
        return _derive_detection_name(idea)
    if re.search(r"\b[a-f0-9]{16,}\b", lowered):
        return _derive_detection_name(idea)
    return candidate


def _generalize_detection_idea(idea: str) -> str:
    """Remove article-specific identifiers from detection ideas while keeping behavior."""
    text = " ".join(str(idea or "").split()).strip()
    if not text:
        return text
    text = re.sub(r"\bCVE-\d{4}-\d{4,7}\b", "relevant CVE", text, flags=re.IGNORECASE)
    text = re.sub(r"\b[a-fA-F0-9]{32,128}\b", "known malicious hash", text)
    text = re.sub(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", "known malicious IP", text)
    text = re.sub(r"\b[a-z0-9][a-z0-9.-]+\[\.\][a-z]{2,}\b", "known malicious domain", text, flags=re.IGNORECASE)
    text = re.sub(r"\b[a-z0-9][a-z0-9.-]+\.[a-z]{2,}\b", _replace_domain_token, text, flags=re.IGNORECASE)
    text = re.sub(r"\b(?:APT|UNC)\d{2,6}\b", "tracked threat cluster", text, flags=re.IGNORECASE)
    text = re.sub(
        r"\b(?:axios|trueconf|tiktok|langflow|nginx-ui|chrome|cisco|crewai|trivy|litellm)\b",
        "affected platform",
        text,
        flags=re.IGNORECASE,
    )
    text = re.sub(r"\s+", " ", text).strip()
    return text


def _replace_domain_token(match: re.Match[str]) -> str:
    """Replace real domains, but keep common file names/extensions unchanged."""
    token = match.group(0)
    file_suffixes = {
        "exe",
        "dll",
        "js",
        "py",
        "bat",
        "sh",
        "ps1",
        "json",
        "yaml",
        "yml",
        "zip",
        "tar",
        "gz",
        "md",
        "txt",
        "log",
        "bin",
    }
    suffix = token.rsplit(".", 1)[-1].lower()
    if suffix in file_suffixes:
        return token
    return "known malicious domain"


def _actor_has_text_evidence(name: str, text: str) -> bool:
    """Return True when actor candidate is explicitly present in source text."""
    candidate = name.strip()
    if not candidate or not text:
        return False
    lowered = text.lower()
    # direct full-name match
    if candidate.lower() in lowered:
        return True
    # token overlap fallback for aliases/canonicalization
    tokens = [t for t in re.findall(r"[a-z0-9]{3,}", candidate.lower()) if t not in {"group", "team", "apt"}]
    if not tokens:
        return False
    return all(token in lowered for token in tokens[:2])


def _actor_is_historical_or_unconfirmed(name: str, text: str) -> bool:
    """Drop actor labels only referenced as unconfirmed/historical claims."""
    lowered = text.lower()
    name_low = name.lower()
    hit_positions = [m.start() for m in re.finditer(re.escape(name_low), lowered)]
    if not hit_positions:
        return False

    uncertain_markers = {
        "claimed",
        "claiming",
        "alleged",
        "reportedly",
        "suspected",
        "unconfirmed",
    }
    negation_markers = {
        "not related to ransomware",
        "isn't related to ransomware",
        "no ransomware",
        "no malware infections",
        "no contact from attackers",
        "not confirmed",
    }
    total = len(hit_positions)
    uncertain_hits = 0
    for pos in hit_positions:
        left = max(0, pos - 220)
        right = min(len(lowered), pos + 220)
        window = lowered[left:right]
        if any(marker in window for marker in uncertain_markers):
            uncertain_hits += 1
            continue
        # broader document-level negation fallback, used sparingly.
        if any(marker in lowered for marker in negation_markers):
            uncertain_hits += 1
    return uncertain_hits >= total and total > 0


def _detection_has_evidence(*, name: str, idea: str, text: str) -> bool:
    """Keep detections only when at least minimal evidence exists in article text."""
    if not text:
        return False
    lowered = text.lower()
    evidence = f"{name} {idea}".lower()
    tokens = [
        tok
        for tok in re.findall(r"[a-z0-9]{4,}", evidence)
        if tok
        not in {
            "monitor",
            "detect",
            "detection",
            "suspicious",
            "activity",
            "endpoint",
            "network",
            "email",
            "cloud",
            "generic",
        }
    ]
    if not tokens:
        return False
    # Require at least one strong token match for short ideas, two for longer.
    unique = list(dict.fromkeys(tokens))
    matches = sum(1 for tok in unique if tok in lowered)
    threshold = 1 if len(unique) <= 3 else 2
    return matches >= threshold


def _classification_counts(items: list[dict[str, Any]]) -> dict[str, int]:
    """Return per-classification counts for reporting and debugging."""
    counts: dict[str, int] = {}
    for item in items:
        label = str(item.get("classification") or "unknown")
        counts[label] = counts.get(label, 0) + 1
    return counts


def _refine_classification(record: dict[str, Any]) -> str:
    """Refine classification using deterministic article context heuristics."""
    current = str(record.get("classification") or "").strip().lower()
    text = " ".join(
        [
            str(record.get("title") or ""),
            str(record.get("text_preview") or ""),
            str(record.get("raw_text") or ""),
            str((record.get("llm") or {}).get("summary") if isinstance(record.get("llm"), dict) else ""),
        ]
    ).lower()

    if ("edr killer" in text or "byovd" in text) and any(token in text for token in ("analysis", "report", "researcher", "study")):
        return "tooling_kit"

    incident_terms = ("breach", "cyberattack", "intrusion", "compromised", "draining", "stole", "stolen")
    actor_terms = ("apt", "group", "lazarus", "bluenoroff", "ransomware", "botnet")
    vulnerability_terms = ("vulnerability", "flaw", "xss", "rce", "auth bypass")
    if current == "active_exploitation":
        has_incident_signals = any(term in text for term in incident_terms)
        has_vuln_signals = any(term in text for term in vulnerability_terms)
        if "patched" in text and has_vuln_signals and not has_incident_signals:
            return "vulnerability"

    if current in {"research", "other", "informational"}:
        if any(term in text for term in incident_terms) and any(term in text for term in actor_terms):
            return "malware_campaign"

    if current == "active_exploitation":
        has_incident_signals = any(term in text for term in incident_terms)
        if any(token in text for token in ("analysis", "report", "research")) and "cve-" not in text and not has_incident_signals:
            return "research"
    return current or "informational"


def _refine_priority(record: dict[str, Any]) -> str:
    """Refine priority when classification is analytical/tooling-centric."""
    current = str(record.get("priority") or "").strip().lower()
    classification = str(record.get("classification") or "").strip().lower()
    text = " ".join(
        [
            str(record.get("title") or ""),
            str(record.get("text_preview") or ""),
            str(record.get("raw_text") or ""),
        ]
    ).lower()
    if classification in {"research", "tooling_kit", "product_update", "opinion_editorial"}:
        if current in {"critical", "high"}:
            return "high"
    if classification == "vulnerability" and current == "critical":
        if "cve-" not in text and "actively exploited" not in text and "in the wild" not in text:
            return "high"
    return current or "low"


def _merge_validated_llm_iocs(
    *,
    base_iocs: Any,
    llm_iocs: Any,
    raw_text: str,
) -> list[dict[str, Any]]:
    """Merge LLM IOC candidates only when value exists in article raw text."""
    merged: list[dict[str, Any]] = []
    seen: set[tuple[str, str]] = set()
    if isinstance(base_iocs, list):
        for item in base_iocs:
            if not isinstance(item, dict):
                continue
            ioc_type = str(item.get("type") or "").strip().lower()
            value = str(item.get("value") or "").strip()
            if not ioc_type or not value:
                continue
            key = (ioc_type, value)
            if key in seen:
                continue
            seen.add(key)
            merged.append(item)

    if not isinstance(llm_iocs, list):
        return merged

    for candidate in llm_iocs:
        if not isinstance(candidate, dict):
            continue
        ioc_type = str(candidate.get("type") or "").strip().lower()
        value = str(candidate.get("value") or "").strip()
        if not ioc_type or not value:
            continue

        normalized_type = _normalize_ioc_type(ioc_type)
        normalized_value = _normalize_ioc_value(normalized_type, value)
        if not normalized_value:
            continue
        if not _ioc_value_present_in_text(normalized_type, normalized_value, raw_text):
            continue

        key = (normalized_type, normalized_value)
        if key in seen:
            continue
        seen.add(key)
        entry: dict[str, Any] = {"type": normalized_type, "value": normalized_value}
        if normalized_type == "hash":
            entry["algorithm"] = HASH_ALGORITHMS[len(normalized_value)]
        if normalized_type == "ip":
            entry["ip_scope"] = _ip_scope(normalized_value)
            details = str(candidate.get("context") or "").strip()
            if details:
                entry["details"] = details[:140]
        merged.append(entry)

    return merged


def _normalize_ioc_type(raw_type: str) -> str:
    """Map IOC type aliases to report IOC types."""
    alias = re.sub(r"[\s_-]+", " ", raw_type.strip().lower())
    if alias in {"filename", "file", "filepath", "file name", "file path"}:
        return "filetype"
    if alias in {"function", "method", "symbol"}:
        return "code_symbol"
    if alias in {"pkg", "dependency"}:
        return "package"
    if alias in {"md5", "sha1", "sha 1", "sha256", "sha 256", "sha512", "sha 512", "file hash", "hash", "checksum"}:
        return "hash"
    if alias in {"ipv4", "ipv6", "ip address", "ipv4 address", "ipv6 address", "ip"}:
        return "ip"
    if alias in {"hostname", "fqdn", "domain name", "domain"}:
        return "domain"
    if alias in {"uri", "url"}:
        return "url"
    if alias in {"email address", "e mail", "email"}:
        return "email"
    if alias in {"registry", "registry key", "registry_key"}:
        return "registry_key"
    return alias.replace(" ", "_")


def _normalize_ioc_value(ioc_type: str, value: str) -> str:
    """Normalize IOC value shape for deterministic matching."""
    out = refang(value.strip())[0].strip("[](){}<>\"'.,;:")
    if ioc_type == "hash":
        out = out.lower()
        return out if re.fullmatch(r"[0-9a-f]+", out) and len(out) in HASH_ALGORITHMS else ""
    if ioc_type == "email":
        out = out.lower()
        return out if re.fullmatch(r"[a-z0-9._%+-]{1,64}@[a-z0-9.-]+", out) and _valid_host(out.split("@", 1)[1]) else ""
    if ioc_type == "url":
        out = out.split()[0]
        try:
            parsed = urlparse(out)
        except ValueError:
            return ""
        if parsed.scheme not in {"http", "https"}:
            return ""
        if not parsed.netloc or "." not in parsed.netloc:
            return ""
        host = parsed.netloc.split(":", 1)[0].lower()
        labels = host.split(".")
        if any(not label for label in labels):
            return ""
        tld = labels[-1]
        if not tld.isalpha() or len(tld) < 2:
            return ""
        return out
    if ioc_type == "domain":
        out = out.replace("[.]", ".").lower()
        out = out.split("/", 1)[0].split(":", 1)[0].strip()
        if out.startswith("www."):
            out = out[4:]
        return out if _valid_host(out) else ""
    if ioc_type == "ip":
        out = out.replace("[.]", ".")
        if out.startswith("http://") or out.startswith("https://"):
            out = out.split("://", 1)[1]
        out = out.split("/", 1)[0]
        out = out.split(":", 1)[0]
        try:
            ipaddress.ip_address(out)
        except ValueError:
            return ""
    if ioc_type == "package":
        pkg = out.strip()
        pkg = pkg.rstrip(".,;:)]}\"'")
        if not pkg:
            return ""
        if "==" in pkg:
            name, version = pkg.split("==", 1)
            name = name.strip().lower()
            version = version.strip()
            if name in {"and", "to", "the", "a", "an", "of", "in", "on", "for", "with", "from", "by"}:
                return ""
            if not re.fullmatch(r"(?:@[a-z0-9][a-z0-9_.-]*/)?[a-z0-9][a-z0-9_.-]{1,63}", name):
                return ""
            if not re.fullmatch(r"[0-9][0-9A-Za-z._-]{0,30}", version):
                return ""
            return f"{name}=={version}"
        name_only = pkg.lower()
        if name_only in {"and", "to", "the", "a", "an", "of", "in", "on", "for", "with", "from", "by"}:
            return ""
        if not re.fullmatch(r"(?:@[a-z0-9][a-z0-9_.-]*/)?[a-z0-9][a-z0-9_.-]{1,63}", name_only):
            return ""
        return name_only
    return out


def _ioc_value_present_in_text(ioc_type: str, value: str, raw_text: str) -> bool:
    """Ensure candidate IOC appears in source text to avoid hallucinated additions."""
    if not raw_text:
        return False
    # Compare against the refanged article so every defang style ([.], (.), hxxp, [@]) matches.
    raw_text = refang(raw_text)[0]
    haystack = raw_text.casefold()
    if ioc_type == "ip":
        return re.search(rf"(?<![\w.:]){re.escape(value.casefold())}(?![\w]|\.\d)", haystack) is not None
    if ioc_type == "hash":
        compact = re.sub(r"[^a-fA-F0-9]", "", value).casefold()
        if not compact:
            return False
        text_compact = re.sub(r"[^a-fA-F0-9]", "", raw_text).casefold()
        return compact in text_compact
    if ioc_type == "url":
        try:
            parsed = urlparse(value)
        except ValueError:
            return False
        host = (parsed.netloc or "").split(":", 1)[0].casefold()
        if not host:
            return False
        labels = [label for label in host.split(".") if label]
        if len(labels) < 2:
            return False
        sep = r"(?:\.|\[\.\])"
        host_pattern = sep.join(re.escape(label) for label in labels)
        pattern = re.compile(rf"(?<![a-z0-9-]){host_pattern}(?![a-z0-9-]|\[\.\]|\.)", re.IGNORECASE)
        return pattern.search(raw_text) is not None
    return value.casefold() in haystack


def _ip_scope(value: str) -> str:
    """Return normalized IP scope classification."""
    try:
        ip = ipaddress.ip_address(value)
    except ValueError:
        return "invalid"
    if ip.is_loopback:
        return "loopback"
    if ip.is_link_local:
        return "link_local"
    if ip.is_private:
        return "private"
    if ip.is_multicast:
        return "multicast"
    if ip.is_reserved:
        return "reserved"
    if ip.is_unspecified:
        return "unspecified"
    return "public"


def _append_partial_entry(run_dir: Path | None, record: dict[str, Any]) -> None:
    """Append one processed record to JSONL checkpoint file."""
    if run_dir is None:
        return
    path = run_dir / "articles.entries.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=True) + "\n")


def _write_partial_snapshot(
    *,
    run_dir: Path | None,
    repository: Repository | None,
    payload: dict[str, Any],
) -> None:
    """Write full in-progress snapshot payload for recovery visibility."""
    if run_dir is None:
        return
    path = run_dir / "articles.partial.json"
    if repository is not None:
        repository.write_json(path, payload)
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")


def _render_entry_progress(current: int, total: int, start_ts: datetime, title: str, *, stage: str) -> None:
    """Render per-entry progress with ETA and current title."""
    now = datetime.now(timezone.utc)
    elapsed = max((now - start_ts).total_seconds(), 0.001)
    remaining = 0.0
    if current > 0 and total > 0:
        remaining = (total - current) * (elapsed / current)
    label = _shorten_label(title, 48)
    # Stage is retained for call-site clarity/future formatting differences.
    _ = stage
    prefix = "Articles"
    status = f"total articles: {current}/{total} | time left: {_format_eta(remaining)} | item: {label}"
    progress_bar(current, total if total > 0 else 1, prefix=prefix, status=status, item=" ".join(title.split()))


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
