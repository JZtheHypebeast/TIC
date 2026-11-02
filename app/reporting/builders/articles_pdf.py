"""Threat article report: one articles run as a designed PDF, in the executive report's style."""

from __future__ import annotations

from collections import Counter
from datetime import date, datetime
from typing import Any
from urllib.parse import urlparse

from app.reporting.builders.pdf_layout import (
    HAIRLINE,
    INK_2,
    MARGIN,
    MUTED,
    SEVERITY_COLORS,
    WIDTH,
    ReportLayout,
    day_label,
    percent,
)
from app.services.articles.ioc_memory import IOC_LABELS, defang
from app.services.articles.ttp import TACTIC_ORDER
from app.reporting.executive_stats import (
    CLASSIFICATION_LABELS,
    INDICATOR_TYPES,
    PRIORITY_RANK,
    actor_names,
    article_attack_types,
    top_techniques,
)

TITLE = "Threat Article Report"
PRIORITY_COLORS = {"critical": SEVERITY_COLORS["Critical"], "high": SEVERITY_COLORS["High"], "medium": SEVERITY_COLORS["Medium"], "low": SEVERITY_COLORS["Low"]}
SEVERITY_ORDER = ("Critical", "High", "Medium", "Low")
IOC_LIMIT = 12  # indicators drawn per report; the run's indicator files keep all of them
TTP_LIMIT = 10  # techniques drawn per report; the JSON output keeps all of them
_TECHNIQUE_BASIS = {"stated": "Named in the report"}


def build_pdf(data: dict[str, Any], *, organization: str, generated: datetime | None = None, marking: str = "") -> bytes:
    """Render one articles run's payload."""
    return _Report(data, organization, generated or datetime.now(), marking).build()


def period_label(data: dict[str, Any]) -> str:
    """'26–27 Oct 2026' for a window that crosses midnight, '27 Oct 2026' otherwise."""
    window = data.get("window") if isinstance(data.get("window"), dict) else {}
    try:
        start = datetime.fromisoformat(str(window["start"])).date()
        end = datetime.fromisoformat(str(window["end"])).date()
    except (KeyError, ValueError):
        return day_label(date.today(), year=True)
    if start == end:
        return day_label(end, year=True)
    if (start.year, start.month) == (end.year, end.month):
        return f"{start.day}–{day_label(end, year=True)}"
    return f"{day_label(start, year=start.year != end.year)} – {day_label(end, year=True)}"


