"""Collection orchestrator for organizational awareness."""

from __future__ import annotations

import logging
from datetime import datetime, timedelta, timezone
from typing import Any

from app.core.progress import progress_bar
from app.services.llm.client import LLMClient
from app.services.llm.prompts.organizational_awareness import build_cve_refine_prompt
from app.services.organizational_awareness.config import OrgAwarenessConfig
from app.services.organizational_awareness.kev_client import KEVClient
from app.services.organizational_awareness.normalizer import normalize_cve
from app.services.organizational_awareness.nvd_client import NVDClient
from app.services.organizational_awareness.rss_cve_discovery import discover_cves_from_feeds
from app.services.organizational_awareness.vendor_matcher import (
    build_vendor_patterns,
    collect_cpe_products,
    extract_vendor_from_cpes,
    iter_cpe_uris,
    match_vendor,
    scan_text_fields_for_vendor,
)


def collect(config: dict[str, Any], logger: logging.Logger) -> dict[str, Any]:
    """Run organizational awareness collection using isolated org-awareness sources."""
    cfg = OrgAwarenessConfig.from_app_config(config)
    patterns = build_vendor_patterns(cfg.vendors)

    end = datetime.now(timezone.utc)
    start = end - timedelta(hours=cfg.lookback_hours)
    progress_bar(0, 100, prefix="OrgAwareness", status="initializing")

    nvd_client = NVDClient(cfg.nvd_api_base, logger, cfg.allow_network)
    kev_client = KEVClient(cfg.cisa_kev_url, cfg.community_kev_url, logger, cfg.allow_network)
    llm_client = _llm_client_from_config(config)
    llm_client.ensure_ready()
    logger.info("OrgAwareness: LLM preflight OK provider=%s model=%s", llm_client.provider, llm_client.model)
    progress_bar(100, 100, prefix="OrgAwareness", status="initializing done")

    logger.info("OrgAwareness: fetching KEV IDs")
    kev_ids = _run_with_activity_bar("OrgAwareness", "fetching KEV IDs", kev_client.fetch_ids)
    logger.info("OrgAwareness: KEV IDs loaded=%s", len(kev_ids))
    logger.info("OrgAwareness: fetching NVD published window %s -> %s", start.isoformat(), end.isoformat())
    published_data = _run_with_activity_bar(
        "OrgAwareness",
        "fetching NVD published",
        lambda: nvd_client.fetch_window(start, end, mode="published"),
    )
    logger.info("OrgAwareness: NVD published vulnerabilities=%s", len(published_data))
    logger.info("OrgAwareness: fetching NVD modified window %s -> %s", start.isoformat(), end.isoformat())
    modified_data = _run_with_activity_bar(
        "OrgAwareness",
        "fetching NVD modified",
        lambda: nvd_client.fetch_window(start, end, mode="modified"),
    )
    logger.info("OrgAwareness: NVD modified vulnerabilities=%s", len(modified_data))
    logger.info("OrgAwareness: parsing RSS CVE discovery feeds=%s", len(cfg.rss_feeds))
    rss_hits = _run_with_activity_bar(
        "OrgAwareness",
        "parsing RSS feeds",
        lambda: discover_cves_from_feeds(cfg.rss_feeds, logger, cfg.allow_network),
    )
    logger.info("OrgAwareness: RSS CVE hints discovered=%s", len(rss_hits))
    if len(rss_hits) > cfg.rss_nvd_fetch_max:
        logger.info(
            "OrgAwareness: limiting RSS CVE lookups to first %s of %s hints",
            cfg.rss_nvd_fetch_max,
            len(rss_hits),
        )
        rss_hits = rss_hits[: cfg.rss_nvd_fetch_max]

    results: dict[str, dict[str, Any]] = {}
    vendor_skipped = 0
    excluded_software = 0

    for item in published_data:
        cve = _extract_cve(item)
        if not cve:
            continue
        entry, status = _process_cve(cve, patterns, cfg.excluded_software, kev_ids, source_url=None, source_type="nvd_published")
        if status == "vendor_skipped":
            vendor_skipped += 1
        elif status == "excluded_software":
            excluded_software += 1
        elif entry:
            cve_id = entry.get("vulnerability", {}).get("id")
            if isinstance(cve_id, str) and cve_id:
                results[cve_id] = entry

    for item in modified_data:
        cve = _extract_cve(item)
        if not cve:
            continue
        entry, status = _process_cve(
            cve,
            patterns,
            cfg.excluded_software,
            kev_ids,
            source_url=None,
            source_type="nvd_modified",
            force_modified=True,
        )
        if status == "vendor_skipped":
            vendor_skipped += 1
        elif status == "excluded_software":
            excluded_software += 1
        elif entry:
            cve_id = entry.get("vulnerability", {}).get("id")
            if isinstance(cve_id, str) and cve_id and cve_id not in results:
                results[cve_id] = entry

    rss_added = 0
    consecutive_single_fetch_failures = 0
    total_rss_hits = len(rss_hits)
    for idx, hit in enumerate(rss_hits, start=1):
        progress_bar(idx, max(total_rss_hits, 1), prefix="OrgAwareness", status=f"resolving RSS CVEs {idx}/{total_rss_hits}")
        cve_id = str(hit.get("cve", "")).upper()
        if not cve_id or cve_id in results:
            continue

        cve = nvd_client.fetch_single(cve_id)
        if not cve:
            consecutive_single_fetch_failures += 1
            if consecutive_single_fetch_failures >= cfg.rss_nvd_consecutive_fail_break:
                logger.warning(
                    "OrgAwareness: stopping RSS CVE resolution after %s consecutive NVD fetch failures (likely rate limit)",
                    consecutive_single_fetch_failures,
                )
                break
            continue
        consecutive_single_fetch_failures = 0

        entry, status = _process_cve(
            cve,
            patterns,
            cfg.excluded_software,
            kev_ids,
            source_url=str(hit.get("link", "")) or None,
            source_type="org_rss",
        )
        if status == "vendor_skipped":
            vendor_skipped += 1
            continue
        if status == "excluded_software":
            excluded_software += 1
            continue
        if entry:
            results[cve_id] = entry
            rss_added += 1
    progress_bar(max(total_rss_hits, 1), max(total_rss_hits, 1), prefix="OrgAwareness", status=f"RSS CVE resolution done ({rss_added} added)")
    progress_bar(0, 100, prefix="OrgAwareness", status=f"matching done ({len(results)} CVEs)")
    progress_bar(100, 100, prefix="OrgAwareness", status=f"matching done ({len(results)} CVEs)")

    _refine_with_llm(
        results,
        patterns,
        client=llm_client,
        logger=logger,
        max_items=cfg.llm_refinement_max_items,
    )
    progress_bar(0, 100, prefix="OrgAwareness", status="writing outputs")
    progress_bar(100, 100, prefix="OrgAwareness", status="done")

    items = list(results.values())
    for item in items:
        item.pop("_raw_cpes", None)
    if not items:
        items = [_offline_placeholder()]

    new_count = sum(1 for item in items if not item.get("modified_only"))
    modified_count = sum(1 for item in items if item.get("modified_only"))
    kev_hits = sum(1 for item in items if bool(item.get("vulnerability", {}).get("known_exploited")))

    return {
        "category": "organizational_awareness",
        "generated_at": end.isoformat(timespec="seconds"),
        "window": {
            "hours": cfg.lookback_hours,
            "start": start.isoformat(timespec="seconds"),
            "end": end.isoformat(timespec="seconds"),
        },
        "sources": {
            "nvd_api_base": cfg.nvd_api_base,
            "cisa_kev_url": cfg.cisa_kev_url,
            "community_kev_url": cfg.community_kev_url,
            "rss_feeds": cfg.rss_feeds,
            "network_enabled": cfg.allow_network,
        },
        "summary": {
            "total_matches": len(items),
            "kev_hits": kev_hits,
            "new": new_count,
            "modified": modified_count,
            "vendor_skipped": vendor_skipped,
            "excluded_software": excluded_software,
            "rss_discovered": rss_added,
            "nvd_published_total": len(published_data),
            "nvd_modified_total": len(modified_data),
            "rss_hits_total": len(rss_hits),
        },
        "items": items,
    }


