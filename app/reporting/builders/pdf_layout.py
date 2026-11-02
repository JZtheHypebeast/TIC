"""Page furniture, styling and building blocks shared by TIC's designed PDF reports."""

from __future__ import annotations

import re
from datetime import date, datetime
from pathlib import Path
from typing import Any

from app.services.export.pdf_canvas import PAGE_HEIGHT, PAGE_WIDTH, PdfCanvas, text_width, truncate, wrap

MARGIN = 40.0
WIDTH = PAGE_WIDTH - 2 * MARGIN
CONTENT_TOP = 62.0  # below the running header on continuation pages
BOTTOM = PAGE_HEIGHT - 46.0  # content stops above the footer

# Warm neutrals from the TIC interface; data marks use one accent that passes the dataviz palette
# checks on white (lightness band, chroma, 3:1 contrast). Severity uses the fixed status colors.
INK = "#1f1a17"
INK_2 = "#5b524b"
MUTED = "#8b8079"
HAIRLINE = "#e8e2db"
AXIS = "#cdc5bc"
TINT = "#f7f3ee"
ACCENT = "#d4711f"
BAND = "#2b2018"
BAND_INK = "#ffffff"
BAND_INK_2 = "#d8cdc3"
LOGO = "#f0912f"
GOOD = "#006300"
BAD = "#c42b2b"
SEVERITY_COLORS = {"Critical": "#d03b3b", "High": "#ec835a", "Medium": "#fab219", "Low": "#b9b1a9", "Unknown": "#e3ddd6"}
LOGO_PATH = Path(__file__).resolve().parents[2] / "web" / "assets" / "cba-mark.svg"
DEFAULT_ORGANIZATION = "Centrale Bank van Aruba"
_RIGHT_PAD = 14.0  # numeric columns end short of the next column so headings never touch
# Traffic Light Protocol labels: coloured text on black, as the standard prescribes.
TLP_COLORS = {"CLEAR": "#ffffff", "GREEN": "#33ff00", "AMBER": "#ffc000", "AMBER+STRICT": "#ffc000", "RED": "#ff2b2b"}
_UNKNOWN_MARKING_FALLBACK = "AMBER+STRICT"


def organization_name(config: dict[str, Any] | None) -> str:
    """The organisation on report covers and footers (reports.organization_name)."""
    reports = (config or {}).get("reports") if isinstance(config, dict) else None
    return str((reports or {}).get("organization_name") or DEFAULT_ORGANIZATION).strip()


def report_marking(config: dict[str, Any] | None, report: str) -> str:
    """The TLP level of a report (reports.tlp_<report>); "" when not set. A typing mistake must not make a report shareable."""
    reports = (config or {}).get("reports") if isinstance(config, dict) else None
    value = str((reports or {}).get(f"tlp_{report}") or "").strip().upper().removeprefix("TLP:")
    if not value:
        return ""
    return value if value in TLP_COLORS else _UNKNOWN_MARKING_FALLBACK


