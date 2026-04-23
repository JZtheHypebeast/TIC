"""Persistence helpers for result and report artifacts."""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Any

from app.models.results import RunInfo


class Repository:
    """Handles filesystem-based persistence for pipeline outputs."""

    def __init__(self, results_root: Path) -> None:
        self.results_root = results_root

    def create_run_dir(self, category: str) -> RunInfo:
        """Create a timestamped run directory for a category."""
        now = datetime.now()
        date_key = now.strftime("%Y%m%d")
        time_key = now.strftime("%H%M%S")

        run_dir = self.results_root / category / date_key / time_key
        run_dir.mkdir(parents=True, exist_ok=True)

        return RunInfo(category=category, run_dir=run_dir, date_key=date_key, time_key=time_key)

    def write_json(self, path: Path, payload: dict[str, Any]) -> Path:
        """Write JSON data to disk."""
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")
        return path

    def write_markdown(self, path: Path, content: str) -> Path:
        """Write Markdown content to disk."""
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return path

    def write_text(self, path: Path, content: str) -> Path:
        """Write plain text content to disk."""
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return path

    def write_bytes(self, path: Path, content: bytes) -> Path:
        """Write binary content to disk."""
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
        return path

    def read_json(self, path: Path) -> dict[str, Any]:
        """Read a JSON file from disk."""
        return json.loads(path.read_text(encoding="utf-8"))

    def latest_run_dir(self, category: str) -> Path | None:
        """Return the newest run directory for a category if present."""
        run_dirs = self.list_run_dirs(category)
        if not run_dirs:
            return None

        return sorted(run_dirs)[-1]

    def list_run_dirs(self, category: str) -> list[Path]:
        """Return all run directories for a category."""
        category_dir = self.results_root / category
        if not category_dir.exists():
            return []

        return [
            path
            for date_dir in category_dir.iterdir()
            if date_dir.is_dir()
            for path in date_dir.iterdir()
            if path.is_dir()
        ]