class _Report(ReportLayout):
    def __init__(self, data: dict[str, Any], organization: str, generated: datetime, marking: str = "") -> None:
        super().__init__(title=TITLE, period=period_label(data), organization=organization, generated=generated, footer_label="TIC threat article report", marking=marking)
        self.data = data
        raw = data.get("items") if isinstance(data.get("items"), list) else []
        self.items = sorted((item for item in raw if isinstance(item, dict) and not _is_placeholder(item)), key=_priority_order)
        self.hours = int((data.get("window") or {}).get("hours") or 24)

    def build(self) -> bytes:
        self.c.add_page()
        self.cover(f"{self.period}  ·  Last {self.hours} hours")
        self.at_a_glance()
        self.priority_reports()
        self.report_mix()
        if self.c.page_number == 1:
            self.new_page()
        self.attack_types()
        self.threat_actors()
        self.techniques()
        self.tactics()
        self.vulnerabilities()
        self.reports()
        self.coverage()
        self.footers()
        return self.c.to_bytes()

    # -- page 1 ------------------------------------------------------------------------------

    def at_a_glance(self) -> None:
        classes = Counter(str(item.get("classification") or "other") for item in self.items)
        priorities = Counter(str(item.get("priority") or "").lower() for item in self.items)
        indicators = _unique_indicators(self.items)
        with_indicators = sum(1 for item in self.items if _indicators(item))
        fetched = int((self.data.get("summary") or {}).get("fetched") or 0)
        memory = _memory(self.data)
        new = f"{int(memory['new'])} new, " if memory else ""
        self.eyebrow(MARGIN, self.y + 6, "At a glance")
        self.y += 14
        self.kpi_tiles(
            [
                ("Reports analysed", f"{len(self.items):,}", f"from {fetched:,} feed entries" if fetched else "after de-duplication", INK_2),
                ("Active exploitation", f"{classes.get('active_exploitation', 0):,}", f"{classes.get('malware_campaign', 0)} malware campaigns", INK_2),
                ("High or critical priority", f"{priorities.get('high', 0) + priorities.get('critical', 0):,}", f"{priorities.get('critical', 0)} critical", INK_2),
                ("Indicators of compromise", f"{indicators:,}", f"{new}from {with_indicators} reports", INK_2),
            ]
        )

    def priority_reports(self) -> None:
        notable = [item for item in self.items if str(item.get("priority") or "").lower() in {"critical", "high"}][:5]
        self.section("Priority reports", "Critical and high-priority reports, active exploitation first. Every report is detailed later in this document.", keep=70)
        if not notable:
            self.note("No report in this run was rated critical or high priority.")
            return
        for item in notable:
            summary = _summary(item)
            self.need(30 + (self.measure(summary, WIDTH, size=8.5, max_lines=2) if summary else 0) + 8)
            self.y += self.paragraph(MARGIN, self.y, WIDTH, str(item.get("title") or "Untitled"), size=9.5, bold=True, max_lines=2, link=str(item.get("url") or "")) + 2
            self.y += self.paragraph(MARGIN, self.y, WIDTH, _meta(item), size=7.5, color=MUTED, max_lines=1) + 3
            if summary:
                self.y += self.paragraph(MARGIN, self.y, WIDTH, summary, size=8.5, color=INK_2, max_lines=2)
            self.y += 10

    def report_mix(self) -> None:
        classes = Counter(str(item.get("classification") or "other") for item in self.items)
        if not classes:
            return
        self.section("Report mix", "What kind of reporting this run collected.", keep=60)
        self.bars([(CLASSIFICATION_LABELS.get(key, key.replace("_", " ").capitalize()), count) for key, count in classes.most_common()], label_width=150, unit="report")

    # -- threat landscape ----------------------------------------------------------------------

    def attack_types(self) -> None:
        counts = Counter(name for item in self.items for name in article_attack_types(item))
        self.section("Most common attack types", "A report can describe several attack types.", keep=60)
        if not counts:
            self.note("No report in this run described a recognised attack type.")
            return
        self.bars([(name, count) for name, count in counts.most_common(8)], label_width=190, unit="report")

    def threat_actors(self) -> None:
        grouped: dict[str, list[dict[str, Any]]] = {}
        for item in self.items:
            for name in dict.fromkeys(actor_names(item)):
                grouped.setdefault(name, []).append(item)
        if not grouped:
            return
        self.section("Threat actors named", "Actors validated against the threat actor catalogue.", keep=50)
        rows = sorted(grouped.items(), key=lambda pair: (-len(pair[1]), pair[0].lower()))[:8]
        self.table(
            [("Actor", 130, "left"), ("Reports", 56, "right"), ("Attack types", 160, "left"), ("Techniques", 169.28, "left")],
            [
                [
                    {"text": name, "bold": True},
                    str(len(items)),
                    {"text": ", ".join(dict.fromkeys(kind for item in items for kind in article_attack_types(item))) or "–", "max_lines": 3},
                    {"text": ", ".join(f"{row['id']} {row['name']}" for row in top_techniques(items, limit=3)) or "–", "max_lines": 3},
                ]
                for name, items in rows
            ],
        )

    def techniques(self) -> None:
        rows = top_techniques(self.items, limit=8)
        if not rows:
            return
        self.section("Top MITRE ATT&CK techniques", "Techniques named most often across this run's reports.", keep=50)
        self.bars([(f"{row['id']}  {row['name']}", row["articles"]) for row in rows], label_width=210, unit="report")

    def tactics(self) -> None:
        counts = Counter(name for item in self.items for name in {str(t.get("tactic")) for t in _techniques(item) if t.get("tactic")})
        if not counts:
            return
        self.section("Attack stages seen", "ATT&CK tactics the reports show attackers using, in attack order.", keep=50)
        self.bars([(name, counts[name]) for name in TACTIC_ORDER if counts.get(name)], label_width=190, unit="report")

    def vulnerabilities(self) -> None:
        found: dict[str, dict[str, Any]] = {}
        for item in self.items:
            for vuln in item.get("vulnerabilities") or []:
                cve = str(vuln.get("id") or "").upper() if isinstance(vuln, dict) else ""
                if not cve.startswith("CVE-"):
                    continue
                row = found.setdefault(cve, {"id": cve, "severity": "", "cvss": None, "reports": []})
                row["severity"] = row["severity"] or str(vuln.get("severity") or "").capitalize()
                row["cvss"] = row["cvss"] or _number(vuln.get("cvss"))
                row["reports"].append(item)
        if not found:
            return
        rows = sorted(found.values(), key=lambda row: (_severity_rank(row["severity"]), -(row["cvss"] or 0), row["id"]))[:12]
        self.section("Vulnerabilities in the news", f"{len(found)} CVEs discussed in this run's reports, most severe first.", keep=60)
        self.table(
            [("CVE", 100, "left"), ("Severity", 82, "left"), ("CVSS", 44, "right"), ("Discussed in", 289.28, "left")],
            [
                [
                    {"text": row["id"], "bold": True, "link": f"https://nvd.nist.gov/vuln/detail/{row['id']}"},
                    {"text": row["severity"] or "Unknown", "dot": SEVERITY_COLORS.get(row["severity"], SEVERITY_COLORS["Unknown"])},
                    f"{row['cvss']:.1f}" if row["cvss"] is not None else "–",
                    {"text": str(row["reports"][0].get("title") or "Untitled") + (f" (+{len(row['reports']) - 1} more)" if len(row["reports"]) > 1 else ""), "link": str(row["reports"][0].get("url") or "")},
                ]
                for row in rows
            ],
        )

    # -- every report --------------------------------------------------------------------------

    def reports(self) -> None:
        self.section("Reports", f"All {len(self.items)} reports in this run, by priority. Indicators and detection ideas come from each report.", keep=120)
        if not self.items:
            self.note("No threat reports were collected in this run.")
            return
        for item in self.items:
            self.report(item)

    def report(self, item: dict[str, Any]) -> None:
        title = str(item.get("title") or "Untitled")
        summary = _summary(item)
        llm = item.get("llm") if isinstance(item.get("llm"), dict) else {}
        technical = " ".join(str(llm.get("technical_analysis") or llm.get("attack_summary") or "").split())
        facts = [
            ("Threat actors", ", ".join(actor_names(item))),
            ("CVEs", ", ".join(dict.fromkeys(str(v.get("id")).upper() for v in item.get("vulnerabilities") or [] if isinstance(v, dict) and str(v.get("id") or "").upper().startswith("CVE-")))),
        ]
        facts = [(label, value) for label, value in facts if value]
        head = self.measure(title, WIDTH - 12, size=10, bold=True, max_lines=3) + 20 + (self.measure(summary, WIDTH - 12, size=9, max_lines=5) if summary else 0)
        self.need(head + 20)
        priority = str(item.get("priority") or "").lower()
        self.c.rect(MARGIN, self.y + 3.5, 6, 6, PRIORITY_COLORS.get(priority, SEVERITY_COLORS["Unknown"]), radius=3)
        self.y += self.paragraph(MARGIN + 12, self.y, WIDTH - 12, title, size=10, bold=True, max_lines=3, link=str(item.get("url") or "")) + 3
        self.y += self.paragraph(MARGIN + 12, self.y, WIDTH - 12, _meta(item), size=7.5, color=MUTED, max_lines=2) + 6
        if summary:
            self.y += self.paragraph(MARGIN + 12, self.y, WIDTH - 12, summary, size=9, max_lines=5) + 6
        if technical and technical != summary:
            height = self.measure(technical, WIDTH - 12, size=8, max_lines=6)
            self.need(height + 14)
            self.eyebrow(MARGIN + 12, self.y + 6, "Technical analysis")
            self.y += 10
            self.y += self.paragraph(MARGIN + 12, self.y, WIDTH - 12, technical, size=8, color=INK_2, max_lines=6) + 6
        if facts:
            column = (WIDTH - 12) / len(facts)
            heights = [self.measure(value, column - 10, size=8, max_lines=4) for _label, value in facts]
            self.need(max(heights) + 14)
            for index, (label, value) in enumerate(facts):
                x = MARGIN + 12 + index * column
                self.eyebrow(x, self.y + 6, label)
                self.paragraph(x, self.y + 10, column - 10, value, size=8, max_lines=4)
            self.y += max(heights) + 16
        indicators = _indicators(item)
        if indicators:
            self.need(60)
            self.eyebrow(MARGIN + 12, self.y + 6, f"Indicators of compromise ({len(indicators)})")
            self.y += 10
            self.table(
                [("Type", 72, "left"), ("Indicator", 300, "left"), ("Context", 143.28, "left")],
                [[IOC_LABELS.get(str(ioc.get("type")), str(ioc.get("type") or "")), {"text": defang(str(ioc.get("type")), str(ioc.get("value") or "")), "max_lines": 2}, {"text": _ioc_context(ioc) or "–", "color": INK_2}] for ioc in indicators[:IOC_LIMIT]],
            )
            if len(indicators) > IOC_LIMIT:
                self.y += self.paragraph(MARGIN + 12, self.y - 2, WIDTH - 12, f"{len(indicators) - IOC_LIMIT} more indicators in the run's indicator files.", size=7.5, color=MUTED) + 6
        techniques = _techniques(item)
        if techniques:
            self.need(60)
            self.eyebrow(MARGIN + 12, self.y + 6, f"ATT&CK techniques ({len(techniques)})")
            self.y += 10
            self.table(
                [("Technique", 150, "left"), ("Tactic", 85, "left"), ("Evidence", 280.28, "left")],
                [
                    [
                        {"text": f"{row['id']} {row.get('name') or ''}".strip(), "bold": True, "max_lines": 2},
                        {"text": str(row.get("tactic") or "–"), "color": INK_2, "max_lines": 2},
                        {"text": _technique_evidence(row), "color": INK_2, "max_lines": 3},
                    ]
                    for row in techniques[:TTP_LIMIT]
                ],
            )
            if len(techniques) > TTP_LIMIT:
                self.y += self.paragraph(MARGIN + 12, self.y - 2, WIDTH - 12, f"{len(techniques) - TTP_LIMIT} more techniques not shown.", size=7.5, color=MUTED) + 6
        detections = [row for row in item.get("detection_artifacts") or [] if isinstance(row, dict) and (row.get("name") or row.get("idea"))][:3]
        if detections:
            self.need(40)
            self.eyebrow(MARGIN + 12, self.y + 6, "Detection ideas")
            self.y += 11
            for row in detections:
                text = f"{row.get('name')}: {row.get('idea')}" if row.get("name") and row.get("idea") else str(row.get("name") or row.get("idea"))
                height = self.measure(text, WIDTH - 24, size=8, max_lines=3)
                self.need(height + 4)
                self.c.rect(MARGIN + 13, self.y + 3.2, 3, 3, MUTED, radius=1.5)
                self.y += self.paragraph(MARGIN + 22, self.y, WIDTH - 22, text, size=8, color=INK_2, max_lines=3) + 4
        self.y += 6
        self.c.line(MARGIN, self.y, MARGIN + WIDTH, self.y, HAIRLINE)
        self.y += 10

    def coverage(self) -> None:
        summary = self.data.get("summary") if isinstance(self.data.get("summary"), dict) else {}
        sources = self.data.get("sources") if isinstance(self.data.get("sources"), dict) else {}
        health = [row for row in sources.get("feed_health") or [] if isinstance(row, dict)]
        failed = [row for row in health if not row.get("ok")]
        enriched = int(summary.get("llm_enriched") or 0)
        collection = (
            f"Collection: {len(health)} feeds checked" + (f" ({len(failed)} unavailable)" if failed else "") + "; "
            f"{int(summary.get('fetched') or 0):,} feed entries fetched, {int(summary.get('filtered') or 0):,} relevant to threat intelligence and "
            f"{len(self.items):,} reports after de-duplication, {enriched:,} ({percent(enriched, len(self.items))}) analysed by the language model."
        )
        if summary.get("iocs_rejected"):
            collection += (
                f" {int(summary.get('iocs') or 0):,} indicators were kept and {int(summary['iocs_rejected']):,} look-alike values were rejected for lack of evidence; "
                "the JSON results list each rejected value with the reason."
            )
        memory = _memory(self.data)
        if memory:
            collection += f" {int(memory['new']):,} indicators are new to TIC and {int(memory['seen_before']):,} were named in earlier runs."
            if memory.get("expired_since_last_run"):
                collection += f" {int(memory['expired_since_last_run']):,} went stale since the last run: no report has named them for {int(memory['expiry_days'])} days ({int(memory['hash_expiry_days'])} for file hashes)."
        if (self.data.get("window") or {}).get("caught_up"):
            collection += f" The window was extended to {self.hours} hours to cover the time since the previous run."
        if failed:
            collection += " Unavailable: " + "; ".join(f"{urlparse(str(row.get('url') or '')).hostname or row.get('url')} ({row.get('error') or 'unavailable'})" for row in failed) + "."
        self.section("Sources and method", keep=60)
        self.y += self.paragraph(MARGIN, self.y, WIDTH, collection, size=8.5, color=INK_2) + 8
        notes = (
            "Method: reports are collected from security news and vendor research feeds, filtered for threat intelligence content and "
            "de-duplicated. TIC's local language model writes the summary and technical analysis; actors are kept only when they match the "
            "threat actor catalogue. Indicators come from the report and the vendor reports it cites, and are listed only with evidence that "
            "they belong to the attacker: the author defanged them, they are in an indicator section, or the sentence says so. They are defanged "
            "here so they cannot be clicked; the run's indicator files hold every value in full. Common services, "
            "system programs, documentation links and version numbers are excluded. Techniques are listed only when the report names them or "
            "a sentence shows the attacker doing it; that sentence is given as evidence. Priority reflects exploitation and impact as described "
            "in the report, not confirmed activity against the organisation."
        )
        self.need(self.measure(notes, WIDTH, size=7.5) + 10)
        self.y += 4
        self.y += self.paragraph(MARGIN, self.y, WIDTH, notes, size=7.5, color=MUTED)


