"""Configuration model for the articles pipeline."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


DEFAULT_ARTICLE_FEEDS = [
    "https://gbhackers.com/feed/",
    "https://www.bleepingcomputer.com/feed/",
    "https://thehackernews.com/feeds/posts/default",
    "https://www.securityweek.com/feed",
]


@dataclass(frozen=True)
class ArticlesConfig:
    """Typed settings for article collection and preprocessing."""

    lookback_hours: int
    allow_network: bool
    include_entries_without_date: bool
    rss_feeds: list[str]
    min_text_words: int

    @classmethod
    def from_app_config(cls, app_config: dict[str, Any]) -> "ArticlesConfig":
        """Construct articles config from app-level settings."""
        block = app_config.get("articles", {})
        feeds = _parse_csv(block.get("rss_feeds_csv"), DEFAULT_ARTICLE_FEEDS)
        return cls(
            lookback_hours=int(block.get("lookback_hours", 24)),
            allow_network=bool(block.get("allow_network", False)),
            include_entries_without_date=bool(block.get("include_entries_without_date", True)),
            rss_feeds=feeds,
            min_text_words=int(block.get("min_text_words", 30)),
        )


def _parse_csv(value: Any, default: list[str]) -> list[str]:
    """Parse comma-separated list values used by lightweight YAML fallback."""
    if not value:
        return list(default)
    if isinstance(value, list):
        return [str(item).strip() for item in value if str(item).strip()]
    parsed = [part.strip() for part in str(value).split(",")]
    return [part for part in parsed if part]
