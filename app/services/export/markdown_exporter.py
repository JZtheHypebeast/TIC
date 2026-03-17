"""Markdown export service."""

from __future__ import annotations

from pathlib import Path

from app.storage.repository import Repository


def export_markdown(repository: Repository, path: Path, content: str) -> Path:
    """Export markdown content to disk."""
    return repository.write_markdown(path, content)
