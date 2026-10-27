"""Collection orchestrator for organizational awareness."""

from __future__ import annotations

import logging
from datetime import datetime, timedelta, timezone
from typing import Any, Callable

from app.core.http import map_concurrently
from app.core.progress import progress_bar
from app.services.llm.client import LLMClient
from app.services.llm.prompts.organizational_awareness import build_cve_refine_prompt, summarize_versions
from app.services.organizational_awareness.config import OrgAwarenessConfig
from app.services.organizational_awareness.cve_org_client import CVEOrgClient
from app.services.organizational_awareness.epss_client import EPSS_API, fetch_epss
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

_MAX_CONSECUTIVE_LLM_FAILURES = 3
# Versions the model fills in when it has none; the report shows just the product instead.
_PLACEHOLDER_VERSIONS = {"affected", "unknown", "n/a", "none", "*", "-"}


def collect(config: dict[str, Any], logger: logging.Logger) -> dict[str, Any]:
    """Run organizational awareness collection using isolated org-awareness sources."""
    cfg = OrgAwarenessConfig.from_app_config(config)
    patterns = build_vendor_patterns(cfg.vendors)

    end = datetime.now(timezone.utc)
    start = end - timedelta(hours=cfg.lookback_hours)
    progress_bar(0, 100, prefix="OrgAwareness", status="initializing")

    nvd_client = NVDClient(cfg.nvd_api_base, logger, cfg.allow_network)
    kev_client = KEVClient(cfg.cisa_kev_url, cfg.community_kev_url, logger, cfg.allow_network)
    cve_org = CVEOrgClient(logger, cfg.allow_network, cfg.cve_org_api_base)
    llm_client = _llm_client_from_config(config)
    llm_client.ensure_ready()
    logger.info("OrgAwareness: LLM preflight OK provider=%s model=%s", llm_client.provider, llm_client.model)
    progress_bar(100, 100, prefix="OrgAwareness", status="initializing done")

    logger.info("OrgAwareness: fetching KEV IDs")
    kev_catalog = _run_with_activity_bar("OrgAwareness", "fetching KEV IDs", kev_client.fetch_catalog)
    logger.info("OrgAwareness: KEV IDs loaded=%s", len(kev_catalog))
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
    feed_health: list[dict[str, Any]] = []
    rss_hits = _run_with_activity_bar(
        "OrgAwareness",
        "parsing RSS feeds",
        lambda: discover_cves_from_feeds(cfg.rss_feeds, logger, cfg.allow_network, health=feed_health),
    )
    # One lookup per CVE; the first article that mentioned it is kept as the discovery link.
    unique_hits: dict[str, dict[str, str]] = {}
    for hit in rss_hits:
        unique_hits.setdefault(str(hit.get("cve", "")).upper(), hit)
    rss_hits = [hit for cve_id, hit in unique_hits.items() if cve_id]
    logger.info("OrgAwareness: RSS CVE hints discovered=%s", len(rss_hits))
    if len(rss_hits) > cfg.rss_nvd_fetch_max:
        logger.info(
            "OrgAwareness: limiting RSS CVE lookups to first %s of %s hints",
            cfg.rss_nvd_fetch_max,
            len(rss_hits),
        )
        rss_hits = rss_hits[: cfg.rss_nvd_fetch_max]

    results: dict[str, dict[str, Any]] = {}
    tally = {"vendor_skipped": 0, "excluded_software": 0}
    cve_org_lookups = 0

    def lookup_cve_org(cve_id: str, prefetched: _Prefetched | None = None) -> dict[str, Any] | None:
        nonlocal cve_org_lookups
        if cve_org_lookups >= cfg.cve_org_lookup_max:
            return None
        cve_org_lookups += 1
        return prefetched.take(cve_id) if prefetched else cve_org.fetch(cve_id)

    def prefetch_cve_org(cve_ids: list[str]) -> _Prefetched:
        # Start the lookups a loop is about to make (within the budget left) so their network waits overlap.
        return _Prefetched(cve_org.fetch, cve_ids[: max(0, cfg.cve_org_lookup_max - cve_org_lookups)])

    def keep(entry: dict[str, Any] | None, status: str | None, *, overwrite: bool = True) -> bool:
        if status in tally:
            tally[status] += 1
            return False
        cve_id = entry.get("vulnerability", {}).get("id") if entry else None
        if not isinstance(cve_id, str) or not cve_id or (not overwrite and cve_id in results):
            return False
        results[cve_id] = entry
        return True

    awaiting_analysis: list[dict[str, Any]] = []
    for item in published_data:
        cve = _extract_cve(item)
        if not cve:
            continue
        entry, status = _process_cve(cve, patterns, cfg.excluded_software, kev_catalog, source_url=None, source_type="nvd_published")
        if status == "vendor_skipped" and not iter_cpe_uris(cve):
            # NVD has not analysed it yet (no CPEs); the CNA record on CVE.org names the vendor.
            awaiting_analysis.append(cve)
            continue
        keep(entry, status)

    for item in modified_data:
        cve = _extract_cve(item)
        if not cve:
            continue
        entry, status = _process_cve(
            cve,
            patterns,
            cfg.excluded_software,
            kev_catalog,
            source_url=None,
            source_type="nvd_modified",
            force_modified=True,
        )
        keep(entry, status, overwrite=False)

    rss_added = 0
    nvd_fallbacks = 0
    consecutive_single_fetch_failures = 0
    total_rss_hits = len(rss_hits)
    rss_lookups = prefetch_cve_org([cve_id for cve_id in (str(hit.get("cve", "")).upper() for hit in rss_hits) if cve_id and cve_id not in results])
    for idx, hit in enumerate(rss_hits, start=1):
        progress_bar(idx, max(total_rss_hits, 1), prefix="OrgAwareness", status=f"resolving RSS CVEs {idx}/{total_rss_hits}")
        cve_id = str(hit.get("cve", "")).upper()
        if not cve_id or cve_id in results:
            continue

        # CVE.org first: no key and no NVD rate limit. NVD single lookups (6 s apart) only as a small fallback.
        cve = lookup_cve_org(cve_id, rss_lookups)
        if cve is None and nvd_fallbacks < 10:
            nvd_fallbacks += 1
            cve = nvd_client.fetch_single(cve_id)
        if not cve:
            consecutive_single_fetch_failures += 1
            if consecutive_single_fetch_failures >= cfg.rss_nvd_consecutive_fail_break:
                logger.warning(
                    "OrgAwareness: stopping RSS CVE resolution after %s consecutive lookup failures",
                    consecutive_single_fetch_failures,
                )
                break
            continue
        consecutive_single_fetch_failures = 0

        entry, status = _process_cve(
            cve,
            patterns,
            cfg.excluded_software,
            kev_catalog,
            source_url=str(hit.get("link", "")) or None,
            source_type="org_rss",
        )
        if keep(entry, status):
            rss_added += 1
    rss_lookups.close()
    progress_bar(max(total_rss_hits, 1), max(total_rss_hits, 1), prefix="OrgAwareness", status=f"RSS CVE resolution done ({rss_added} added)")

    # CVEs CISA added to KEV inside the window: often older CVEs that no NVD window would surface.
    window_start_day = start.date().isoformat()
    kev_added = 0
    newly_added = [cve_id for cve_id, details in kev_catalog.items() if str(details.get("date_added") or "") >= window_start_day]
    kev_lookups = prefetch_cve_org([cve_id for cve_id in newly_added if cve_id not in results])
    for idx, cve_id in enumerate(newly_added, start=1):
        progress_bar(idx, max(len(newly_added), 1), prefix="OrgAwareness", status=f"resolving KEV additions {idx}/{len(newly_added)}")
        if cve_id not in results:
            cve = lookup_cve_org(cve_id, kev_lookups)
            if not cve:
                continue
            kev_vendor = str(kev_catalog[cve_id].get("vendor") or "")
            if kev_vendor:
                cve["vendorProject"] = kev_vendor
            entry, status = _process_cve(
                cve,
                patterns,
                cfg.excluded_software,
                kev_catalog,
                source_url=f"https://www.cisa.gov/known-exploited-vulnerabilities-catalog?search_api_fulltext={cve_id}",
                source_type="kev_added",
            )
            if not keep(entry, status):
                continue
        results[cve_id]["vulnerability"].setdefault("kev", {})["newly_added"] = True
        kev_added += 1
    kev_lookups.close()

    # Lowest-value lookups last, with whatever CVE.org budget remains: news-mentioned CVEs and KEV
    # additions above matter more than vendor checks on fresh CVEs NVD has not analysed yet.
    cna_matched = 0
    cna_lookups = prefetch_cve_org([str(cve.get("id") or "") for cve in awaiting_analysis])
    for idx, cve in enumerate(awaiting_analysis, start=1):
        progress_bar(idx, max(len(awaiting_analysis), 1), prefix="OrgAwareness", status=f"checking CVE.org {idx}/{len(awaiting_analysis)}")
        record = lookup_cve_org(str(cve.get("id") or ""), cna_lookups)
        merged = _merge_cna_record(cve, record) if record else cve
        entry, status = _process_cve(merged, patterns, cfg.excluded_software, kev_catalog, source_url=None, source_type="nvd_published")
        if keep(entry, status) and record:
            cna_matched += 1
    cna_lookups.close()
    if awaiting_analysis:
        progress_bar(len(awaiting_analysis), len(awaiting_analysis), prefix="OrgAwareness", status=f"checking CVE.org done ({cna_matched} matched)")

    epss_scores: dict[str, dict[str, Any]] = {}
    if cfg.epss_enabled:
        epss_scores = _run_with_activity_bar(
            "OrgAwareness",
            "fetching EPSS scores",
            lambda: fetch_epss(list(results), logger, cfg.allow_network),
        )
        for cve_id, entry in results.items():
            if cve_id in epss_scores:
                entry["vulnerability"]["epss"] = epss_scores[cve_id]
    progress_bar(0, 100, prefix="OrgAwareness", status=f"matching done ({len(results)} CVEs)")
    progress_bar(100, 100, prefix="OrgAwareness", status=f"matching done ({len(results)} CVEs)")

    llm_failed = _refine_with_llm(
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
            "cve_org_api_base": cfg.cve_org_api_base,
            "epss_api": EPSS_API if cfg.epss_enabled else None,
            "rss_feeds": cfg.rss_feeds,
            "network_enabled": cfg.allow_network,
            "feed_health": feed_health,
        },
        "summary": {
            "total_matches": len(items),
            "kev_hits": kev_hits,
            "kev_added": kev_added,
            "new": new_count,
            "modified": modified_count,
            "vendor_skipped": tally["vendor_skipped"],
            "excluded_software": tally["excluded_software"],
            "rss_discovered": rss_added,
            "nvd_published_total": len(published_data),
            "nvd_modified_total": len(modified_data),
            "nvd_errors": nvd_client.errors,
            "rss_hits_total": len(rss_hits),
            "cve_org_lookups": cve_org_lookups,
            "cve_org_vendor_matches": cna_matched,
            "epss_scored": len([item for item in items if item.get("vulnerability", {}).get("epss")]),
            "llm_refinement_failed": llm_failed,
        },
        "items": items,
    }


