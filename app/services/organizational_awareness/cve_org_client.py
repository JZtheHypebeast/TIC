"""CVE.org (CVE Services) client: authoritative CNA records, no API key, available before NVD analysis."""

from __future__ import annotations

import json
import logging
import threading
from typing import Any

from app.core.http import RateLimiter, fetch_text

_CVE_ORG_LIMITER = RateLimiter(0.25)
_METRIC_KEYS = (("cvssV3_1", "cvssMetricV31"), ("cvssV4_0", "cvssMetricV40"), ("cvssV3_0", "cvssMetricV30"), ("cvssV2_0", "cvssMetricV2"))


class CVEOrgClient:
    """Fetches CVE JSON 5 records and converts them to the NVD 2.0 shape the pipeline expects."""

    def __init__(self, logger: logging.Logger, allow_network: bool, api_base: str = "https://cveawg.mitre.org/api/cve/") -> None:
        self.logger = logger
        self.allow_network = allow_network
        self.api_base = api_base.rstrip("/") + "/"
        self.failures = 0
        self._lock = threading.Lock()  # fetch runs on several threads at once

    def fetch(self, cve_id: str) -> dict[str, Any] | None:
        """Return an NVD-shaped CVE dict for `cve_id`, or None when unavailable."""
        if not self.allow_network:
            return None
        _CVE_ORG_LIMITER.wait()
        body, error = fetch_text(f"{self.api_base}{cve_id}", user_agent="TIC-OrgAwareness/1.0", timeout=30)
        if error:
            with self._lock:
                self.failures += 1
            self.logger.debug("CVE.org fetch failed cve=%s err=%s", cve_id, error)
            return None
        try:
            record = json.loads(body)
        except json.JSONDecodeError:
            with self._lock:
                self.failures += 1
            return None
        return to_nvd_shape(record) if isinstance(record, dict) else None


def to_nvd_shape(record: dict[str, Any]) -> dict[str, Any] | None:
    """Convert a CVE JSON 5 record (CNA + ADP containers) into an NVD API 2.0 `cve` object."""
    meta = record.get("cveMetadata") or {}
    cve_id = str(meta.get("cveId") or "")
    if not cve_id or str(meta.get("state") or "").upper() == "REJECTED":
        return None
    containers = record.get("containers") or {}
    cna = containers.get("cna") or {}
    blocks = [cna, *[adp for adp in containers.get("adp") or [] if isinstance(adp, dict)]]

    metrics: dict[str, list[dict[str, Any]]] = {}
    for block in blocks:
        source = str((block.get("providerMetadata") or {}).get("shortName") or "")
        for metric in block.get("metrics") or []:
            if not isinstance(metric, dict):
                continue
            for cve_key, nvd_key in _METRIC_KEYS:
                data = metric.get(cve_key)
                if isinstance(data, dict) and data.get("baseScore") is not None:
                    metrics.setdefault(nvd_key, []).append(
                        {
                            "source": source,
                            "cvssData": {
                                "version": data.get("version"),
                                "baseScore": data.get("baseScore"),
                                "baseSeverity": data.get("baseSeverity"),
                                "vectorString": data.get("vectorString"),
                            },
                        }
                    )

    affected = [item for block in blocks for item in block.get("affected") or [] if isinstance(item, dict)]
    cpes = [cpe for item in affected for cpe in item.get("cpes") or [] if isinstance(cpe, str)]
    vendors = [str(item.get("vendor") or "").strip() for item in affected]
    vendors = [vendor for vendor in vendors if vendor and vendor.lower() != "n/a"]
    products = [f"{item.get('vendor') or ''} {item.get('product') or ''}".strip() for item in affected]
    return {
        "id": cve_id,
        "sourceIdentifier": meta.get("assignerShortName"),
        "published": meta.get("datePublished"),
        "lastModified": meta.get("dateUpdated"),
        "descriptions": [
            {"lang": str(item.get("lang") or "en")[:2], "value": str(item.get("value") or "")}
            for item in cna.get("descriptions") or []
            if isinstance(item, dict)
        ],
        "metrics": metrics,
        "references": [
            {"url": item.get("url"), "tags": item.get("tags") or []}
            for item in cna.get("references") or []
            if isinstance(item, dict) and item.get("url")
        ],
        "configurations": [{"nodes": [{"cpeMatch": [{"criteria": cpe, "vulnerable": True} for cpe in cpes]}]}] if cpes else [],
        "vendorProject": vendors[0] if vendors else "",
        "affectedProducts": [product for product in products if product],
    }