def _process_cve(
    cve: dict[str, Any],
    patterns,
    excluded_software: set[str],
    kev_ids: set[str],
    *,
    source_url: str | None,
    source_type: str,
    force_modified: bool = False,
) -> tuple[dict[str, Any] | None, str | None]:
    """Process and normalize a CVE item with vendor and exclusion checks."""
    vendor = _detect_vendor(cve, patterns)
    if not vendor:
        return None, "vendor_skipped"

    products = [product.lower() for product in collect_cpe_products(cve)]
    if products and all(product in excluded_software for product in products):
        return None, "excluded_software"

    normalized = normalize_cve(
        cve,
        vendor,
        kev_ids,
        source_url=source_url,
        source_type=source_type,
        modified_only=force_modified,
    )

    if not force_modified:
        normalized["modified_only"] = _is_modified_only(normalized)
    normalized["_raw_cpes"] = iter_cpe_uris(cve)

    return normalized, None


def _detect_vendor(cve: dict[str, Any], patterns) -> str | None:
    """Apply vendor detection strategy in priority order."""
    vendor_field = str(cve.get("vendorProject") or cve.get("sourceIdentifier") or "")
    return (
        match_vendor(vendor_field, patterns)
        or extract_vendor_from_cpes(cve, patterns)
        or scan_text_fields_for_vendor(cve, patterns)
    )


