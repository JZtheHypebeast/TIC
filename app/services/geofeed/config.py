"""Configuration model for geofeed pipeline."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


DEFAULT_GEOFEED_FEEDS = [
    "https://news.usni.org/feed",
    "https://www.maritime-executive.com/rss",
    "https://liveuamap.com/rss",
]

DEFAULT_SIGNAL_WEIGHTS = {
    "airstrike": 4.0,
    "missile": 4.0,
    "blockade": 5.0,
    "interdiction": 4.0,
    "incursion": 4.0,
    "sanctions": 3.0,
    "state of emergency": 3.0,
}

DEFAULT_AMPLIFIERS = {
    "port": 1.0,
    "pipeline": 2.0,
    "refinery": 2.0,
    "carrier": 3.0,
    "task force": 2.0,
}

DEFAULT_DAMPENERS = {
    "exercise": 2.0,
    "drill": 2.0,
    "analysis": 1.0,
    "opinion": 2.0,
}

DEFAULT_RISK_THRESHOLDS = {"high": 9.0, "elevated": 6.0, "moderate": 3.0}
DEFAULT_DECISION_THRESHOLDS = {"prepare_score": 6.0, "action_required_score": 8.0}
DEFAULT_DECISION_PREPARE_RISKS = ["Elevated", "High"]
DEFAULT_DECISION_ACTION_REQUIRED_RISKS = ["High"]
DEFAULT_RELEVANCE_EXCLUDE_TERMS = [
    "movie",
    "film",
    "box office",
    "trailer",
    "tv series",
    "tv show",
    "episode",
    "season finale",
    "netflix",
    "hbo",
    "disney+",
    "prime video",
    "celebrity",
    "red carpet",
    "oscars",
    "grammys",
    "billboard",
    "concert tour",
    "premiere",
    "sitcom",
    "reality show",
    "yankees",
    "nba",
    "nfl",
    "mlb",
    "uefa",
    "fifa",
    "premier league",
    "world cup qualifier",
    "matchday",
]


@dataclass(frozen=True)
class GeoFeedConfig:
    """Typed settings for geofeed collection and scoring."""

    lookback_hours: int
    allow_network: bool
    rss_feeds: list[str]
    max_items_per_feed: int
    compare_enabled: bool
    compare_mode: str
    compare_strict: bool
    signal_weights: dict[str, float]
    amplifiers: dict[str, float]
    dampeners: dict[str, float]
    risk_thresholds: dict[str, float]
    decision_thresholds: dict[str, float]
    decision_prepare_risks: set[str]
    decision_action_required_risks: set[str]
    relevance_filter_enabled: bool
    relevance_exclude_terms: list[str]

    @classmethod
    def from_app_config(cls, app_config: dict[str, Any]) -> "GeoFeedConfig":
        """Build geofeed config from app settings."""
        block = app_config.get("geofeed", {})
        return cls(
            lookback_hours=int(block.get("lookback_hours", 24)),
            allow_network=bool(block.get("allow_network", True)),
            rss_feeds=_parse_csv(block.get("rss_feeds_csv"), DEFAULT_GEOFEED_FEEDS),
            max_items_per_feed=int(block.get("max_items_per_feed", 30)),
            compare_enabled=bool(block.get("compare_enabled", False)),
            compare_mode=str(block.get("compare_mode", "latest")),
            compare_strict=bool(block.get("compare_strict", False)),
            signal_weights=_parse_weights(block.get("signal_weights_csv"), DEFAULT_SIGNAL_WEIGHTS),
            amplifiers=_parse_weights(block.get("amplifiers_csv"), DEFAULT_AMPLIFIERS),
            dampeners=_parse_weights(block.get("dampeners_csv"), DEFAULT_DAMPENERS),
            risk_thresholds=_parse_weights(block.get("risk_thresholds_csv"), DEFAULT_RISK_THRESHOLDS),
            decision_thresholds=_parse_weights(block.get("decision_thresholds_csv"), DEFAULT_DECISION_THRESHOLDS),
            decision_prepare_risks={x.title() for x in _parse_csv(block.get("decision_prepare_risk_csv"), DEFAULT_DECISION_PREPARE_RISKS)},
            decision_action_required_risks={
                x.title() for x in _parse_csv(block.get("decision_action_required_risk_csv"), DEFAULT_DECISION_ACTION_REQUIRED_RISKS)
            },
            relevance_filter_enabled=bool(block.get("relevance_filter_enabled", True)),
            relevance_exclude_terms=_parse_csv(
                block.get("relevance_exclude_terms_csv"),
                DEFAULT_RELEVANCE_EXCLUDE_TERMS,
            ),
        )


def _parse_csv(value: Any, default: list[str]) -> list[str]:
    """Parse comma-separated lists used in lightweight config."""
    if not value:
        return list(default)
    if isinstance(value, list):
        return [str(item).strip() for item in value if str(item).strip()]
    return [part.strip() for part in str(value).split(",") if part.strip()]


def _parse_weights(value: Any, default: dict[str, float]) -> dict[str, float]:
    """Parse key:value comma-separated weights into float dict."""
    if not value:
        return dict(default)

    if isinstance(value, dict):
        parsed: dict[str, float] = {}
        for key, raw in value.items():
            try:
                parsed[str(key)] = float(raw)
            except (TypeError, ValueError):
                continue
        return parsed or dict(default)

    parsed: dict[str, float] = {}
    for part in str(value).split(","):
        chunk = part.strip()
        if not chunk or ":" not in chunk:
            continue
        key, raw = chunk.split(":", 1)
        key = key.strip()
        raw = raw.strip()
        if not key:
            continue
        try:
            parsed[key] = float(raw)
        except ValueError:
            continue
    return parsed or dict(default)
