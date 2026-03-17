"""Configuration model for the organizational awareness service."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


DEFAULT_VENDORS = [
    "Microsoft",
    "Cisco",
    "VMware",
    "Fortra",
    "Fortinet",
    "Palo Alto Networks",
    "Citrix",
    "Elastic",
]

DEFAULT_EXCLUDED_SOFTWARE = ["join", "grassroot"]

DEFAULT_RSS_FEEDS = [
    "https://gbhackers.com/feed/",
    "https://www.bleepingcomputer.com/feed/",
    "https://thehackernews.com/feeds/posts/default",
    "https://www.securityweek.com/feed",
    "https://advisories.ncsc.nl/rss/advisories",
]


@dataclass(frozen=True)
class OrgAwarenessConfig:
    """Typed config for organizational awareness source settings and behavior."""

    lookback_hours: int
    allow_network: bool
    nvd_api_base: str
    cisa_kev_url: str
    community_kev_url: str
    vendors: list[str]
    excluded_software: set[str]
    rss_feeds: list[str]
    llm_refinement_enabled: bool
    llm_refinement_max_items: int

    @classmethod
    def from_app_config(cls, app_config: dict[str, Any]) -> "OrgAwarenessConfig":
        """Build typed config from loaded app settings."""
        block = app_config.get("organizational_awareness", {})

        vendors = _parse_csv(block.get("vendors_csv"), DEFAULT_VENDORS)
        excluded = {
            item.lower() for item in _parse_csv(block.get("excluded_software_csv"), DEFAULT_EXCLUDED_SOFTWARE)
        }
        feeds = _parse_csv(block.get("rss_feeds_csv"), DEFAULT_RSS_FEEDS)

        return cls(
            lookback_hours=int(block.get("lookback_hours", 24)),
            allow_network=bool(block.get("allow_network", False)),
            nvd_api_base=str(
                block.get("nvd_api_base", "https://services.nvd.nist.gov/rest/json/cves/2.0")
            ),
            cisa_kev_url=str(
                block.get(
                    "cisa_kev_url",
                    "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json",
                )
            ),
            community_kev_url=str(block.get("community_kev_url", "https://kevin.gtfkd.com/kev")),
            vendors=vendors,
            excluded_software=excluded,
            rss_feeds=feeds,
            llm_refinement_enabled=bool(block.get("llm_refinement_enabled", False)),
            llm_refinement_max_items=max(0, int(block.get("llm_refinement_max_items", 150))),
        )


def _parse_csv(value: Any, default: list[str]) -> list[str]:
    """Parse a comma-separated config value into a clean list."""
    if not value:
        return list(default)
    if isinstance(value, list):
        return [str(item).strip() for item in value if str(item).strip()]

    parsed = [part.strip() for part in str(value).split(",")]
    cleaned = [part for part in parsed if part]
    return cleaned if cleaned else list(default)
