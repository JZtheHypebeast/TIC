"""NVD client for organizational awareness collection."""

from __future__ import annotations

import json
import logging
import time
from datetime import datetime, timezone
from typing import Any
from urllib.parse import urlencode

from app.core.http import RateLimiter, fetch_text

# Without an API key NVD allows 5 requests per rolling 30 seconds.
_NVD_LIMITER = RateLimiter(6.0)
_RETRYABLE = {"HTTP 403", "HTTP 429", "HTTP 500", "HTTP 502", "HTTP 503", "HTTP 504", "timed out"}


class NVDClient:
    """Fetches CVE data from the NVD API."""

    PAGE_SIZE = 2000

    def __init__(self, api_base: str, logger: logging.Logger, allow_network: bool) -> None:
        self.api_base = api_base
        self.logger = logger
        self.allow_network = allow_network
        self.errors: list[str] = []

    def fetch_window(self, start: datetime, end: datetime, mode: str) -> list[dict[str, Any]]:
        """Fetch every CVE in a time window (`published` or `modified` mode), following pagination."""
        if not self.allow_network:
            return []

        params: dict[str, Any] = {"resultsPerPage": self.PAGE_SIZE}
        start_ts = start.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")
        end_ts = end.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")

        if mode == "published":
            params["pubStartDate"] = start_ts
            params["pubEndDate"] = end_ts
        else:
            params["lastModStartDate"] = start_ts
            params["lastModEndDate"] = end_ts

        vulnerabilities: list[dict[str, Any]] = []
        while True:
            payload = self._get({**params, "startIndex": len(vulnerabilities)})
            if payload is None:
                break
            page = payload.get("vulnerabilities", [])
            if not isinstance(page, list) or not page:
                break
            vulnerabilities.extend(page)
            if len(vulnerabilities) >= int(payload.get("totalResults") or 0):
                break
        return vulnerabilities

    def fetch_single(self, cve_id: str) -> dict[str, Any] | None:
        """Fetch a single CVE object by CVE ID."""
        if not self.allow_network:
            return None

        payload = self._get({"cveId": cve_id})
        vulnerabilities = payload.get("vulnerabilities", []) if payload else []
        if not isinstance(vulnerabilities, list) or not vulnerabilities:
            return None

        first = vulnerabilities[0]
        if not isinstance(first, dict):
            return None

        cve = first.get("cve")
        return cve if isinstance(cve, dict) else None

    def _get(self, params: dict[str, Any]) -> dict[str, Any] | None:
        """Paced GET with retries for NVD's rate limiting and transient errors."""
        url = f"{self.api_base}?{urlencode(params)}"
        error = ""
        for attempt in range(4):
            _NVD_LIMITER.wait()
            body, error = fetch_text(url, user_agent="TIC-OrgAwareness/1.0", timeout=90)
            if error is None:
                try:
                    data = json.loads(body)
                except json.JSONDecodeError:
                    error = "invalid JSON"
                else:
                    return data if isinstance(data, dict) else None
            if error not in _RETRYABLE or attempt == 3:
                break
            time.sleep(10 * (attempt + 1))
        self.logger.warning("OrgAwareness: NVD request failed (%s) url=%s", error, url)
        self.errors.append(str(error))
        return None