def _extract_cve(item: dict[str, Any]) -> dict[str, Any] | None:
    """Extract nested CVE object from NVD vulnerability entry."""
    cve = item.get("cve") if isinstance(item, dict) else None
    return cve if isinstance(cve, dict) else None


def _is_modified_only(entry: dict[str, Any]) -> bool:
    """Infer modified-only state by comparing published vs last_modified."""
    vulnerability = entry.get("vulnerability", {})
    published = vulnerability.get("published")
    modified = vulnerability.get("last_modified")
    if not published:
        return True
    if not modified:
        return False
    return str(modified) > str(published)


def _refine_with_llm(
    results: dict[str, dict[str, Any]],
    patterns,
    *,
    client: LLMClient,
    logger: logging.Logger,
    max_items: int,
) -> None:
    """Apply legacy-style CVE metadata refinement with strict prompt and validation."""
    records = list(results.values())
    if max_items > 0 and len(records) > max_items:
        logger.info(
            "OrgAwareness: LLM refinement limited to first %s of %s matched CVEs",
            max_items,
            len(records),
        )
        records = records[:max_items]
    logger.info("OrgAwareness: starting LLM refinement items=%s", len(records))
    progress_bar(0, max(len(records), 1), prefix="OrgAwareness LLM", status=f"LLM refinement 0/{len(records)}")

    start_ts = datetime.now(timezone.utc)
    for idx, record in enumerate(records, start=1):
        vuln = record.get("vulnerability", {})
        if not isinstance(vuln, dict):
            continue

        cpes = record.get("_raw_cpes")
        if not isinstance(cpes, list):
            cpes = []

        cve_raw = {
            "id": vuln.get("id"),
            "descriptions": [{"lang": "en", "value": str(vuln.get("description", ""))}],
            "configurations": {"nodes": [{"cpeMatch": [{"criteria": cpe} for cpe in cpes]}]},
        }
        current_vendor = str(record.get("vendor", {}).get("name", ""))
        current_cve = str(vuln.get("id") or "unknown-cve")
        _render_llm_progress(idx - 1, len(records), start_ts, current_cve)
        prompt = build_cve_refine_prompt(record, cve_raw, cpes, current_vendor)
        llm_resp = client.generate_json(prompt=prompt, schema="json", temperature=0.0)
        if not isinstance(llm_resp, dict):
            _render_llm_progress(idx, len(records), start_ts, current_cve)
            continue

        vendor_new = llm_resp.get("vendor")
        if isinstance(vendor_new, str) and vendor_new.strip():
            normalized_new = vendor_new.strip().casefold()
            if current_vendor and normalized_new == current_vendor.casefold():
                record.setdefault("vendor", {})["name"] = vendor_new.strip()
            elif match_vendor(vendor_new.strip(), patterns):
                record.setdefault("vendor", {})["name"] = vendor_new.strip()

        desc_new = llm_resp.get("description")
        if isinstance(desc_new, str) and desc_new.strip():
            vuln["description_llm"] = desc_new.strip()

        affected = llm_resp.get("affected")
        if isinstance(affected, list):
            clean_affected: list[dict[str, str]] = []
            for item in affected:
                if not isinstance(item, dict):
                    continue
                product = item.get("product")
                version = item.get("version")
                if not isinstance(product, str) or not product.strip():
                    continue
                normalized = {"product": product.strip()}
                if isinstance(version, str) and version.strip():
                    normalized["version"] = version.strip()
                clean_affected.append(normalized)
            if clean_affected:
                vuln["affected_software"] = clean_affected

        _render_llm_progress(idx, len(records), start_ts, current_cve)


