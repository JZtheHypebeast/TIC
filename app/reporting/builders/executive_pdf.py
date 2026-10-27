"""Executive threat intelligence report rendered as a designed PDF from executive_stats output."""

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
TITLE = "Threat Intelligence Executive Report"
_RIGHT_PAD = 14.0  # numeric columns end short of the next column so headings never touch


def build_pdf(stats: dict[str, Any], brief: dict[str, Any], *, organization: str, generated: datetime | None = None) -> bytes:
    """Render the report; `brief` holds executive_summary, risk_posture and recommended_actions."""
    return _Report(stats, brief, organization, generated or datetime.now()).build()


def period_label(stats: dict[str, Any]) -> str:
    """'21–27 Oct 2026', '28 Sep – 27 Oct 2026' or '27 Oct 2026'."""
    start, end = date.fromisoformat(stats["window"]["start"]), date.fromisoformat(stats["window"]["end"])
    if start == end:
        return _day(end, year=True)
    if (start.year, start.month) == (end.year, end.month):
        return f"{start.day}–{_day(end, year=True)}"
    return f"{_day(start, year=start.year != end.year)} – {_day(end, year=True)}"


class _Report:
    def __init__(self, stats: dict[str, Any], brief: dict[str, Any], organization: str, generated: datetime) -> None:
        self.stats = stats
        self.brief = brief
        self.organization = organization
        self.generated = generated
        self.period = period_label(stats)
        self.days = int(stats["window"]["days"])
        self.c = PdfCanvas(title=f"{TITLE} – {self.period}", author=organization)
        self.logo = _logo_subpaths()
        self.y = 0.0

    def build(self) -> bytes:
        self.c.add_page()
        self.cover()
        self.at_a_glance()
        self.summary()
        self.findings()
        self.actions()
        if self.c.page_number == 1:  # the brief fits one page; details start on the next
            self.new_page()
        self.attack_types()
        self.threat_actors()
        self.techniques()
        self.volume()
        self.notable_reports()
        self.vulnerabilities()
        self.priority_cves()
        self.geopolitical()
        self.indicators()
        self.coverage()
        self.footers()
        return self.c.to_bytes()

    # -- page furniture ----------------------------------------------------------------------

    def new_page(self) -> None:
        self.c.add_page()
        if self.logo:
            self.c.polygons(self.logo, LOGO, x=MARGIN, y=24, scale=0.17)
        self.c.text(MARGIN + (30 if self.logo else 0), 32, TITLE, size=8, bold=True, color=INK)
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
            self.c.text(MARGIN, PAGE_HEIGHT - 22, f"{self.organization} · TIC executive report · generated {_day(self.generated.date(), year=True)}", size=7, color=MUTED)
            self.c.text(MARGIN + WIDTH, PAGE_HEIGHT - 22, f"Page {number} of {total}", size=7, color=MUTED, align="right")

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
        return _block_height(len(lines), size, leading)

    def measure(self, text: str, width: float, *, size: float = 9.5, bold: bool = False, leading: float | None = None, max_lines: int | None = None) -> float:
        return _block_height(len(self.lines(text, width, size, bold, max_lines)), size, leading or size * 1.42)

    @staticmethod
    def lines(text: str, width: float, size: float, bold: bool, max_lines: int | None) -> list[str]:
        lines = [line for line in wrap(text, width, size, bold)] or [""]
        if max_lines and len(lines) > max_lines:
            lines = lines[: max_lines - 1] + [truncate(" ".join(lines[max_lines - 1 :]) + " …", width, size, bold)]
        return lines

    # -- page 1 ------------------------------------------------------------------------------

    def cover(self) -> None:
        band = 128.0
        self.c.rect(0, 0, PAGE_WIDTH, band, BAND)
        self.c.rect(0, band, PAGE_WIDTH, 3, ACCENT)
        if self.logo:
            self.c.polygons(self.logo, LOGO, x=MARGIN, y=24, scale=0.36)
        self.c.text(MARGIN + (62 if self.logo else 0), 41, self.organization.upper(), size=7.5, bold=True, color=BAND_INK_2, spacing=1.1)
        self.c.text(MARGIN + WIDTH, 34, f"Generated {_day(self.generated.date(), year=True)}, {self.generated:%H:%M}", size=7.5, color=BAND_INK_2, align="right")
        profile = str(self.stats.get("profile") or "").replace("_", " ").strip()
        if profile:
            self.c.text(MARGIN + WIDTH, 45, f"Profile: {profile.capitalize()}", size=7.5, color=BAND_INK_2, align="right")
        self.c.text(MARGIN, 88, TITLE, size=22, bold=True, color=BAND_INK)
        span = "Last day" if self.days == 1 else f"Last {self.days} days"
        self.c.text(MARGIN, 108, f"{self.period}  ·  {span}", size=11, color=BAND_INK_2)
        self.y = band + 22

    def at_a_glance(self) -> None:
        totals, previous = self.stats["totals"], self.stats.get("previous_totals")
        self.eyebrow(MARGIN, self.y + 6, "At a glance")
        self.y += 14
        incomplete = sum(row["incomplete_runs"] for row in self.stats["coverage"])
        run_note = f"{totals['failed_runs']} failed" + (f", {incomplete} incomplete" if incomplete else "") if totals["failed_runs"] or incomplete else "All completed" if totals["runs"] else "No runs in this period"
        tiles = [
            ("Collection runs", totals["runs"], self.delta(totals, previous, "runs", "neutral") or (run_note, BAD if totals["failed_runs"] else INK_2)),
            ("Threat reports analysed", totals["articles"], self.delta(totals, previous, "articles", "neutral") or (f"{totals['high_priority_articles']} high or critical priority", INK_2)),
            ("CVEs affecting vendors", totals["cves"], self.delta(totals, previous, "cves", "bad") or (f"{totals['critical_cves']} critical · {totals['kev_cves']} in CISA KEV", INK_2)),
            ("Indicators of compromise", totals["indicators"], self.delta(totals, previous, "indicators", "neutral") or (f"from {self.stats['indicators']['articles_with_indicators']} reports", INK_2)),
        ]
        gap = 10
        tile_width = (WIDTH - gap * (len(tiles) - 1)) / len(tiles)
        for index, (label, value, (detail, detail_color)) in enumerate(tiles):
            x = MARGIN + index * (tile_width + gap)
            self.c.rect(x, self.y, tile_width, 70, TINT, radius=6)
            self.c.text(x + 12, self.y + 18, truncate(label, tile_width - 24, 8), size=8, color=INK_2)
            self.c.text(x + 12, self.y + 45, f"{value:,}", size=22, bold=True, color=INK)
            self.c.text(x + 12, self.y + 60, truncate(detail, tile_width - 24, 7.5), size=7.5, color=detail_color)
        self.y += 70 + 8

    def delta(self, totals: dict[str, int], previous: dict[str, int] | None, key: str, up_is: str) -> tuple[str, str] | None:
        """Signed change against the previous period, colored by whether up is good, bad or neither."""
        if not previous:
            return None
        before, now = previous.get(key, 0), totals.get(key, 0)
        if before == 0:
            return (f"New vs previous {self.days} days" if now else f"No change vs previous {self.days} days", INK_2)
        change = (now - before) / before * 100
        color = INK_2
        if up_is != "neutral" and round(change):
            color = BAD if (change > 0) == (up_is == "bad") else GOOD
        return (f"{change:+.0f}% vs previous {self.days} days", color)

    def summary(self) -> None:
        self.section("Executive summary", keep=60)
        for paragraph in _paragraphs(self.brief.get("executive_summary")):
            height = self.measure(paragraph, WIDTH, size=9.5)
            self.need(height)
            self.y += self.paragraph(MARGIN, self.y, WIDTH, paragraph, size=9.5) + 7
        if self.brief.get("source") == "llm":
            self.y += self.paragraph(MARGIN, self.y - 2, WIDTH, "Summary drafted by TIC's local language model from the figures in this report.", size=7.5, color=MUTED) + 6
        posture = str(self.brief.get("risk_posture") or "").strip()
        if posture:
            text_height = self.measure(posture, WIDTH - 32, size=9.5)
            box = text_height + 30
            self.need(box + 6)
            self.y += 3
            self.c.rect(MARGIN, self.y, WIDTH, box, TINT, radius=5)
            self.c.rect(MARGIN, self.y, 3, box, ACCENT)
            self.eyebrow(MARGIN + 16, self.y + 15, "Risk posture", INK_2)
            self.paragraph(MARGIN + 16, self.y + 21, WIDTH - 32, posture, size=9.5)
            self.y += box + 4

    def findings(self) -> None:
        findings = self.stats["key_findings"]
        if not findings:
            return
        self.section("Key findings", keep=60)
        column = (WIDTH - 20) / 2
        row_height = 50
        for index, finding in enumerate(findings):
            row, col = divmod(index, 2)
            if col == 0:
                self.need(row_height)
                top = self.y
                self.c.line(MARGIN, top, MARGIN + WIDTH, top, HAIRLINE)
            x = MARGIN + col * (column + 20)
            self.eyebrow(x, top + 13, finding["label"])
            self.c.text(x, top + 28, truncate(finding["value"], column, 11, True), size=11, bold=True, color=INK)
            self.paragraph(x, top + 32, column, finding["detail"], size=8, color=INK_2, max_lines=1)
            if col == 1 or index == len(findings) - 1:
                self.y = top + row_height
        self.c.line(MARGIN, self.y, MARGIN + WIDTH, self.y, HAIRLINE)
        self.y += 4

    # -- threat landscape ----------------------------------------------------------------------

    def attack_types(self) -> None:
        data = self.stats["attack_types"]
        total = self.stats["totals"]["articles"]
        self.section(
            "Most common attack types",
            f"Share of the {total:,} threat reports collected in this period. A report can describe several attack types; "
            "techniques are the MITRE ATT&CK techniques most often named in reports of that type.",
        )
        rows = data["types"][:7]
        if not rows:
            self.note("No threat reports in this period described a recognised attack type.")
            return
        label_width, bar_width = 176.0, 112.0
        techniques_x = MARGIN + label_width + bar_width + 46
        techniques_width = MARGIN + WIDTH - techniques_x
        self.need(16)
        self.eyebrow(MARGIN, self.y + 7, "Attack type")
        self.eyebrow(MARGIN + label_width, self.y + 7, "Reports")
        self.eyebrow(techniques_x, self.y + 7, "Leading techniques")
        self.y += 14
        top_value = max(row["articles"] for row in rows)
        for row in rows:
            techniques = "; ".join(f"{item['id']} {item['name']}" for item in row["techniques"]) or "None named"
            text_height = self.measure(techniques, techniques_width, size=8, max_lines=2)
            height = max(26.0, text_height + 12)
            self.need(height)
            self.c.line(MARGIN, self.y, MARGIN + WIDTH, self.y, HAIRLINE)
            middle = self.y + height / 2
            self.c.text(MARGIN, middle + 3, truncate(row["name"], label_width - 8, 9, True), size=9, bold=True, color=INK)
            length = max(2.0, bar_width * row["articles"] / top_value)
            self.c.rect(MARGIN + label_width, middle - 4, length, 8, ACCENT, radius=3, corners="right")
            self.c.text(MARGIN + label_width + length + 5, middle + 3, f"{row['articles']} · {round(row['share'] * 100)}%", size=8, color=INK_2)
            self.paragraph(techniques_x, middle - text_height / 2, techniques_width, techniques, size=8, color=INK_2, max_lines=2)
            self.y += height
        self.c.line(MARGIN, self.y, MARGIN + WIDTH, self.y, HAIRLINE)
        self.y += 4

    def threat_actors(self) -> None:
        actors = self.stats["threat_actors"]
        self.section(
            "Most referenced threat actors",
            "Named actors validated against the threat actor catalogue, ranked by the number of reports naming them.",
            keep=50,
        )
        if not actors:
            self.note("No report in this period named a known threat actor.")
            return
        self.table(
            [("Actor", 104, "left"), ("Reports", 52, "right"), ("Attack types", 150, "left"), ("Techniques", 150, "left"), ("Last seen", 59.28, "right")],
            [
                [
                    {"text": actor["name"], "bold": True, "max_lines": 3},
                    str(actor["articles"]),
                    {"text": ", ".join(actor["attack_types"]) or "–", "max_lines": 3},
                    {"text": ", ".join(f"{item['id']} {item['name']}" for item in actor["techniques"]) or "–", "max_lines": 3},
                    _day(date.fromisoformat(actor["last_seen"])),
                ]
                for actor in actors
            ],
        )

    def techniques(self) -> None:
        techniques = self.stats["techniques"][:8]
        self.section("Top MITRE ATT&CK techniques", "Techniques named most often across this period's threat reports.", keep=50)
        if not techniques:
            self.note("No MITRE ATT&CK techniques were identified in this period's reports.")
            return
        self.bars([(f"{item['id']}  {item['name']}", item["articles"]) for item in techniques], label_width=210, unit="report")

    def volume(self) -> None:
        daily = self.stats["daily_articles"]
        if len(daily) < 3:
            return
        self.section("Threat reporting volume", "New threat reports collected per day.", keep=150)
        self.columns([(date.fromisoformat(day["date"]), day["articles"]) for day in daily], height=110)

    def notable_reports(self) -> None:
        reports = self.stats["notable_reports"]
        if not reports:
            return
        self.section("Notable threat reports", "Critical and high-priority reports, active exploitation first.", keep=70)
        for report in reports:
            summary_height = self.measure(report["summary"], WIDTH, size=8.5, max_lines=3) if report["summary"] else 0
            height = 30 + summary_height
            self.need(height + 8)
            self.y += self.paragraph(MARGIN, self.y, WIDTH, report["title"], size=9.5, bold=True, max_lines=2, link=report["url"]) + 2
            meta = " · ".join(part for part in (report["source"], _day(date.fromisoformat(report["date"])) if _is_iso(report["date"]) else report["date"], f"{report['priority']} priority", ", ".join(report["attack_types"][:3]), ", ".join(report["actors"])) if part)
            self.y += self.paragraph(MARGIN, self.y, WIDTH, meta, size=7.5, color=MUTED, max_lines=1) + 3
            if report["summary"]:
                self.y += self.paragraph(MARGIN, self.y, WIDTH, report["summary"], size=8.5, color=INK_2, max_lines=3)
            self.y += 10

    # -- vulnerabilities -----------------------------------------------------------------------

    def vulnerabilities(self) -> None:
        vulns = self.stats["vulnerabilities"]
        self.section(
            "Vulnerability exposure",
            "CVEs published or updated in this period that affect vendors in the monitored estate, from NVD, CVE.org and CISA KEV.",
            keep=150,
        )
        if not vulns["total"]:
            self.note("No CVEs affecting monitored vendors were collected in this period.")
            return
        tiles = [
            ("CVEs tracked", f"{vulns['total']:,}", f"{vulns['new']:,} newly published"),
            ("Critical severity", f"{vulns['severity']['CRITICAL']:,}", f"{_percent(vulns['severity']['CRITICAL'], vulns['total'])} of tracked CVEs"),
            ("Known exploited (KEV)", f"{vulns['kev']:,}", f"{vulns['kev_newly_added']} newly added to the catalogue"),
            ("Most affected vendor", vulns["vendors"][0]["name"] if vulns["vendors"] else "–", f"{vulns['vendors'][0]['cves']} CVEs" if vulns["vendors"] else ""),
        ]
        gap = 10
        tile_width = (WIDTH - gap * 3) / 4
        for index, (label, value, detail) in enumerate(tiles):
            x = MARGIN + index * (tile_width + gap)
            self.c.rect(x, self.y, tile_width, 58, TINT, radius=6)
            self.c.text(x + 10, self.y + 16, truncate(label, tile_width - 20, 7.5), size=7.5, color=INK_2)
            self.c.text(x + 10, self.y + 37, truncate(value, tile_width - 20, 16, True), size=16, bold=True, color=INK)
            self.c.text(x + 10, self.y + 50, truncate(detail, tile_width - 20, 7), size=7, color=INK_2)
        self.y += 58 + 18
        self.severity_mix(vulns["severity"], vulns["total"])
        self.need(150)
        top = self.y
        half = (WIDTH - 24) / 2
        self.eyebrow(MARGIN, top + 7, "Most affected vendors")
        self.y = top + 16
        left_bottom = self.bars([(row["name"], row["cves"]) for row in vulns["vendors"][:6]], label_width=96, unit="CVE", width=half)
        right_x = MARGIN + half + 24
        self.eyebrow(right_x, top + 7, "CVEs in the news")
        y = top + 16
        if vulns["in_the_news"]:
            for row in vulns["in_the_news"]:
                self.c.line(right_x, y, right_x + half, y, HAIRLINE)
                self.c.text(right_x, y + 13, row["id"], size=8.5, bold=True, color=INK)
                self.c.link(right_x, y + 3, text_width(row["id"], 8.5, True), 12, f"https://nvd.nist.gov/vuln/detail/{row['id']}")
                context = " · ".join(part for part in (row.get("vendor"), row.get("severity")) if part) or "Not in tracked vendors"
                self.c.text(right_x + 90, y + 13, truncate(context, half - 90 - text_width("99 reports", 8) - 8, 8), size=8, color=INK_2)
                self.c.text(right_x + half, y + 13, f"{row['articles']} reports", size=8, color=INK_2, align="right")
                y += 19
            self.c.line(right_x, y, right_x + half, y, HAIRLINE)
        else:
            self.c.text(right_x, y + 13, "No CVEs were discussed in this period's reports.", size=8.5, color=MUTED)
            y += 19
        self.y = max(left_bottom, y) + 6

    def severity_mix(self, severity: dict[str, int], total: int) -> None:
        self.need(52)
        self.eyebrow(MARGIN, self.y + 7, "Severity mix")
        self.y += 14
        x = MARGIN
        levels = [(level.capitalize(), severity.get(level, 0)) for level in ("CRITICAL", "HIGH", "MEDIUM", "LOW", "UNKNOWN") if severity.get(level, 0)]
        gaps = 2 * (len(levels) - 1)
        for index, (label, count) in enumerate(levels):
            width = (WIDTH - gaps) * count / max(total, 1)
            corners = "all" if len(levels) == 1 else "none"
            self.c.rect(x, self.y, width, 12, SEVERITY_COLORS[label], radius=3 if corners == "all" else 0, corners=corners)
            x += width + 2
        self.y += 24
        x = MARGIN
        for label, count in levels:
            self.c.rect(x, self.y - 7, 7, 7, SEVERITY_COLORS[label], radius=1.5)
            x += 11
            x += self.c.text(x, self.y, f"{label} {count:,} ({_percent(count, total)})", size=8, color=INK_2) + 16
        self.y += 16

    def priority_cves(self) -> None:
        rows = self.stats["vulnerabilities"]["priority"]
        if not rows:
            return
        self.section("Priority vulnerabilities", "Known exploited first, then by CVSS score and EPSS exploitation probability.", keep=80)
        self.table(
            [("CVE", 86, "left"), ("Vendor", 78, "left"), ("CVSS", 64, "left"), ("EPSS", 42, "right"), ("KEV", 52, "left"), ("What it is", 193.28, "left")],
            [
                [
                    {"text": row["id"], "bold": True, "link": f"https://nvd.nist.gov/vuln/detail/{row['id']}"},
                    row["vendor"],
                    {"text": f"{row['cvss']:.1f} {row['severity']}" if row["cvss"] is not None else row["severity"], "dot": SEVERITY_COLORS.get(row["severity"], SEVERITY_COLORS["Unknown"])},
                    f"{row['epss'] * 100:.0f}%" if row["epss"] is not None else "–",
                    {"text": ("Yes, new" if row["kev_newly_added"] else "Yes") if row["kev"] else "No", "bold": row["kev"]},
                    {"text": row["description"] or "–", "max_lines": 2},
                ]
                for row in rows
            ],
        )

    # -- geopolitics, indicators, actions, coverage -------------------------------------------

    def geopolitical(self) -> None:
        geo = self.stats["geopolitical"]
        self.section("Geopolitical developments", "Regional and geopolitical events from GeoFeed that can affect operations.", keep=40)
        if not geo["events"]:
            self.note("No GeoFeed collection ran in this period, so geopolitical developments are not covered.")
            return
        risk = ", ".join(f"{count} {level.lower()}" for level, count in geo["risk"].items() if count)
        countries = ", ".join(row["name"] for row in geo["countries"][:4])
        summary = f"{geo['events']} events tracked ({risk or 'no risk ratings'}); {geo['action_required_total']} need action." + (f" Most involved: {countries}." if countries else "")
        self.y += self.paragraph(MARGIN, self.y, WIDTH, summary, size=9.5) + 6
        if geo["action_required"]:
            self.table(
                [("Development", 330, "left"), ("Risk", 60, "left"), ("Countries", 125.28, "left")],
                [[{"text": row["title"], "bold": True, "link": row["url"], "max_lines": 2}, row["risk"] or "–", {"text": row["countries"] or "–", "max_lines": 2}] for row in geo["action_required"]],
            )

    def indicators(self) -> None:
        data = self.stats["indicators"]
        total = sum(row["count"] for row in data["by_type"])
        self.section("Indicators of compromise", f"{total:,} unique indicators from {data['articles_with_indicators']} reports, available for blocking and threat hunting.", keep=60)
        if not total:
            self.note("No indicators of compromise were extracted in this period.")
            return
        self.bars([(row["label"], row["count"]) for row in data["by_type"]], label_width=110, unit="")

    def actions(self) -> None:
        actions = [item for item in self.brief.get("recommended_actions") or [] if str(item).strip()]
        if not actions:
            return
        self.section("Recommended actions", keep=50)
        for number, action in enumerate(actions, start=1):
            height = max(18.0, self.measure(action, WIDTH - 28, size=9.5))
            self.need(height + 8)
            self.c.rect(MARGIN, self.y - 1, 16, 16, ACCENT, radius=8)
            self.c.text(MARGIN + 8, self.y + 10.5, str(number), size=8, bold=True, color="#ffffff", align="center")
            self.paragraph(MARGIN + 28, self.y + 1, WIDTH - 28, action, size=9.5)
            self.y += height + 8

    def coverage(self) -> None:
        self.section("Collection coverage", "Collection runs in this period. Failed runs logged errors; incomplete runs stopped before writing final results.", keep=90)
        self.table(
            [("Pipeline", 150, "left"), ("Runs", 60, "right"), ("Failed", 60, "right"), ("Incomplete", 70, "right"), ("Unique items", 80, "right"), ("Last run", 95.28, "right")],
            [
                [
                    {"text": row["label"], "bold": True},
                    str(row["runs"]),
                    {"text": str(row["failed_runs"]), "color": BAD if row["failed_runs"] else INK},
                    str(row["incomplete_runs"]),
                    f"{row['unique_items']:,}",
                    _when(row["last_run"]) if row["last_run"] else "Not run",
                ]
                for row in self.stats["coverage"]
            ],
        )
        notes = (
            f"Method: the reporting period is {self.period} ({self.days} calendar day{'s' if self.days != 1 else ''}). Items collected by several runs are counted once: "
            "reports and events by URL, vulnerabilities by CVE ID. Attack types come from each report's analyst tags and headline. "
            "Threat actor and technique counts are mentions in collected reporting, not confirmed activity against the organisation."
        )
        self.need(self.measure(notes, WIDTH, size=7.5) + 10)
        self.y += 8
        self.y += self.paragraph(MARGIN, self.y, WIDTH, notes, size=7.5, color=MUTED)

    # -- building blocks ---------------------------------------------------------------------

    def note(self, text: str) -> None:
        height = self.measure(text, WIDTH - 24, size=9) + 18
        self.need(height)
        self.c.rect(MARGIN, self.y, WIDTH, height, TINT, radius=5)
        self.paragraph(MARGIN + 12, self.y + 9, WIDTH - 24, text, size=9, color=INK_2)
        self.y += height + 6

    def bars(self, rows: list[tuple[str, int]], *, label_width: float, unit: str, width: float = WIDTH) -> float:
        """Horizontal bars from one baseline, value at each tip; returns the bottom y."""
        if not rows:
            return self.y
        row_height = 19.0
        self.need(row_height * len(rows) + 4)
        top = self.y
        plot_x = MARGIN + label_width
        top_value = max(value for _, value in rows) or 1
        value_room = max(text_width(f"{value:,}" + (f" {unit}s" if unit else ""), 8) for _, value in rows) + 8
        plot_width = width - label_width - value_room
        for index, (label, value) in enumerate(rows):
            middle = top + index * row_height + row_height / 2
            self.c.text(MARGIN, middle + 3, truncate(label, label_width - 10, 8.5), size=8.5, color=INK)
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
        top, baseline = self.y + 6, self.y + 6 + height
        peak = max(value for _, value in series)
        scale = _nice_max(peak)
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
                label, center = _day(day), x + column / 2
                if center + text_width(label, 7) / 2 > plot_right:  # keep the last date inside the margin
                    self.c.text(plot_right, baseline + 12, label, size=7, color=MUTED, align="right")
                else:
                    self.c.text(center, baseline + 12, label, size=7, color=MUTED, align="center")
        self.c.line(plot_left, baseline, plot_right, baseline, AXIS, 0.75)
        self.y = baseline + 22

    def table(self, columns: list[tuple[str, float, str]], rows: list[list[Any]]) -> None:
        """Rows separated by hairlines; the header repeats when a row moves to a new page."""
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


def _block_height(lines: int, size: float, leading: float) -> float:
    return size * 1.1 + (lines - 1) * leading


def _paragraphs(text: Any) -> list[str]:
    return [" ".join(part.split()) for part in re.split(r"\n\s*\n", str(text or "")) if part.strip()]


def _day(value: date, *, year: bool = False) -> str:
    return f"{value.day} {value:%b}" + (f" {value.year}" if year else "")


def _when(iso: str) -> str:
    moment = datetime.fromisoformat(iso)
    return f"{_day(moment.date())}, {moment:%H:%M}"


def _is_iso(value: str) -> bool:
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


def _percent(part: int, whole: int) -> str:
    return f"{round(part / whole * 100)}%" if whole else "0%"


def _nice_max(value: int) -> int:
    for step in (1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000, 2000, 5000):
        if step * 4 >= value:
            return max(step * 4, 4)
    return -(-value // 4) * 4


def _logo_subpaths() -> list[list[tuple[float, float]]]:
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