def _is_placeholder(item: dict[str, Any]) -> bool:
    source = item.get("source")
    stub = (isinstance(source, str) and source.endswith("_stub")) or (isinstance(source, dict) and source.get("type") == "stub")
    return stub or "example.invalid" in str(item.get("url") or "")


def _priority_order(item: dict[str, Any]) -> tuple:
    return (
        PRIORITY_RANK.get(str(item.get("priority") or "").lower(), 9),
        str(item.get("classification")) != "active_exploitation",
        -len(_indicators(item)),
        str(item.get("title") or "").lower(),
    )


def _summary(item: dict[str, Any]) -> str:
    llm = item.get("llm") if isinstance(item.get("llm"), dict) else {}
    return " ".join(str(llm.get("summary") or item.get("text_preview") or "").split())[:900]


def _meta(item: dict[str, Any]) -> str:
    host = (urlparse(str(item.get("url") or "")).hostname or "").removeprefix("www.")
    try:
        published = day_label(datetime.fromisoformat(str(item.get("published")).replace("Z", "+00:00")).date())
    except ValueError:
        published = ""
    classification = str(item.get("classification") or "")
    priority = str(item.get("priority") or "").capitalize()
    financial = item.get("financial_relevance") if isinstance(item.get("financial_relevance"), dict) else {}
    parts = [
        host,
        published,
        CLASSIFICATION_LABELS.get(classification, classification.replace("_", " ").capitalize()) if classification else "",
        f"{priority} priority" if priority else "",
        ", ".join(article_attack_types(item)[:2]),
        f"Financial relevance {financial['score']}/100" if isinstance(financial.get("score"), int) else "",
    ]
    return " · ".join(part for part in parts if part)


