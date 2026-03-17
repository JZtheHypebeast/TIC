"""Deduplication helpers for article entries."""

from __future__ import annotations

import hashlib


def dedupe_records(records: list[dict]) -> list[dict]:
    """Deduplicate records by canonical URL and title hash."""
    seen: set[str] = set()
    deduped: list[dict] = []

    for record in records:
        title = str(record.get("title", "")).strip().lower()
        url = str(record.get("url", "")).strip().lower()
        key = url or title
        if not key:
            continue

        digest = hashlib.sha1(key.encode("utf-8", errors="ignore")).hexdigest()
        if digest in seen:
            continue
        seen.add(digest)
        deduped.append(record)

    return deduped
