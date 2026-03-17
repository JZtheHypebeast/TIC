"""Comparison helpers for geofeed entries."""

from __future__ import annotations

import hashlib
from typing import Any


def attach_comparison_flags(entries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Attach deterministic IDs and mark duplicates as unchanged."""
    seen: set[str] = set()
    output: list[dict[str, Any]] = []

    for item in entries:
        title = str(item.get("title", ""))
        url = str(item.get("url", ""))
        digest = hashlib.sha1(f"{title}|{url}".encode("utf-8", errors="ignore")).hexdigest()[:24]

        enriched = dict(item)
        enriched["entry_id"] = digest
        enriched["status"] = "unchanged" if digest in seen else "new"
        seen.add(digest)
        output.append(enriched)

    return output


def changed_count(entries: list[dict[str, Any]]) -> int:
    """Count entries marked as new/changed."""
    return sum(1 for item in entries if item.get("status") == "new")