def _llm_client_from_config(app_config: dict[str, Any]) -> LLMClient:
    """Create LLM client using shared app config."""
    llm_cfg = app_config.get("llm", {})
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


def _render_llm_progress(current: int, total: int, start_ts: datetime, current_cve: str) -> None:
    """Render legacy-style LLM refinement progress with ETA and current CVE."""
    now = datetime.now(timezone.utc)
    elapsed = max((now - start_ts).total_seconds(), 0.001)
    remaining = 0.0
    if current > 0 and total > 0:
        remaining = (total - current) * (elapsed / current)
    status = f"total CVE: {current}/{total} | time left: {_format_eta(remaining)} | CVE: {current_cve}"
    progress_bar(current, total if total > 0 else 1, prefix="OrgAwareness LLM", status=status, item=current_cve)


def _format_eta(seconds: float) -> str:
    """Format seconds into legacy ETA text."""
    if seconds <= 0:
        return "ETA 00s"
    mins, secs = divmod(int(seconds), 60)
    hours, mins = divmod(mins, 60)
    if hours:
        return f"ETA {hours}h{mins:02d}m"
    if mins:
        return f"ETA {mins:02d}m{secs:02d}s"
    return f"ETA {secs:02d}s"


def _run_with_activity_bar(prefix: str, status: str, fn):
    """Run a stage as a single monotonic progress bar (0% -> 100%)."""
    progress_bar(0, 100, prefix=prefix, status=status)
    result = fn()
    progress_bar(100, 100, prefix=prefix, status=f"{status} done")
    return result


def _offline_placeholder() -> dict[str, Any]:
    """Return deterministic placeholder when no source data is available."""
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    return {
        "@timestamp": now,
        "vulnerability": {
            "id": "CVE-PLACEHOLDER-0000",
            "description": "Offline starter record. Enable network in org awareness config to fetch real CVEs.",
            "score": {"base": 0.0},
            "severity": "UNKNOWN",
            "known_exploited": False,
            "published": now,
            "last_modified": now,
            "poc_available": False,
            "poc_references": [],
            "references_count": 0,
        },
        "vendor": {"name": "ExampleVendor"},
        "source": {
            "url": "https://nvd.nist.gov/vuln/detail/CVE-PLACEHOLDER-0000",
            "type": "stub",
            "verified": False,
            "discovery_url": None,
        },
        "references": [],
        "modified_only": False,
    }
