"""Collection orchestrator for articles pipeline."""

from __future__ import annotations

import logging
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

from app.core.progress import progress_bar
from app.services.llm.client import LLMClient
from app.services.llm.normalizers import normalize_article_payload
from app.services.llm.prompts import articles as article_prompts
from app.services.articles.article_fetcher import fetch_page
from app.services.articles.classifier import classify_article, compute_priority, extract_iocs, ioc_boost_score
from app.services.articles.cleaner import clean_article_text
from app.services.articles.config import ArticlesConfig
from app.services.articles.dedupe import dedupe_records
from app.services.articles.rss_client import FeedEntry, fetch_entries
from app.storage.repository import Repository


CATEGORY = "articles"


def collect(
    config: dict[str, Any],
    logger: logging.Logger,
    run_dir: Path | None = None,
    repository: Repository | None = None,
) -> dict[str, Any]:
    """Run articles collection and enrichment using article-only source feeds."""
    cfg = ArticlesConfig.from_app_config(config)
    end = datetime.now(timezone.utc)
    start = end - timedelta(hours=cfg.lookback_hours)
    progress_bar(0, 100, prefix="Articles", status="initializing")
    progress_bar(100, 100, prefix="Articles", status="initializing done")

    logger.info("Articles: fetching RSS feeds=%s", len(cfg.rss_feeds))
    total_feeds = max(len(cfg.rss_feeds), 1)
    progress_bar(0, total_feeds, prefix="Articles", status=f"fetching RSS feeds 0/{len(cfg.rss_feeds)}")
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
    )
    logger.info("Articles: fetched feed entries=%s", len(feed_entries))

    progress_bar(0, 100, prefix="Articles", status="filtering by lookback window")
    filtered = _filter_entries(feed_entries, start, cfg.include_entries_without_date)
    logger.info("Articles: filtered entries in window=%s", len(filtered))
    progress_bar(100, 100, prefix="Articles", status=f"filtering done ({len(filtered)} kept)")

    progress_bar(0, max(len(filtered), 1), prefix="Articles", status=f"building records 0/{len(filtered)}")
    candidate_records: list[dict[str, Any]] = []
    fetch_start = datetime.now(timezone.utc)
    for index, entry in enumerate(filtered, start=1):
        raw_body = fetch_page(entry.url, logger) if cfg.allow_network else ""
        text = clean_article_text(raw_body or entry.summary, min_words=cfg.min_text_words)
        if not text:
            text = clean_article_text(entry.summary, min_words=5)

        iocs = extract_iocs(text, source_urls=[entry.url, entry.feed])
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
                "text_preview": text[:1200] if text else "",
                "raw_text": text[:8000] if text else "",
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
        for index, record in enumerate(deduped, start=1):
            prompt = article_prompts.build_prompt_from_raw(record)
            payload = llm_client.generate_json(
                prompt=prompt,
                system_instruction=article_prompts.SYSTEM_INSTRUCTION,
                schema=None,
                temperature=float(config.get("llm", {}).get("temperature", 0.2)),
            )
            if isinstance(payload, dict):
                record["llm"] = normalize_article_payload(payload)
                llm_enriched += 1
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
    progress_bar(0, 100, prefix="Articles", status="writing outputs")
    _write_partial_snapshot(run_dir=run_dir, repository=repository, payload=final_payload)
    progress_bar(100, 100, prefix="Articles", status="done")
    return final_payload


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
            "llm_enriched": llm_enriched,
        },
        "items": items,
    }
    if progress is not None:
        payload["progress"] = progress
    return payload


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
    if stage == "llm":
        prefix = "Articles"
        status = f"total articles: {current}/{total} | time left: {_format_eta(remaining)} | item: {label}"
    elif stage == "fetch":
        prefix = "Articles"
        status = f"total articles: {current}/{total} | time left: {_format_eta(remaining)} | item: {label}"
    else:
        prefix = "Articles"
        status = f"total articles: {current}/{total} | time left: {_format_eta(remaining)} | item: {label}"
    progress_bar(current, total if total > 0 else 1, prefix=prefix, status=status)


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
