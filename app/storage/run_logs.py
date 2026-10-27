"""Errors recorded in per-run pipeline logs (<logs>/<YYYYMMDD>/<category>_<HHMMSS>.log)."""

from __future__ import annotations

import re
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any

_LOG_DAY = re.compile(r"\d{8}")
_LOG_NAME = re.compile(r"(?P<category>.+)_(?P<time>\d{6})\.log")
_LOG_ERROR = re.compile(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2} \| (?:ERROR|CRITICAL) \| ")


def logs_root_for(results_root: Path) -> Path:
    """Pipelines write their run logs beside the results folder; see app/pipelines/common.py."""
    return results_root.parent / "logs"


def run_log_errors(logs_root: Path, days: int = 60) -> list[dict[str, Any]]:
    """Count ERROR and CRITICAL entries per run log for the last `days` days, newest first.

    A run whose log has any such entry failed or partly failed; runs without errors are not listed.
    """
    errors: list[dict[str, Any]] = []
    if not logs_root.is_dir():
        return errors
    oldest = (datetime.now() - timedelta(days=days)).strftime("%Y%m%d")
    for day in logs_root.iterdir():
        if day.is_symlink() or not day.is_dir() or not _LOG_DAY.fullmatch(day.name) or day.name < oldest:
            continue
        for log in day.iterdir():
            match = _LOG_NAME.fullmatch(log.name)
            if not match or log.is_symlink() or not log.is_file():
                continue
            try:
                with log.open(encoding="utf-8", errors="replace") as handle:
                    count = sum(1 for line in handle if _LOG_ERROR.match(line))
            except OSError:
                continue
            if count:
                errors.append({"category": match["category"], "date": day.name, "time": match["time"], "errors": count})
    errors.sort(key=lambda item: (item["date"], item["time"], item["category"]), reverse=True)
    return errors
