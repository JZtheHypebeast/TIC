"""Small dependency-free PDF canvas for designed reports.

Draws text in the PDF standard fonts Helvetica and Helvetica-Bold (WinAnsi encoding, so no font
files are embedded), filled shapes with optional rounded corners, hairlines, filled paths and link
areas. Coordinates are in points from the top-left corner of an A4 page; text positions are
baselines. Text is measured with the fonts' real character widths, so wrapping is exact.
"""

from __future__ import annotations

import unicodedata
import zlib
from dataclasses import dataclass, field
from datetime import datetime, timezone

PAGE_WIDTH = 595.28
PAGE_HEIGHT = 841.89
_KAPPA = 0.5523  # control-point distance for a quarter circle drawn as one Bezier curve

# Advance widths (1/1000 em) for WinAnsi codes 32-255, from Adobe's Helvetica AFM files.
_HELVETICA = (
    278, 278, 355, 556, 556, 889, 667, 191, 333, 333, 389, 584, 278, 333, 278, 278,
    556, 556, 556, 556, 556, 556, 556, 556, 556, 556, 278, 278, 584, 584, 584, 556,
    1015, 667, 667, 722, 722, 667, 611, 778, 722, 278, 500, 667, 556, 833, 722, 778,
    667, 778, 722, 667, 611, 722, 667, 944, 667, 667, 611, 278, 278, 278, 469, 556,
    333, 556, 556, 500, 556, 556, 278, 556, 556, 222, 222, 500, 222, 833, 556, 556,
    556, 556, 333, 500, 278, 556, 500, 722, 500, 500, 500, 334, 260, 334, 584, 0,
    556, 0, 222, 556, 333, 1000, 556, 556, 333, 1000, 667, 333, 1000, 0, 611, 0,
    0, 222, 222, 333, 333, 350, 556, 1000, 333, 1000, 500, 333, 944, 0, 500, 500,
    278, 333, 556, 556, 556, 556, 260, 556, 333, 737, 370, 556, 584, 333, 737, 333,
    400, 584, 333, 333, 333, 556, 537, 278, 333, 333, 365, 556, 834, 834, 834, 611,
    667, 667, 667, 667, 667, 667, 1000, 722, 667, 667, 667, 667, 278, 278, 278, 278,
    722, 722, 778, 778, 778, 778, 778, 584, 778, 722, 722, 722, 722, 667, 667, 611,
    556, 556, 556, 556, 556, 556, 889, 500, 556, 556, 556, 556, 278, 278, 278, 278,
    556, 556, 556, 556, 556, 556, 556, 584, 611, 556, 556, 556, 556, 500, 556, 500,
)
_HELVETICA_BOLD = (
    278, 333, 474, 556, 556, 889, 722, 238, 333, 333, 389, 584, 278, 333, 278, 278,
    556, 556, 556, 556, 556, 556, 556, 556, 556, 556, 333, 333, 584, 584, 584, 611,
    975, 722, 722, 722, 722, 667, 611, 778, 722, 278, 556, 722, 611, 833, 722, 778,
    667, 778, 722, 667, 611, 722, 667, 944, 667, 667, 611, 333, 278, 333, 584, 556,
    333, 556, 611, 556, 611, 556, 333, 611, 611, 278, 278, 556, 278, 889, 611, 611,
    611, 611, 389, 556, 333, 611, 556, 778, 556, 556, 500, 389, 280, 389, 584, 0,
    556, 0, 278, 556, 500, 1000, 556, 556, 333, 1000, 667, 333, 1000, 0, 611, 0,
    0, 278, 278, 500, 500, 350, 556, 1000, 333, 1000, 556, 333, 944, 0, 500, 556,
    278, 333, 556, 556, 556, 556, 280, 556, 333, 737, 370, 556, 584, 333, 737, 333,
    400, 584, 333, 333, 333, 611, 556, 278, 333, 333, 365, 556, 834, 834, 834, 611,
    722, 722, 722, 722, 722, 722, 1000, 722, 667, 667, 667, 667, 278, 278, 278, 278,
    722, 722, 778, 778, 778, 778, 778, 584, 778, 722, 722, 722, 722, 667, 667, 611,
    556, 556, 556, 556, 556, 556, 889, 556, 556, 556, 556, 556, 278, 278, 278, 278,
    611, 611, 611, 611, 611, 611, 611, 584, 611, 611, 611, 611, 611, 556, 611, 556,
)


@dataclass
class _Page:
    ops: list[str] = field(default_factory=list)
    links: list[tuple[float, float, float, float, str]] = field(default_factory=list)