def _indicators(item: dict[str, Any]) -> list[dict[str, Any]]:
    """The report's own indicators first, then those from reports it cites."""
    iocs = [ioc for ioc in item.get("iocs") or [] if isinstance(ioc, dict) and ioc.get("type") in INDICATOR_TYPES and ioc.get("value") and ioc.get("use") != "review"]
    return sorted(iocs, key=lambda ioc: bool(ioc.get("source")))


def _memory(data: dict[str, Any]) -> dict[str, Any]:
    return data["ioc_memory"] if isinstance(data.get("ioc_memory"), dict) else {}


def _techniques(item: dict[str, Any]) -> list[dict[str, Any]]:
    return [row for row in item.get("mitre_techniques") or [] if isinstance(row, dict) and row.get("id")]


def _technique_evidence(row: dict[str, Any]) -> str:
    """The proving sentence, with where it came from when that is not the report's own story."""
    evidence = " ".join(str(row.get("evidence") or "").split())
    basis = _TECHNIQUE_BASIS.get(str(row.get("basis")), "")
    cited = (urlparse(str(row.get("source") or "")).hostname or "").removeprefix("www.")
    origin = "; ".join(part for part in (basis, f"cited: {cited}" if cited else "") if part)
    return f"{evidence} ({origin})" if evidence and origin else evidence or origin or "–"


