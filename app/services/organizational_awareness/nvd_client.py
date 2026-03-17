"""NVD client for organizational awareness collection."""

from __future__ import annotations

import logging
from datetime import datetime, timezone
from typing import Any

from app.services.organizational_awareness.http_client import get_json


class NVDClient:
    """Fetches CVE data from the NVD API."""

    def __init__(self, api_base: str, logger: logging.Logger, allow_network: bool) -> None:
        self.api_base = api_base
        self.logger = logger
        self.allow_network = allow_network

    def fetch_window(self, start: datetime, end: datetime, mode: str) -> list[dict[str, Any]]:
        """Fetch CVEs for a time window in `published` or `modified` mode."""
        if not self.allow_network:
            return []

        params: dict[str, Any] = {"resultsPerPage": 2000}
        start_ts = start.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")
        end_ts = end.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")

        if mode == "published":
            params["pubStartDate"] = start_ts
            params["pubEndDate"] = end_ts
        else:
            params["lastModStartDate"] = start_ts
            params["lastModEndDate"] = end_ts

        payload = get_json(self.api_base, self.logger, params=params)
        vulnerabilities = payload.get("vulnerabilities", [])
        return vulnerabilities if isinstance(vulnerabilities, list) else []

    def fetch_single(self, cve_id: str) -> dict[str, Any] | None:
        """Fetch a single CVE object by CVE ID."""
        if not self.allow_network:
            return None

        payload = get_json(self.api_base, self.logger, params={"cveId": cve_id})
        vulnerabilities = payload.get("vulnerabilities", [])
        if not isinstance(vulnerabilities, list) or not vulnerabilities:
            return None

        first = vulnerabilities[0]
        if not isinstance(first, dict):
            return None

        cve = first.get("cve")
        return cve if isinstance(cve, dict) else None