class PdfCanvas:
    """A multi-page drawing surface that serializes to PDF bytes."""

    def __init__(self, *, title: str = "", author: str = "") -> None:
        self.title = title
        self.author = author
        self.pages: list[_Page] = []
        self._current = -1

    @property
    def page_number(self) -> int:
        """1-based number of the page being drawn on."""
        return self._current + 1

    def add_page(self) -> None:
        self.pages.append(_Page())
        self._current = len(self.pages) - 1

    def select_page(self, number: int) -> None:
        """Draw on an earlier page (1-based), e.g. to add 'page X of Y' footers at the end."""
        self._current = number - 1

    # -- drawing -----------------------------------------------------------------------------

    def rect(self, x: float, y: float, width: float, height: float, fill: str, *, radius: float = 0.0, corners: str = "all") -> None:
        """Filled rectangle; `corners` picks which corners are rounded: all, right, top or none."""
        if width <= 0 or height <= 0:
            return
        r = max(0.0, min(radius, width / 2, height / 2))
        tl, tr, br, bl = {
            "all": (r, r, r, r),
            "right": (0, r, r, 0),
            "top": (r, r, 0, 0),
        }.get(corners, (0, 0, 0, 0))
        left, right = x, x + width
        top, bottom = PAGE_HEIGHT - y, PAGE_HEIGHT - y - height
        k = _KAPPA
        path = [
            f"{_n(left + bl)} {_n(bottom)} m",
            f"{_n(right - br)} {_n(bottom)} l",
        ]
        if br:
            path.append(f"{_n(right - br + br * k)} {_n(bottom)} {_n(right)} {_n(bottom + br - br * k)} {_n(right)} {_n(bottom + br)} c")
        path.append(f"{_n(right)} {_n(top - tr)} l")
        if tr:
            path.append(f"{_n(right)} {_n(top - tr + tr * k)} {_n(right - tr + tr * k)} {_n(top)} {_n(right - tr)} {_n(top)} c")
        path.append(f"{_n(left + tl)} {_n(top)} l")
        if tl:
            path.append(f"{_n(left + tl - tl * k)} {_n(top)} {_n(left)} {_n(top - tl + tl * k)} {_n(left)} {_n(top - tl)} c")
        path.append(f"{_n(left)} {_n(bottom + bl)} l")
        if bl:
            path.append(f"{_n(left)} {_n(bottom + bl - bl * k)} {_n(left + bl - bl * k)} {_n(bottom)} {_n(left + bl)} {_n(bottom)} c")
        self._ops.append(f"{_rgb(fill)} rg " + " ".join(path) + " h f")

    def line(self, x1: float, y1: float, x2: float, y2: float, color: str, width: float = 0.5) -> None:
        self._ops.append(f"{_rgb(color)} RG {_n(width)} w {_n(x1)} {_n(PAGE_HEIGHT - y1)} m {_n(x2)} {_n(PAGE_HEIGHT - y2)} l S")

    def polygons(self, subpaths: list[list[tuple[float, float]]], fill: str, *, x: float, y: float, scale: float) -> None:
        """Fill closed polygons (even-odd), given in a top-down unit space placed at (x, y) and scaled."""
        parts: list[str] = []
        for points in subpaths:
            if len(points) < 3:
                continue
            (px, py), rest = points[0], points[1:]
            parts.append(f"{_n(x + px * scale)} {_n(PAGE_HEIGHT - (y + py * scale))} m")
            parts.extend(f"{_n(x + qx * scale)} {_n(PAGE_HEIGHT - (y + qy * scale))} l" for qx, qy in rest)
            parts.append("h")
        if parts:
            self._ops.append(f"{_rgb(fill)} rg " + " ".join(parts) + " f*")

    def text(self, x: float, y: float, text: str, *, size: float = 10, bold: bool = False, color: str = "#000000", align: str = "left", spacing: float = 0.0) -> float:
        """Draw one line of text at baseline y; returns its width. `spacing` adds points between characters."""
        encoded = _encode(text)
        width = _measure(encoded, size, bold) + spacing * max(len(encoded) - 1, 0)
        if align == "right":
            x -= width
        elif align == "center":
            x -= width / 2
        # Character spacing is text state that outlives BT/ET, so every run sets it, including back to 0.
        self._ops.append(
            f"BT /{'F2' if bold else 'F1'} {_n(size)} Tf {_n(spacing)} Tc {_rgb(color)} rg "
            f"{_n(x)} {_n(PAGE_HEIGHT - y)} Td ({_escape(encoded)}) Tj ET"
        )
        return width

    def link(self, x: float, y: float, width: float, height: float, url: str) -> None:
        """Make a rectangle (top-left x, y) open url when clicked."""
        if url.startswith(("http://", "https://")):
            self.pages[self._current].links.append((x, PAGE_HEIGHT - y - height, x + width, PAGE_HEIGHT - y, url))

    @property
    def _ops(self) -> list[str]:
        return self.pages[self._current].ops

    # -- serialization -----------------------------------------------------------------------

    def to_bytes(self) -> bytes:
        pages = self.pages or [_Page()]
        objects: list[bytes] = [
            b"<< /Type /Catalog /Pages 2 0 R >>",
            b"",  # pages root, filled once page ids are known
            b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>",
            b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>",
            _info_dict(self.title, self.author),
        ]
        page_ids: list[int] = []
        for page in pages:
            stream = zlib.compress("\n".join(page.ops).encode("latin-1"))
            objects.append(b"<< /Length %d /Filter /FlateDecode >>\nstream\n" % len(stream) + stream + b"\nendstream")
            content_id = len(objects)
            annot_ids = []
            for left, bottom, right, top, url in page.links:
                objects.append(
                    f"<< /Type /Annot /Subtype /Link /Rect [{_n(left)} {_n(bottom)} {_n(right)} {_n(top)}] /Border [0 0 0] "
                    f"/A << /S /URI /URI ({_escape(url.encode('latin-1', 'replace'))}) >> >>".encode("latin-1")
                )
                annot_ids.append(len(objects))
            annots = f" /Annots [{' '.join(f'{i} 0 R' for i in annot_ids)}]" if annot_ids else ""
            objects.append(
                (
                    f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {_n(PAGE_WIDTH)} {_n(PAGE_HEIGHT)}] "
                    f"/Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> /Contents {content_id} 0 R{annots} >>"
                ).encode("latin-1")
            )
            page_ids.append(len(objects))
        objects[1] = f"<< /Type /Pages /Kids [{' '.join(f'{i} 0 R' for i in page_ids)}] /Count {len(page_ids)} >>".encode("latin-1")

        out = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
        offsets = []
        for number, body in enumerate(objects, start=1):
            offsets.append(len(out))
            out += b"%d 0 obj\n" % number + body + b"\nendobj\n"
        xref = len(out)
        out += b"xref\n0 %d\n0000000000 65535 f \n" % (len(objects) + 1)
        out += b"".join(b"%010d 00000 n \n" % offset for offset in offsets)
        out += b"trailer\n<< /Size %d /Root 1 0 R /Info 5 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (len(objects) + 1, xref)
        return bytes(out)


