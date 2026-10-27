"""KEV client for organizational awareness collection."""

from __future__ import annotations

import logging
from typing import Any

from app.core.http import map_concurrently
from app.services.organizational_awareness.http_client import get_json


class KEVClient:
    """Fetches and merges KEV entries from configured sources."""

    def __init__(
        self,
        cisa_kev_url: str,
        community_kev_url: str,
        logger: logging.Logger,
        allow_network: bool,
    ) -> None:
        self.cisa_kev_url = cisa_kev_url
        self.community_kev_url = community_kev_url
        self.logger = logger
        self.allow_network = allow_network

    def fetch_ids(self) -> set[str]:
        """Return uppercase KEV CVE IDs from all KEV sources."""
        return set(self.fetch_catalog())

    def fetch_catalog(self) -> dict[str, dict[str, Any]]:
        """Return KEV details keyed by uppercase CVE ID; CISA's fields win over community data."""
        if not self.allow_network:
            return {}

        catalog: dict[str, dict[str, Any]] = {}
        urls = [self.community_kev_url, self.cisa_kev_url]
        for payload in map_concurrently(lambda url: get_json(url, self.logger), urls):
            vulnerabilities = payload.get("vulnerabilities", [])
            if not isinstance(vulnerabilities, list):
                continue
            for item in vulnerabilities:
                if not isinstance(item, dict):
                    continue
                cve_id = item.get("cveID") or item.get("cve_id")
                if not isinstance(cve_id, str) or not cve_id.strip():
                    continue
                details = {
                    "date_added": item.get("dateAdded") or item.get("date_added"),
                    "due_date": item.get("dueDate") or item.get("due_date"),
                    "ransomware_use": item.get("knownRansomwareCampaignUse") or item.get("known_ransomware_campaign_use"),
                    "vendor": item.get("vendorProject") or item.get("vendor_project"),
                    "product": item.get("product"),
                    "name": item.get("vulnerabilityName") or item.get("vulnerability_name"),
                    "required_action": item.get("requiredAction") or item.get("required_action"),
                }
                entry = catalog.setdefault(cve_id.strip().upper(), {})
                entry.update({key: value for key, value in details.items() if value})
        return catalog
