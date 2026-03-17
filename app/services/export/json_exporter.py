"""JSON export service."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from app.storage.repository import Repository


def export_json(repository: Repository, path: Path, payload: dict[str, Any]) -> Path:
    """Export payload to a JSON file."""
    return repository.write_json(path, payload)
