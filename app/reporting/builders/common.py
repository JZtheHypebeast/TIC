"""Shared helper utilities for markdown report builders."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any


def link_label(label: str, url: str | None) -> str:
    """Render markdown hyperlink when URL is available."""
    if url and str(url).startswith(("http://", "https://")):
        return f"[{label}]({url})"
    return label


def format_generated_utc(value: Any) -> str:
    """Format generated timestamp for report headers."""
    if not isinstance(value, str) or not value:
        return "unknown"
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(timezone.utc)
    except ValueError:
        return value
    return dt.strftime("%Y-%m-%d %H:%M UTC")

