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

DEFAULT_CLASSIFICATION_WEIGHTS: dict[str, dict[str, float]] = {
    "active_exploitation": {
        "actively exploited": 6.0,
        "in the wild": 6.0,
        "zero-day": 5.0,
        "proof-of-concept": 3.0,
        "poc": 2.0,
        "rce": 3.0,
        "remote code execution": 4.0,
    },
    "malware_campaign": {
        "ransomware": 5.0,
        "malware": 4.0,
        "botnet": 4.0,
        "campaign": 3.0,
        "stealer": 3.0,
        "loader": 2.0,
    },
    "vulnerability": {
        "cve-": 4.0,
        "vulnerability": 3.0,
        "patch": 2.0,
        "advisory": 2.0,
        "security update": 2.0,
    },
}

# Vendor research sites (host + path prefix, without "www."). When a news article links to one of
# these, the cited report is fetched one hop for its indicator section.
DEFAULT_CITED_REPORT_SOURCES = [
    "blog.talosintelligence.com/",
    "unit42.paloaltonetworks.com/",
    "welivesecurity.com/en/",
    "thedfirreport.com/20",
    "microsoft.com/en-us/security/blog/20",
    "securelist.com/",
    "research.checkpoint.com/20",
    "sentinelone.com/labs/",
    "huntress.com/blog/",
    "elastic.co/security-labs/",
    "proofpoint.com/us/blog/threat-insight/",
    "sansec.io/research/",
    "cloud.google.com/blog/topics/threat-intelligence/",
    "trendmicro.com/en_us/research/",
    "news.sophos.com/en-us/",
    "crowdstrike.com/en-us/blog/",
    "zscaler.com/blogs/security-research/",
    "fortinet.com/blog/threat-research/",
    "recordedfuture.com/research/",
    "group-ib.com/blog/",
    "trellix.com/blogs/research/",
    "rapid7.com/blog/post/",
    "socket.dev/blog/",
    "aikido.dev/blog/",
    "wiz.io/blog/",
    "blog.sekoia.io/",
    "blackfog.com/",
    "morphisec.com/blog/",
    "netskope.com/blog/",
    "cyfirma.com/research/",
    "any.run/cybersecurity-blog/",
    "esentire.com/blog/",
    "akamai.com/blog/security-research/",
    "jfrog.com/blog/",
    "seqrite.com/blog/",
    "cyble.com/blog/",
    "bitdefender.com/en-us/blog/labs/",
    "cisa.gov/news-events/cybersecurity-advisories/",
]

DEFAULT_PRIORITY_THRESHOLDS = {"high": 8.0, "medium": 4.0}
DEFAULT_IOC_BOOSTS = {"hash": 0.8, "ip": 0.6, "url": 0.3, "domain": 0.2, "email": 0.2}


@dataclass(frozen=True)
class ArticlesConfig:
    """Typed settings for article collection and preprocessing."""

    lookback_hours: int
    allow_network: bool
    include_entries_without_date: bool
    rss_feeds: list[str]
    min_text_words: int
    classification_weights: dict[str, dict[str, float]]
    priority_thresholds: dict[str, float]
    ioc_boosts: dict[str, float]
    classification_min_score: float
    follow_cited_reports: bool = True
    cited_report_sources: tuple[str, ...] = tuple(DEFAULT_CITED_REPORT_SOURCES)
    max_cited_reports: int = 2
    catch_up_max_hours: int = 168
    ioc_expiry_days: int = 90
    ioc_hash_expiry_days: int = 365

    @classmethod
    def from_app_config(cls, app_config: dict[str, Any]) -> "ArticlesConfig":
        """Construct articles config from app-level settings."""
        block = app_config.get("articles", {})
        feeds = _parse_csv(block.get("rss_feeds_csv"), DEFAULT_ARTICLE_FEEDS)
        return cls(
            lookback_hours=int(block.get("lookback_hours", 24)),
            allow_network=bool(block.get("allow_network", True)),
            include_entries_without_date=bool(block.get("include_entries_without_date", True)),
            rss_feeds=feeds,
            min_text_words=int(block.get("min_text_words", 30)),
            classification_weights=_parse_nested_weights(
                block.get("classification_weights_csv"),
                DEFAULT_CLASSIFICATION_WEIGHTS,
            ),
            priority_thresholds=_parse_weights(block.get("priority_thresholds_csv"), DEFAULT_PRIORITY_THRESHOLDS),
            ioc_boosts=_parse_weights(block.get("ioc_boosts_csv"), DEFAULT_IOC_BOOSTS),
            classification_min_score=float(block.get("classification_min_score", 1.5)),
            follow_cited_reports=bool(block.get("follow_cited_reports", True)),
            cited_report_sources=tuple(
                source.lower().removeprefix("https://").removeprefix("http://").removeprefix("www.")
                for source in _parse_csv(block.get("cited_report_sources_csv"), DEFAULT_CITED_REPORT_SOURCES)
            ),
            max_cited_reports=max(0, int(block.get("max_cited_reports", 2))),
            catch_up_max_hours=int(block.get("catch_up_max_hours", 168)),
            ioc_expiry_days=int(block.get("ioc_expiry_days", 90)),
            ioc_hash_expiry_days=int(block.get("ioc_hash_expiry_days", 365)),
        )


def _parse_csv(value: Any, default: list[str]) -> list[str]:
    """Parse comma-separated list values used by lightweight YAML fallback."""
    if not value:
        return list(default)
    if isinstance(value, list):
        return [str(item).strip() for item in value if str(item).strip()]
    parsed = [part.strip() for part in str(value).split(",")]
    return [part for part in parsed if part]


def _parse_weights(value: Any, default: dict[str, float]) -> dict[str, float]:
    """Parse key:value comma-separated weights into float dictionary."""
    if not value:
        return dict(default)
    if isinstance(value, dict):
        out: dict[str, float] = {}
        for key, raw in value.items():
            try:
                out[str(key).strip()] = float(raw)
            except (TypeError, ValueError):
                continue
        return out or dict(default)

    out: dict[str, float] = {}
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
            out[key] = float(raw)
        except ValueError:
            continue
    return out or dict(default)


def _parse_nested_weights(value: Any, default: dict[str, dict[str, float]]) -> dict[str, dict[str, float]]:
    """Parse nested weights with format: label=term:weight|term:weight;label=..."""
    if not value:
        return {label: dict(weights) for label, weights in default.items()}
    if isinstance(value, dict):
        out: dict[str, dict[str, float]] = {}
        for label, raw_weights in value.items():
            if not isinstance(raw_weights, dict):
                continue
            parsed = _parse_weights(raw_weights, {})
            if parsed:
                out[str(label).strip()] = parsed
        return out or {label: dict(weights) for label, weights in default.items()}

    out: dict[str, dict[str, float]] = {}
    for section in str(value).split(";"):
        sec = section.strip()
        if not sec or "=" not in sec:
            continue
        label, raw_map = sec.split("=", 1)
        label = label.strip()
        if not label:
            continue
        label_weights: dict[str, float] = {}
        for pair in raw_map.split("|"):
            pair = pair.strip()
            if not pair or ":" not in pair:
                continue
            term, raw = pair.split(":", 1)
            term = term.strip()
            raw = raw.strip()
            if not term:
                continue
            try:
                label_weights[term] = float(raw)
            except ValueError:
                continue
        if label_weights:
            out[label] = label_weights
    return out or {label: dict(weights) for label, weights in default.items()}
