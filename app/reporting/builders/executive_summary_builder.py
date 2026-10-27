"""Markdown version of the executive report, built from the same statistics as the PDF."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from app.reporting.builders.executive_pdf import TITLE, period_label


def build_report(stats: dict[str, Any], brief: dict[str, Any], *, organization: str = "", generated: datetime | None = None) -> str:
    """Build the executive report as Markdown."""
    generated = generated or datetime.now()
    totals = stats["totals"]
    days = stats["window"]["days"]
    lines = [
        f"# {TITLE}",
        "",
        f"{organization + ' · ' if organization else ''}{period_label(stats)} (last {days} day{'s' if days != 1 else ''}) · generated {generated:%Y-%m-%d %H:%M}",
        "",
        "## At a glance",
        f"- Collection runs: **{totals['runs']}** ({totals['failed_runs']} failed)",
        f"- Threat reports analysed: **{totals['articles']}** ({totals['high_priority_articles']} high or critical priority)",
        f"- CVEs affecting monitored vendors: **{totals['cves']}** ({totals['critical_cves']} critical, {totals['kev_cves']} known exploited)",
        f"- Indicators of compromise: **{totals['indicators']}**",
        f"- Geopolitical events: **{totals['geo_events']}** ({totals['geo_action_required']} need action)",
    ]
    previous = stats.get("previous_totals")
    if previous:
        lines.append(f"- Previous {days} days: {previous['runs']} runs, {previous['articles']} threat reports, {previous['cves']} CVEs, {previous['indicators']} indicators")

    lines += ["", "## Executive summary", *_paragraphs(brief.get("executive_summary")), "", "## Risk posture", str(brief.get("risk_posture") or "Not available."), "", "## Key findings"]
    lines += [f"- **{finding['label']}:** {finding['value']} ({finding['detail']})" for finding in stats["key_findings"]] or ["- No findings in this period."]

    lines += ["", "## Most common attack types"]
    attack_types = stats["attack_types"]["types"]
    if attack_types:
        lines += ["| Attack type | Reports | Share | Leading techniques |", "|---|---:|---:|---|"]
        for row in attack_types:
            techniques = "; ".join(f"{item['id']} {item['name']}" for item in row["techniques"]) or "None named"
            lines.append(f"| {row['name']} | {row['articles']} | {round(row['share'] * 100)}% | {techniques} |")
    else:
        lines.append("No threat reports in this period described a recognised attack type.")

    lines += ["", "## Most referenced threat actors"]
    if stats["threat_actors"]:
        lines += ["| Actor | Reports | Attack types | Techniques | Last seen |", "|---|---:|---|---|---|"]
        for actor in stats["threat_actors"]:
            techniques = ", ".join(f"{item['id']} {item['name']}" for item in actor["techniques"]) or "-"
            lines.append(f"| {actor['name']} | {actor['articles']} | {', '.join(actor['attack_types']) or '-'} | {techniques} | {actor['last_seen']} |")
    else:
        lines.append("No report in this period named a known threat actor.")

    lines += ["", "## Top MITRE ATT&CK techniques"]
    lines += [f"- {item['id']} {item['name']}: {item['articles']} report(s)" for item in stats["techniques"]] or ["- None identified."]

    if stats["notable_reports"]:
        lines += ["", "## Notable threat reports"]
        for report in stats["notable_reports"]:
            lines.append(f"- [{report['title']}]({report['url']}) ({report['priority']} priority, {report['date']})" + (f": {report['summary']}" if report["summary"] else ""))

    vulns = stats["vulnerabilities"]
    lines += ["", "## Vulnerability exposure"]
    if vulns["total"]:
        severity = ", ".join(f"{level.capitalize()} {count}" for level, count in vulns["severity"].items() if count)
        lines += [
            f"- CVEs tracked: {vulns['total']} ({vulns['new']} newly published); severity: {severity}",
            f"- Known exploited (CISA KEV): {vulns['kev']} ({vulns['kev_newly_added']} newly added)",
            "- Most affected vendors: " + ", ".join(f"{row['name']} ({row['cves']})" for row in vulns["vendors"]),
            "",
            "| CVE | Vendor | CVSS | EPSS | KEV | Summary |",
            "|---|---|---|---:|---|---|",
        ]
        for row in vulns["priority"]:
            cvss = f"{row['cvss']:.1f} {row['severity']}" if row["cvss"] is not None else row["severity"]
            epss = f"{row['epss'] * 100:.0f}%" if row["epss"] is not None else "-"
            kev = ("Yes, new" if row["kev_newly_added"] else "Yes") if row["kev"] else "No"
            lines.append(f"| {row['id']} | {row['vendor']} | {cvss} | {epss} | {kev} | {_cell(row['description'], 180)} |")
    else:
        lines.append("No CVEs affecting monitored vendors were collected in this period.")

    geo = stats["geopolitical"]
    lines += ["", "## Geopolitical developments"]
    if geo["events"]:
        lines.append(f"- {geo['events']} events tracked; {geo['action_required_total']} need action.")
        lines.append(
            f"- {geo['focus_events']} in the Aruba and Caribbean focus region, {geo['war_signal_focus_events']} with war signals; "
            f"regional trend {geo['trend'].lower()}, posture {geo['posture'].lower()}."
        )
        lines += [f"- Action required: [{row['title']}]({row['url']}) ({row['risk']}, {row['countries']})" for row in geo["action_required"]]
    else:
        lines.append("No GeoFeed collection ran in this period.")

    lines += ["", "## Indicators of compromise"]
    lines += [f"- {row['label']}: {row['count']}" for row in stats["indicators"]["by_type"]] or ["- None extracted."]

    lines += ["", "## Recommended actions"]
    lines += [f"{number}. {action}" for number, action in enumerate(brief.get("recommended_actions") or [], start=1)] or ["- None."]

    lines += ["", "## Collection coverage", "| Pipeline | Runs | Failed | Incomplete | Unique items | Last run |", "|---|---:|---:|---:|---:|---|"]
    for row in stats["coverage"]:
        lines.append(f"| {row['label']} | {row['runs']} | {row['failed_runs']} | {row['incomplete_runs']} | {row['unique_items']} | {row['last_run'] or 'Not run'} |")
    return "\n".join(lines) + "\n"


def _paragraphs(text: Any) -> list[str]:
    parts = [" ".join(part.split()) for part in str(text or "").split("\n\n") if part.strip()]
    out: list[str] = []
    for part in parts or ["Not available."]:
        out += [part, ""]
    return out[:-1]


def _cell(text: str, limit: int) -> str:
    text = text.replace("|", "/")
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"