def _unique_indicators(items: list[dict[str, Any]]) -> int:
    return len({(str(ioc["type"]), str(ioc["value"]).lower()) for item in items for ioc in _indicators(item)})


def _ioc_context(ioc: dict[str, Any]) -> str:
    parts: list[str] = [_ioc_history(ioc), str(ioc.get("role") or "")]
    if ioc.get("type") == "hash":
        parts.append(str(ioc.get("algorithm") or "").upper())
        context = " ".join(str(ioc.get("context") or "").split())
        if context and len(context) <= 60 and str(ioc.get("value")) not in context and not context.startswith("..."):
            parts.append(context)
    if ioc.get("confidence") == "medium":
        parts.append("named in the text")
    if ioc.get("source"):
        parts.append(f"cited: {(urlparse(str(ioc['source'])).hostname or '').removeprefix('www.')}")
    return "; ".join(part for part in parts if part)


def _ioc_history(ioc: dict[str, Any]) -> str:
    """'New', or since when and in how many reports TIC has seen it."""
    if ioc.get("status") == "new":
        return "New"
    if ioc.get("status") != "seen_before":
        return ""
    since = day_label(date.fromisoformat(str(ioc["first_seen"])))
    count = int(ioc.get("report_count") or 0)
    return f"Seen since {since}, {count} report{'' if count == 1 else 's'}"


def _number(value: Any) -> float | None:
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _severity_rank(severity: str) -> int:
    return SEVERITY_ORDER.index(severity) if severity in SEVERITY_ORDER else len(SEVERITY_ORDER)
