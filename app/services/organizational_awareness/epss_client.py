"""FIRST EPSS client: probability that a CVE is exploited in the next 30 days (public API, no key)."""

from __future__ import annotations

import json
import logging
from typing import Any
from urllib.parse import quote

from app.core.http import fetch_text, map_concurrently

EPSS_API = "https://api.first.org/data/v1/epss"
_BATCH = 80  # keeps the comma-separated query comfortably under URL length limits


def fetch_epss(cve_ids: list[str], logger: logging.Logger, allow_network: bool) -> dict[str, dict[str, Any]]:
    """Return {CVE ID: {"score": float, "percentile": float, "date": str}} for the CVEs EPSS knows."""
    if not allow_network or not cve_ids:
        return {}
    scores: dict[str, dict[str, Any]] = {}
    unique = sorted({cve_id.upper() for cve_id in cve_ids if cve_id})
    urls = [f"{EPSS_API}?cve={quote(','.join(unique[offset : offset + _BATCH]), safe=',')}" for offset in range(0, len(unique), _BATCH)]
    for body, error in map_concurrently(lambda url: fetch_text(url, user_agent="TIC-OrgAwareness/1.0", timeout=30), urls, workers=4):
        if error:
            logger.warning("OrgAwareness: EPSS lookup failed (%s)", error)
            continue
        try:
            rows = json.loads(body).get("data", [])
        except (json.JSONDecodeError, AttributeError):
            continue
        for row in rows if isinstance(rows, list) else []:
            try:
                scores[str(row["cve"]).upper()] = {"score": float(row["epss"]), "percentile": float(row["percentile"]), "date": row.get("date")}
            except (KeyError, TypeError, ValueError):
                continue
    return scores