def text_width(text: str, size: float, bold: bool = False) -> float:
    """Rendered width of text in points."""
    return _measure(_encode(text), size, bold)


def wrap(text: str, width: float, size: float, bold: bool = False) -> list[str]:
    """Split text into lines no wider than width (a single over-long word is cut to fit)."""
    lines: list[str] = []
    for paragraph in str(text or "").split("\n"):
        current = ""
        for word in paragraph.split():
            candidate = f"{current} {word}" if current else word
            if text_width(candidate, size, bold) <= width:
                current = candidate
                continue
            if current:
                lines.append(current)
            current = word
            while text_width(current, size, bold) > width and len(current) > 1:
                cut = len(current)
                while cut > 1 and text_width(current[:cut], size, bold) > width:
                    cut -= 1
                lines.append(current[:cut])
                current = current[cut:]
        lines.append(current)
    return lines


def truncate(text: str, width: float, size: float, bold: bool = False) -> str:
    """Shorten text with an ellipsis so it fits width."""
    text = " ".join(str(text or "").split())
    if text_width(text, size, bold) <= width:
        return text
    while text and text_width(text + "…", size, bold) > width:
        text = text[:-1]
    return text.rstrip() + "…"


def _encode(text: str) -> bytes:
    """WinAnsi bytes for text; characters outside it fall back to their unaccented form, else '?'."""
    out = bytearray()
    for char in str(text or ""):
        if char in "\t\n\r":
            out += b" "
            continue
        if unicodedata.category(char).startswith("C"):
            continue
        try:
            out += char.encode("cp1252")
        except UnicodeEncodeError:
            base = unicodedata.normalize("NFKD", _LOOKALIKES.get(char, char)).encode("cp1252", "ignore")
            out += base or b"?"
    return bytes(out)


# Letters and symbols with no WinAnsi code and no decomposition to one (Turkish ı, Polish ł, arrows).
_LOOKALIKES = {"ı": "i", "İ": "I", "ł": "l", "Ł": "L", "đ": "d", "Đ": "D", "ħ": "h", "→": "›", "←": "‹", "−": "-", "≈": "~", "≤": "<=", "≥": ">="}


def _measure(encoded: bytes, size: float, bold: bool) -> float:
    widths = _HELVETICA_BOLD if bold else _HELVETICA
    return sum(widths[byte - 32] for byte in encoded if byte >= 32) * size / 1000


def _escape(encoded: bytes) -> str:
    return encoded.replace(b"\\", b"\\\\").replace(b"(", b"\\(").replace(b")", b"\\)").decode("latin-1")


def _rgb(color: str) -> str:
    value = color.lstrip("#")
    return " ".join(_n(int(value[i : i + 2], 16) / 255) for i in (0, 2, 4))


def _n(value: float) -> str:
    """Compact PDF number."""
    text = f"{value:.2f}".rstrip("0").rstrip(".")
    return "0" if text in {"", "-0"} else text


def _info_dict(title: str, author: str) -> bytes:
    created = datetime.now(timezone.utc).strftime("D:%Y%m%d%H%M%SZ")
    return (
        f"<< /Title {_pdf_text(title)} /Author {_pdf_text(author)} /Producer (TIC) /CreationDate ({created}) >>"
    ).encode("latin-1")


def _pdf_text(value: str) -> str:
    """A PDF text string that keeps any Unicode (UTF-16BE with byte order mark)."""
    return "<FEFF" + str(value or "").encode("utf-16-be").hex().upper() + ">"