class ReportLayout:
    """A report under construction: `self.y` is the top of the next free space on the current page."""

    def __init__(self, *, title: str, period: str, organization: str, generated: datetime, footer_label: str, marking: str = "") -> None:
        self.title = title
        self.period = period
        self.organization = organization
        self.generated = generated
        self.footer_label = footer_label
        self.marking = marking
        self.c = PdfCanvas(title=f"{title} – {period}", author=organization)
        self.logo = logo_subpaths()
        self.y = 0.0

    # -- page furniture ----------------------------------------------------------------------

    def cover(self, subtitle: str, *, details: tuple[str, ...] = ()) -> None:
        """Dark title band on page 1; `details` are extra lines under the generated time, top right."""
        band = 128.0
        self.c.rect(0, 0, PAGE_WIDTH, band, BAND)
        self.c.rect(0, band, PAGE_WIDTH, 3, ACCENT)
        if self.logo:
            self.c.polygons(self.logo, LOGO, x=MARGIN, y=24, scale=0.36)
        self.c.text(MARGIN + (62 if self.logo else 0), 41, self.organization.upper(), size=7.5, bold=True, color=BAND_INK_2, spacing=1.1)
        self.c.text(MARGIN + WIDTH, 34, f"Generated {day_label(self.generated.date(), year=True)}, {self.generated:%H:%M}", size=7.5, color=BAND_INK_2, align="right")
        for index, line in enumerate(details, start=1):
            self.c.text(MARGIN + WIDTH, 34 + 11 * index, line, size=7.5, color=BAND_INK_2, align="right")
        self.c.text(MARGIN, 88, self.title, size=22, bold=True, color=BAND_INK)
        self.c.text(MARGIN, 108, subtitle, size=11, color=BAND_INK_2)
        self.y = band + 22

    def new_page(self) -> None:
        self.c.add_page()
        if self.logo:
            self.c.polygons(self.logo, LOGO, x=MARGIN, y=24, scale=0.17)
        self.c.text(MARGIN + (30 if self.logo else 0), 32, self.title, size=8, bold=True, color=INK)
        self.c.text(MARGIN + WIDTH, 32, self.period, size=8, color=MUTED, align="right")
        self.c.line(MARGIN, 42, MARGIN + WIDTH, 42, HAIRLINE)
        self.y = CONTENT_TOP

    def need(self, height: float) -> None:
        if self.y + height > BOTTOM:
            self.new_page()

    def footers(self) -> None:
        total = len(self.c.pages)
        for number in range(1, total + 1):
            self.c.select_page(number)
            self.c.line(MARGIN, PAGE_HEIGHT - 34, MARGIN + WIDTH, PAGE_HEIGHT - 34, HAIRLINE)
            self.c.text(MARGIN, PAGE_HEIGHT - 22, f"{self.organization} · {self.footer_label} · generated {day_label(self.generated.date(), year=True)}", size=7, color=MUTED)
            self.c.text(MARGIN + WIDTH, PAGE_HEIGHT - 22, f"Page {number} of {total}", size=7, color=MUTED, align="right")
            if self.marking:
                self._marking_label()

    def _marking_label(self) -> None:
        """The handling label, top right of every page."""
        label = f"TLP:{self.marking}"
        width = text_width(label, 7.5, True) + 12
        self.c.rect(MARGIN + WIDTH - width, 8, width, 13, "#000000", radius=2)
        self.c.text(MARGIN + WIDTH - 6, 17.5, label, size=7.5, bold=True, color=TLP_COLORS.get(self.marking, "#ffffff"), align="right")

    def section(self, title: str, note: str = "", *, keep: float = 70) -> None:
        """Section heading; `keep` is how much of the body must fit on the same page."""
        note_height = self.measure(note, WIDTH, size=8.5) if note else 0
        self.need(26 + note_height + keep)
        self.y += 10
        self.c.rect(MARGIN, self.y + 2, 3, 11, ACCENT)
        self.c.text(MARGIN + 9, self.y + 12, title, size=12.5, bold=True, color=INK)
        self.y += 20
        if note:
            self.y += self.paragraph(MARGIN, self.y, WIDTH, note, size=8.5, color=INK_2) + 2
        self.y += 6

    def eyebrow(self, x: float, baseline: float, text: str, color: str = MUTED, *, align: str = "left") -> None:
        self.c.text(x, baseline, text.upper(), size=7, bold=True, color=color, spacing=0.8, align=align)

    # -- text --------------------------------------------------------------------------------

    def paragraph(self, x: float, top: float, width: float, text: str, *, size: float = 9.5, color: str = INK, bold: bool = False, leading: float | None = None, max_lines: int | None = None, link: str = "") -> float:
        """Draw wrapped text with its first line's top at `top`; returns the height used."""
        lines = self.lines(text, width, size, bold, max_lines)
        leading = leading or size * 1.42
        for index, line in enumerate(lines):
            drawn = self.c.text(x, top + size * 0.8 + index * leading, line, size=size, bold=bold, color=color)
            if link:
                self.c.link(x, top + index * leading, drawn, leading, link)
        return block_height(len(lines), size, leading)

    def measure(self, text: str, width: float, *, size: float = 9.5, bold: bool = False, leading: float | None = None, max_lines: int | None = None) -> float:
        return block_height(len(self.lines(text, width, size, bold, max_lines)), size, leading or size * 1.42)

    @staticmethod
    def lines(text: str, width: float, size: float, bold: bool, max_lines: int | None) -> list[str]:
        lines = [line for line in wrap(text, width, size, bold)] or [""]
        if max_lines and len(lines) > max_lines:
            lines = lines[: max_lines - 1] + [truncate(" ".join(lines[max_lines - 1 :]) + " …", width, size, bold)]
        return lines

    # -- building blocks ---------------------------------------------------------------------

    def kpi_tiles(self, tiles: list[tuple[str, str, str, str]], *, height: float = 70) -> None:
        """A row of tinted tiles: (label, value, detail, detail color)."""
        gap = 10
        tile_width = (WIDTH - gap * (len(tiles) - 1)) / len(tiles)
        for index, (label, value, detail, detail_color) in enumerate(tiles):
            x = MARGIN + index * (tile_width + gap)
            value_size = 22.0
            while value_size > 12 and text_width(value, value_size, True) > tile_width - 24:  # words such as a trend shrink to fit
                value_size -= 1
            self.c.rect(x, self.y, tile_width, height, TINT, radius=6)
            self.c.text(x + 12, self.y + 18, truncate(label, tile_width - 24, 8), size=8, color=INK_2)
            self.c.text(x + 12, self.y + 45, truncate(value, tile_width - 24, value_size, True), size=value_size, bold=True, color=INK)
            self.c.text(x + 12, self.y + 60, truncate(detail, tile_width - 24, 7.5), size=7.5, color=detail_color)
        self.y += height + 8

    def callout(self, label: str, text: str) -> None:
        """Tinted box with an accent edge, for the one judgement a reader must not miss."""
        text_height = self.measure(text, WIDTH - 32, size=9.5)
        box = text_height + 30
        self.need(box + 6)
        self.y += 3
        self.c.rect(MARGIN, self.y, WIDTH, box, TINT, radius=5)
        self.c.rect(MARGIN, self.y, 3, box, ACCENT)
        self.eyebrow(MARGIN + 16, self.y + 15, label, INK_2)
        self.paragraph(MARGIN + 16, self.y + 21, WIDTH - 32, text, size=9.5)
        self.y += box + 4

    def numbered(self, items: list[str]) -> None:
        """Numbered list with accent number discs."""
        for number, item in enumerate(items, start=1):
            height = max(18.0, self.measure(item, WIDTH - 28, size=9.5))
            self.need(height + 8)
            self.c.rect(MARGIN, self.y - 1, 16, 16, ACCENT, radius=8)
            self.c.text(MARGIN + 8, self.y + 10.5, str(number), size=8, bold=True, color="#ffffff", align="center")
            self.paragraph(MARGIN + 28, self.y + 1, WIDTH - 28, item, size=9.5)
            self.y += height + 8

    def note(self, text: str) -> None:
        height = self.measure(text, WIDTH - 24, size=9) + 18
        self.need(height)
        self.c.rect(MARGIN, self.y, WIDTH, height, TINT, radius=5)
        self.paragraph(MARGIN + 12, self.y + 9, WIDTH - 24, text, size=9, color=INK_2)
        self.y += height + 6

    def bars(self, rows: list[tuple[str, int]], *, label_width: float, unit: str, width: float = WIDTH, x: float = MARGIN) -> float:
        """Horizontal bars from one baseline, value at each tip; returns the bottom y."""
        if not rows:
            return self.y
        row_height = 19.0
        self.need(row_height * len(rows) + 4)
        top = self.y
        plot_x = x + label_width
        top_value = max(value for _, value in rows) or 1
        value_room = max(text_width(f"{value:,}" + (f" {unit}s" if unit else ""), 8) for _, value in rows) + 8
        plot_width = width - label_width - value_room
        for index, (label, value) in enumerate(rows):
            middle = top + index * row_height + row_height / 2
            self.c.text(x, middle + 3, truncate(label, label_width - 10, 8.5), size=8.5, color=INK)
            length = max(2.0, plot_width * value / top_value)
            self.c.rect(plot_x, middle - 4, length, 8, ACCENT, radius=3, corners="right")
            suffix = f" {unit}{'' if value == 1 else 's'}" if unit else ""
            self.c.text(plot_x + length + 5, middle + 3, f"{value:,}{suffix}", size=8, color=INK_2)
        self.c.line(plot_x, top + 2, plot_x, top + row_height * len(rows) - 2, AXIS, 0.75)
        self.y = top + row_height * len(rows) + 6
        return self.y

    def columns(self, series: list[tuple[date, int]], *, height: float) -> None:
        """Columns per day from one baseline, with hairline gridlines and selective value labels."""
        self.need(height + 26)
        axis_width = 24.0
        plot_left, plot_right = MARGIN + axis_width, MARGIN + WIDTH
        baseline = self.y + 6 + height
        peak = max(value for _, value in series)
        scale = nice_max(peak)
        for fraction in (0.5, 1.0):
            y = baseline - height * fraction
            self.c.line(plot_left, y, plot_right, y, HAIRLINE)
            self.c.text(plot_left - 6, y + 2.5, f"{round(scale * fraction):,}", size=7, color=MUTED, align="right")
        self.c.text(plot_left - 6, baseline + 2.5, "0", size=7, color=MUTED, align="right")
        slot = (plot_right - plot_left) / len(series)
        column = min(18.0, slot * 0.62)
        label_every = max(1, round(len(series) / 10))
        for index, (day, value) in enumerate(series):
            x = plot_left + index * slot + (slot - column) / 2
            if value:
                column_height = max(2.0, height * value / scale)
                self.c.rect(x, baseline - column_height, column, column_height, ACCENT, radius=3, corners="top")
                if value == peak or index == len(series) - 1:
                    self.c.text(x + column / 2, baseline - column_height - 4, f"{value:,}", size=7.5, color=INK_2, align="center")
            if (len(series) - 1 - index) % label_every == 0:  # counted back from the latest day, which is always labelled
                label, center = day_label(day), x + column / 2
                if center + text_width(label, 7) / 2 > plot_right:  # keep the last date inside the margin
                    self.c.text(plot_right, baseline + 12, label, size=7, color=MUTED, align="right")
                else:
                    self.c.text(center, baseline + 12, label, size=7, color=MUTED, align="center")
        self.c.line(plot_left, baseline, plot_right, baseline, AXIS, 0.75)
        self.y = baseline + 22

    def table(self, columns: list[tuple[str, float, str]], rows: list[list[Any]]) -> None:
        """Rows separated by hairlines; the header repeats when a row moves to a new page.

        A cell is a string or a dict with text and optional bold, color, link, dot (a status color
        drawn before the text) and max_lines (default 2).
        """
        size, leading, pad = 8.0, 11.0, 6.0

        def header() -> None:
            x = MARGIN
            for title, width, align in columns:
                self.eyebrow(x + width - _RIGHT_PAD if align == "right" else x, self.y + 8, title, align=align)
                x += width
            self.y += 13
            self.c.line(MARGIN, self.y, MARGIN + WIDTH, self.y, AXIS, 0.75)

        self.need(13 + 2 * pad + leading)
        header()
        for row in rows:
            cells = [cell if isinstance(cell, dict) else {"text": str(cell)} for cell in row]
            line_counts = []
            for cell, (_title, width, align) in zip(cells, columns):
                inner = width - (_RIGHT_PAD if align == "right" else 8) - (9 if cell.get("dot") else 0)
                line_counts.append(len(self.lines(cell["text"], inner, size, bool(cell.get("bold")), cell.get("max_lines", 2))))
            height = max(line_counts) * leading + 2 * pad - 2
            if self.y + height > BOTTOM:
                self.new_page()
                header()
            x = MARGIN
            for cell, (_title, width, align) in zip(cells, columns):
                inner = width - (_RIGHT_PAD if align == "right" else 8)
                text_x = x
                if cell.get("dot"):
                    self.c.rect(x, self.y + pad + 2, 6, 6, cell["dot"], radius=3)
                    text_x, inner = x + 9, inner - 9
                lines = self.lines(cell["text"], inner, size, bool(cell.get("bold")), cell.get("max_lines", 2))
                for index, line in enumerate(lines):
                    baseline = self.y + pad + size * 0.8 + index * leading
                    if align == "right":
                        drawn = self.c.text(x + width - _RIGHT_PAD, baseline, line, size=size, bold=bool(cell.get("bold")), color=cell.get("color", INK), align="right")
                    else:
                        drawn = self.c.text(text_x, baseline, line, size=size, bold=bool(cell.get("bold")), color=cell.get("color", INK))
                    if cell.get("link") and align != "right":
                        self.c.link(text_x, baseline - size, drawn, size + 3, cell["link"])
                x += width
            self.y += height
            self.c.line(MARGIN, self.y, MARGIN + WIDTH, self.y, HAIRLINE)
        self.y += 6

    def chips(self, x: float, top: float, labels: list[tuple[str, str]], *, max_width: float) -> float:
        """Small rounded labels in a row, wrapping inside max_width: (text, fill). Returns the height used."""
        size, pad_x, height, gap = 7.5, 6.0, 13.0, 5.0
        cursor, row = x, 0
        for label, fill in labels:
            width = text_width(label, size, True) + 2 * pad_x
            if cursor > x and cursor + width > x + max_width:
                cursor, row = x, row + 1
            y = top + row * (height + 4)
            self.c.rect(cursor, y, width, height, fill, radius=6.5)
            self.c.text(cursor + pad_x, y + 9.2, label, size=size, bold=True, color=chip_ink(fill))
            cursor += width + gap
        return (row + 1) * height + row * 4 if labels else 0.0