class _Prefetched:
    """fn(key) for keys in order, computed a few at a time ahead of use; take(key) hands them out one by one."""

    def __init__(self, fn: Callable[[str], Any], keys: list[str]) -> None:
        self._fn = fn
        self._results = map_concurrently(lambda key: (key, fn(key)), keys)

    def take(self, key: str) -> Any:
        for done, value in self._results:
            if done == key:
                return value
        return self._fn(key)  # not planned ahead

    def close(self) -> None:
        """Cancel lookups not started yet, e.g. after the loop stopped early."""
        self._results.close()


def _merge_cna_record(nvd_cve: dict[str, Any], record: dict[str, Any]) -> dict[str, Any]:
    """Add the CNA's vendor/product (and CPEs or scores NVD has not added yet) to an NVD record."""
    merged = dict(nvd_cve)
    merged["vendorProject"] = record.get("vendorProject") or ""
    merged["affectedProducts"] = record.get("affectedProducts") or []
    if not iter_cpe_uris(nvd_cve) and record.get("configurations"):
        merged["configurations"] = record["configurations"]
    if not (nvd_cve.get("metrics") or {}) and record.get("metrics"):
        merged["metrics"] = record["metrics"]
    return merged


def _process_cve(
    cve: dict[str, Any],
    patterns,
    excluded_software: set[str],
    kev_ids: set[str] | dict[str, dict[str, Any]],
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
    affected = " ; ".join(str(product) for product in cve.get("affectedProducts") or [])
    return (
        match_vendor(vendor_field, patterns)
        or match_vendor(affected, patterns)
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
) -> int:
    """Apply legacy-style CVE metadata refinement with strict prompt and validation.

    Returns how many CVEs could not be refined; those keep their NVD/CNA text.
    """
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
    failed = 0
    consecutive_failures = 0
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
        try:
            llm_resp = client.generate_json(prompt=prompt, schema="json", temperature=0.0)
            consecutive_failures = 0
        except RuntimeError as exc:
            # Refinement only polishes text the record already has, so a failed CVE keeps its
            # NVD/CNA description instead of discarding the whole collection. Repeated failures
            # mean Ollama itself is unhealthy: stop refining rather than time out on every CVE.
            failed += 1
            consecutive_failures += 1
            logger.warning("OrgAwareness: LLM refinement failed for %s (%s/%s): %s", current_cve, idx, len(records), exc)
            if consecutive_failures >= _MAX_CONSECUTIVE_LLM_FAILURES:
                skipped = len(records) - idx
                logger.warning("OrgAwareness: stopping LLM refinement after %s consecutive failures; %s CVEs left unrefined", consecutive_failures, skipped)
                failed += skipped
                break
            _render_llm_progress(idx, len(records), start_ts, current_cve)
            continue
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
            # The model sometimes still answers one object per version; fold them into one line per product.
            versions_by_product: dict[str, tuple[str, list[str]]] = {}
            for item in affected:
                if not isinstance(item, dict):
                    continue
                product = item.get("product")
                version = item.get("version")
                if not isinstance(product, str) or not product.strip():
                    continue
                _, versions = versions_by_product.setdefault(product.strip().casefold(), (product.strip(), []))
                version = version.strip() if isinstance(version, str) else ""
                if version and version.casefold() not in _PLACEHOLDER_VERSIONS and version not in versions:
                    versions.append(version)
            clean_affected: list[dict[str, str]] = []
            for product, versions in versions_by_product.values():
                normalized = {"product": product}
                if versions:
                    normalized["version"] = summarize_versions(versions)
                clean_affected.append(normalized)
            if clean_affected:
                vuln["affected_software"] = clean_affected

        _render_llm_progress(idx, len(records), start_ts, current_cve)
    return failed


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
