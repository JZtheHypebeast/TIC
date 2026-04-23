"""PDF export service.

This module generates a simple, dependency-free PDF that is readable by
standard PDF viewers. It is intentionally lightweight and text-first.
"""

from __future__ import annotations

from pathlib import Path

from app.storage.repository import Repository


def export_pdf_placeholder(repository: Repository, path: Path, title: str, source_markdown: str) -> Path:
    """Generate a simple text PDF from markdown content."""
    lines = _markdown_to_lines(title, source_markdown)
    pdf_bytes = _build_pdf(lines)
    return repository.write_bytes(path, pdf_bytes)


def _markdown_to_lines(title: str, markdown: str) -> list[str]:
    """Convert markdown into plain lines suitable for simple PDF rendering."""
    lines: list[str] = [title.strip() or "Executive Summary", ""]
    for raw in markdown.splitlines():
        line = raw.strip()
        if not line:
            lines.append("")
            continue
        if line.startswith("#"):
            normalized = line.lstrip("#").strip().upper()
            lines.append(normalized)
            continue
        if line.startswith("- "):
            lines.extend(_wrap_text(f"* {line[2:].strip()}"))
            continue
        lines.extend(_wrap_text(line))
    return lines


def _wrap_text(text: str, width: int = 95) -> list[str]:
    """Wrap text into fixed-width lines."""
    if len(text) <= width:
        return [text]
    words = text.split()
    if not words:
        return [text]
    out: list[str] = []
    current = words[0]
    for word in words[1:]:
        candidate = f"{current} {word}"
        if len(candidate) <= width:
            current = candidate
        else:
            out.append(current)
            current = word
    out.append(current)
    return out


def _build_pdf(lines: list[str]) -> bytes:
    """Build minimal PDF bytes with built-in Helvetica font."""
    lines_per_page = 46
    pages: list[list[str]] = []
    current: list[str] = []
    for line in lines:
        current.append(line)
        if len(current) >= lines_per_page:
            pages.append(current)
            current = []
    if current:
        pages.append(current)
    if not pages:
        pages = [["Executive Summary"]]

    objects: list[bytes] = []

    # 1: catalog
    objects.append(b"<< /Type /Catalog /Pages 2 0 R >>")

    # 2: pages root
    page_ids = [4 + (idx * 2) for idx in range(len(pages))]
    kids = " ".join(f"{obj_id} 0 R" for obj_id in page_ids)
    objects.append(f"<< /Type /Pages /Kids [{kids}] /Count {len(pages)} >>".encode("latin-1"))

    # 3: font
    objects.append(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>")

    for idx, page_lines in enumerate(pages):
        page_obj_id = 4 + (idx * 2)
        content_obj_id = page_obj_id + 1
        page_obj = (
            f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] "
            f"/Resources << /Font << /F1 3 0 R >> >> /Contents {content_obj_id} 0 R >>"
        )
        objects.append(page_obj.encode("latin-1"))

        stream = _page_stream(page_lines)
        content_obj = (
            f"<< /Length {len(stream)} >>\nstream\n".encode("latin-1")
            + stream
            + b"\nendstream"
        )
        objects.append(content_obj)

    return _assemble_pdf(objects)


def _page_stream(page_lines: list[str]) -> bytes:
    """Render one page content stream."""
    commands = ["BT", "/F1 11 Tf", "50 795 Td", "14 TL"]
    first = True
    for line in page_lines:
        safe = _escape_pdf_text(line)
        if first:
            commands.append(f"({safe}) Tj")
            first = False
        else:
            commands.append(f"T* ({safe}) Tj")
    commands.append("ET")
    return "\n".join(commands).encode("latin-1", errors="replace")


def _escape_pdf_text(text: str) -> str:
    """Escape PDF literal string control characters."""
    return (
        text.replace("\\", "\\\\")
        .replace("(", "\\(")
        .replace(")", "\\)")
    )


def _assemble_pdf(objects: list[bytes]) -> bytes:
    """Assemble PDF objects and cross-reference table."""
    out = bytearray()
    out.extend(b"%PDF-1.4\n")
    offsets = [0]

    for idx, obj in enumerate(objects, start=1):
        offsets.append(len(out))
        out.extend(f"{idx} 0 obj\n".encode("latin-1"))
        out.extend(obj)
        out.extend(b"\nendobj\n")

    xref_start = len(out)
    count = len(objects) + 1
    out.extend(f"xref\n0 {count}\n".encode("latin-1"))
    out.extend(b"0000000000 65535 f \n")
    for offset in offsets[1:]:
        out.extend(f"{offset:010d} 00000 n \n".encode("latin-1"))

    out.extend(
        (
            "trailer\n"
            f"<< /Size {count} /Root 1 0 R >>\n"
            f"startxref\n{xref_start}\n%%EOF\n"
        ).encode("latin-1")
    )
    return bytes(out)
