"""KEV client for organizational awareness collection."""

from __future__ import annotations

import logging

from app.services.organizational_awareness.http_client import get_json


class KEVClient:
    """Fetches and merges KEV CVE IDs from configured sources."""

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
        if not self.allow_network:
            return set()

        kev_ids: set[str] = set()
        for url in [self.cisa_kev_url, self.community_kev_url]:
            payload = get_json(url, self.logger)
            vulnerabilities = payload.get("vulnerabilities", [])
            if not isinstance(vulnerabilities, list):
                continue
            for item in vulnerabilities:
                if not isinstance(item, dict):
                    continue
                cve_id = item.get("cveID") or item.get("cve_id")
                if isinstance(cve_id, str) and cve_id.strip():
                    kev_ids.add(cve_id.strip().upper())
        return kev_ids
