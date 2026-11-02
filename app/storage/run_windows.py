"""How far back a collection run should look.

Runs do not happen every day, but the window used to be a fixed 24 hours, so whatever was published
between runs was never collected (in the week of 26 October 2026 about 40% of the time). A standard
24-hour run now reaches back to the last finished run. A window the user picks themselves is respected.
"""

from __future__ import annotations

import json
from datetime import datetime, timezone
from math import ceil

from app.storage.repository import Repository

STANDARD_LOOKBACK_HOURS = 24
DEFAULT_MAX_CATCH_UP_HOURS = 168


def last_finished_run(repository: Repository | None, category: str) -> datetime | None:
    """When the newest finished run of a category was generated; a run in progress has no final JSON yet."""
    if repository is None:
        return None
    for run_dir in sorted(repository.list_run_dirs(category), reverse=True):
        path = run_dir / f"{category}.json"
        if not path.exists():
            continue
        try:
            generated = json.loads(path.read_text(encoding="utf-8")).get("generated_at")
            moment = datetime.fromisoformat(str(generated))
        except (OSError, ValueError):
            continue
        return moment if moment.tzinfo else moment.replace(tzinfo=timezone.utc)
    return None


def collection_window_hours(repository: Repository | None, category: str, requested_hours: int, now: datetime, *, max_hours: int = DEFAULT_MAX_CATCH_UP_HOURS) -> int:
    """The hours to look back: at least the request, and for a standard run, back to the last finished run."""
    if requested_hours != STANDARD_LOOKBACK_HOURS or max_hours <= 0:
        return requested_hours
    previous = last_finished_run(repository, category)
    if previous is None:
        return requested_hours
    since_last_run = ceil((now - previous).total_seconds() / 3600)
    return max(requested_hours, min(since_last_run, max_hours))
