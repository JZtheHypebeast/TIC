"""Executive threat intelligence report rendered as a designed PDF from executive_stats output."""

from __future__ import annotations

from datetime import date, datetime
from typing import Any

from app.reporting.builders.pdf_layout import (
    ACCENT,
    BAD,
    GOOD,
    HAIRLINE,
    INK,
    INK_2,
    MARGIN,
    MUTED,
    SEVERITY_COLORS,
    TINT,
    WIDTH,
    ReportLayout,
    day_label,
    is_iso,
    paragraphs,
    percent,
    when_label,
)
from app.services.export.pdf_canvas import text_width, truncate

TITLE = "Threat Intelligence Executive Report"


def build_pdf(stats: dict[str, Any], brief: dict[str, Any], *, organization: str, generated: datetime | None = None, marking: str = "") -> bytes:
    """Render the report; `brief` holds executive_summary, risk_posture and recommended_actions."""
    return _Report(stats, brief, organization, generated or datetime.now(), marking).build()


def period_label(stats: dict[str, Any]) -> str:
    """'21–27 Oct 2026', '28 Sep – 27 Oct 2026' or '27 Oct 2026'."""
    start, end = date.fromisoformat(stats["window"]["start"]), date.fromisoformat(stats["window"]["end"])
    if start == end:
        return day_label(end, year=True)
    if (start.year, start.month) == (end.year, end.month):
        return f"{start.day}–{day_label(end, year=True)}"
    return f"{day_label(start, year=start.year != end.year)} – {day_label(end, year=True)}"


class _Report(ReportLayout):
    def __init__(self, stats: dict[str, Any], brief: dict[str, Any], organization: str, generated: datetime, marking: str = "") -> None:
        super().__init__(title=TITLE, period=period_label(stats), organization=organization, generated=generated, footer_label="TIC executive report", marking=marking)
        self.stats = stats
        self.brief = brief
        self.days = int(stats["window"]["days"])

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

    # -- page 1 ------------------------------------------------------------------------------

    def cover(self) -> None:
        profile = str(self.stats.get("profile") or "").replace("_", " ").strip()
        span = "Last day" if self.days == 1 else f"Last {self.days} days"
        super().cover(f"{self.period}  ·  {span}", details=(f"Profile: {profile.capitalize()}",) if profile else ())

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
        self.kpi_tiles([(label, f"{value:,}", detail, color) for label, value, (detail, color) in tiles])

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
        for paragraph in paragraphs(self.brief.get("executive_summary")):
            height = self.measure(paragraph, WIDTH, size=9.5)
            self.need(height)
            self.y += self.paragraph(MARGIN, self.y, WIDTH, paragraph, size=9.5) + 7
        if self.brief.get("source") == "llm":
            self.y += self.paragraph(MARGIN, self.y - 2, WIDTH, "Summary drafted by TIC's local language model from the figures in this report.", size=7.5, color=MUTED) + 6
        posture = str(self.brief.get("risk_posture") or "").strip()
        if posture:
            self.callout("Risk posture", posture)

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
                    day_label(date.fromisoformat(actor["last_seen"])),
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
            meta = " · ".join(part for part in (report["source"], day_label(date.fromisoformat(report["date"])) if is_iso(report["date"]) else report["date"], f"{report['priority']} priority", ", ".join(report["attack_types"][:3]), ", ".join(report["actors"])) if part)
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
            ("Critical severity", f"{vulns['severity']['CRITICAL']:,}", f"{percent(vulns['severity']['CRITICAL'], vulns['total'])} of tracked CVEs"),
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
            x += self.c.text(x, self.y, f"{label} {count:,} ({percent(count, total)})", size=8, color=INK_2) + 16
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
        self.section("Geopolitical developments", "Events from GeoFeed, which watches Aruba and the wider Caribbean first. Each run's GeoFeed PDF has the detail.", keep=40)
        if not geo["events"]:
            self.note("No GeoFeed collection ran in this period, so geopolitical developments are not covered.")
            return
        risk = ", ".join(f"{count} {level.lower()}" for level, count in geo["risk"].items() if count)
        countries = ", ".join(row["name"] for row in geo["countries"][:4])
        summary = (
            f"{geo['events']} events tracked ({risk or 'no risk ratings'}); {geo['action_required_total']} need action. "
            f"{geo['focus_events']} concern Aruba and the wider Caribbean, {geo['war_signal_focus_events']} of them with war signals; "
            f"the regional conflict trend is {geo['trend'].lower()} and the regional risk posture {geo['posture'].lower()}."
            + (f" Most involved: {countries}." if countries else "")
        )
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
        self.numbered(actions)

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
                    when_label(row["last_run"]) if row["last_run"] else "Not run",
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
