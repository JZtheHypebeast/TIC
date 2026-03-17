"""Validation helpers for LLM outputs."""

from __future__ import annotations

from typing import Any


def ensure_object(value: Any) -> dict[str, Any] | None:
    """Return value as dict when valid object, otherwise None."""
    return value if isinstance(value, dict) else None


def ensure_string(value: Any) -> str | None:
    """Return stripped non-empty string, otherwise None."""
    if not isinstance(value, str):
        return None
    text = value.strip()
    return text or None
