"""Shared helper utilities for markdown report builders."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any
from urllib.parse import urlparse


def link_label(label: str, url: str | None) -> str:
    """Render markdown hyperlink when URL is available."""
    if url and str(url).startswith(("http://", "https://")):
        return f"[{label}]({url})"
    return label


def unavailable_sources_line(data: dict[str, Any]) -> str | None:
    """Header line naming feeds that could not be read this run, or None when all were fine."""
    health = (data.get("sources") or {}).get("feed_health")
    if not isinstance(health, list):
        return None
    failed = [item for item in health if isinstance(item, dict) and not item.get("ok")]
    if not failed:
        return None
    labels = [f"{urlparse(str(item.get('url') or '')).hostname or item.get('url')} ({item.get('error') or 'unavailable'})" for item in failed]
    return f"**Sources unavailable:** {'; '.join(labels)}"


def format_generated_utc(value: Any) -> str:
    """Format generated timestamp for report headers."""
    if not isinstance(value, str) or not value:
        return "unknown"
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(timezone.utc)
    except ValueError:
        return value
    return dt.strftime("%Y-%m-%d %H:%M UTC")

