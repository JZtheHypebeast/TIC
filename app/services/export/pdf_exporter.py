"""PDF export stub service.

This intentionally writes a placeholder marker while keeping a stable interface.
"""

from __future__ import annotations

from pathlib import Path

from app.storage.repository import Repository


def export_pdf_placeholder(repository: Repository, path: Path, title: str, source_markdown: str) -> Path:
    """Write a placeholder PDF marker file for future real PDF generation."""
    placeholder = (
        "%PDF-PLACEHOLDER\n"
        f"Title: {title}\n"
        "Status: PDF generation is stubbed in this starter scaffold.\n"
        f"Source markdown size: {len(source_markdown)} chars\n"
    )
    return repository.write_text(path, placeholder)