def chip_ink(fill: str) -> str:
    """Dark or white text, whichever reads better on the fill."""
    red, green, blue = (int(fill[index : index + 2], 16) / 255 for index in (1, 3, 5))
    luminance = 0.2126 * red + 0.7152 * green + 0.0722 * blue
    return INK if luminance > 0.45 else "#ffffff"


def block_height(lines: int, size: float, leading: float) -> float:
    return size * 1.1 + (lines - 1) * leading


def paragraphs(text: Any) -> list[str]:
    return [" ".join(part.split()) for part in re.split(r"\n\s*\n", str(text or "")) if part.strip()]


def day_label(value: date, *, year: bool = False) -> str:
    return f"{value.day} {value:%b}" + (f" {value.year}" if year else "")


def when_label(iso: str) -> str:
    moment = datetime.fromisoformat(iso)
    return f"{day_label(moment.date())}, {moment:%H:%M}"


def is_iso(value: str) -> bool:
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


def percent(part: int, whole: int) -> str:
    return f"{round(part / whole * 100)}%" if whole else "0%"


def nice_max(value: int) -> int:
    for step in (1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000, 2000, 5000):
        if step * 4 >= value:
            return max(step * 4, 4)
    return -(-value // 4) * 4


def logo_subpaths() -> list[list[tuple[float, float]]]:
    """The CBA mark's outline from the web asset (M/L/Z path commands only), in its own unit space."""
    try:
        svg = LOGO_PATH.read_text(encoding="utf-8")
    except OSError:
        return []
    match = re.search(r'\sd="([^"]+)"', svg)
    if not match:
        return []
    subpaths: list[list[tuple[float, float]]] = []
    current: list[tuple[float, float]] = []
    numbers: list[float] = []
    for token in re.findall(r"[MLZ]|-?\d*\.?\d+", match.group(1)):
        if token in "MLZ":
            if token in "MZ" and current:
                subpaths.append(current)
                current = []
            continue
        numbers.append(float(token))
        if len(numbers) == 2:
            current.append((numbers[0] + 2, numbers[1] + 2))  # the viewBox starts at -2, -2
            numbers = []
    if current:
        subpaths.append(current)
    return subpaths
