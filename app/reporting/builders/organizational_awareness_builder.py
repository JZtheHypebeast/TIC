"""Markdown report builder for organizational awareness outputs."""

from __future__ import annotations

from collections import defaultdict
from datetime import datetime
from typing import Any

from app.reporting.builders.common import format_generated_utc, link_label, unavailable_sources_line


def build_report(data: dict[str, Any]) -> str:
    """Build markdown report content in legacy-like structured format."""
    summary = data.get("summary", {})
    items = data.get("items", [])
    window = data.get("window", {})

    vendor_groups = _group_by_vendor(items)
    top_vendor, top_count = _top_vendor(vendor_groups)

    lines = [
        "# Structured CVE Intelligence Report",
        "",
        f"**Generated:** {format_generated_utc(data.get('generated_at'))}  ",
        f"**Window:** Last {window.get('hours', 'n/a')} hours",
        f"**New CVEs:** {summary.get('new', 0)}",
        f"**Top Vendor by Count:** {top_vendor} ({top_count})",
        f"**Modified CVEs:** {summary.get('modified', 0)}",
        f"**Known Exploited (KEV):** {summary.get('kev_hits', 0)}"
        + (f" ({summary['kev_added']} newly added)" if summary.get("kev_added") else ""),
    ]
    unavailable = unavailable_sources_line(data)
    if unavailable:
        lines.append(unavailable)
    if summary.get("llm_refinement_failed"):
        lines.append(f"**LLM refinement skipped:** {summary['llm_refinement_failed']} CVEs show the original NVD/CNA description")
    lines.extend(["", "---", ""])

    if not vendor_groups:
        lines.append("_No CVEs found in the selected window._")
        return "\n".join(lines) + "\n"

    for idx, vendor in enumerate(sorted(vendor_groups.keys())):
        group = sorted(vendor_groups[vendor], key=_sort_key)
        new_count = sum(1 for item in group if not bool(item.get("modified_only")))
        modified_count = sum(1 for item in group if bool(item.get("modified_only")))
        unscored_count = sum(1 for item in group if _score(item) is None)

        if idx > 0:
            lines.extend(["", "[[PAGE_BREAK]]", ""])

        lines.append(
            f"## Vendor: {vendor} (Total {len(group)} | New {new_count} | Modified {modified_count} | Unscored {unscored_count})"
        )
        lines.append("")

        for item in group:
            vulnerability = item.get("vulnerability", {})
            source = item.get("source", {})
            cve_id = str(vulnerability.get("id") or "Unknown CVE")
            cve_link = f"https://nvd.nist.gov/vuln/detail/{cve_id}" if cve_id != "Unknown CVE" else None
            score = vulnerability.get("score", {}).get("base")
            modified_marker = " (Modified)" if bool(item.get("modified_only")) else ""

            lines.append(f"### {link_label(cve_id, cve_link)}{modified_marker}")
            lines.append(f"- **CVSS Base Score:** {score if score is not None else 'N/A'}")
            lines.append(f"- **Severity:** {vulnerability.get('severity') or 'N/A'}")
            epss = _epss_text(vulnerability.get("epss"))
            if epss:
                lines.append(f"- **EPSS:** {epss}")
            lines.append(f"- **Published:** {vulnerability.get('published') or 'N/A'}")
            lines.append(f"- **Last Modified:** {vulnerability.get('last_modified') or 'N/A'}")
            lines.append(f"- **Known Exploited (KEV):** {_yes_no(vulnerability.get('known_exploited'))}")
            kev = vulnerability.get("kev") if isinstance(vulnerability.get("kev"), dict) else {}
            if kev.get("date_added"):
                lines.append(f"- **Added to KEV:** {kev['date_added']}{' (new in this window)' if kev.get('newly_added') else ''}")
            if str(kev.get("ransomware_use") or "").casefold() == "known":
                lines.append("- **Ransomware Use:** Known")
            lines.append(f"- **PoC Available:** {_yes_no(vulnerability.get('poc_available'))}")
            lines.append(f"- **Source Verified:** {_yes_no(_source_verified(source))}")
            lines.append(f"- **Description:** {_description_text(vulnerability, item)}")

            poc_refs = vulnerability.get("poc_references", [])
            if isinstance(poc_refs, list) and poc_refs:
                lines.append("- **PoC References:**")
                for url in poc_refs[:5]:
                    lines.append(f"  - {link_label(str(url), str(url))}")

            affected = vulnerability.get("affected_software", [])
            if isinstance(affected, list) and affected:
                for sw in affected:
                    if not isinstance(sw, dict):
                        continue
                    product = str(sw.get("product") or "Unknown product")
                    version = str(sw.get("version") or "").strip()
                    suffix = f" version {version}" if version else ""
                    lines.append(f"- **Affected:** {product}{suffix}")
            else:
                lines.append("- **Affected:** N/A")

            lines.append("")

    return "\n".join(lines) + "\n"


def _group_by_vendor(items: Any) -> dict[str, list[dict[str, Any]]]:
    """Group vulnerability entries by vendor name."""
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    if not isinstance(items, list):
        return grouped
    for item in items:
        if not isinstance(item, dict):
            continue
        vendor = str(item.get("vendor", {}).get("name") or "Unknown Vendor")
        grouped[vendor].append(item)
    return grouped


def _top_vendor(vendor_groups: dict[str, list[dict[str, Any]]]) -> tuple[str, int]:
    """Return top vendor label and count for report header."""
    if not vendor_groups:
        return "None", 0
    vendor, entries = max(vendor_groups.items(), key=lambda pair: len(pair[1]))
    return vendor, len(entries)


def _score(item: dict[str, Any]) -> float | None:
    """Extract CVSS base score as float when available."""
    raw = item.get("vulnerability", {}).get("score", {}).get("base")
    if raw is None:
        return None
    try:
        return float(raw)
    except (TypeError, ValueError):
        return None


def _sort_key(item: dict[str, Any]) -> tuple[int, int, float, float]:
    """Sort entries by status and score: new first, modified last, highest CVSS on top."""
    # New CVEs first; modified-only entries always sink to bottom of vendor group.
    status_rank = 1 if bool(item.get("modified_only")) else 0
    score = _score(item)
    # Within each status bucket: scored entries before unscored, then score descending.
    score_missing_rank = 1 if score is None else 0
    score_rank = -(score if score is not None else 0.0)
    # Tie-breaker: newest vulnerability metadata first.
    newest_rank = -_newest_epoch(item)
    return (status_rank, score_missing_rank, score_rank, newest_rank)


def _newest_epoch(item: dict[str, Any]) -> float:
    """Return epoch seconds for newest available vulnerability timestamp."""
    vulnerability = item.get("vulnerability", {})
    if not isinstance(vulnerability, dict):
        return 0.0
    candidates = [
        str(vulnerability.get("last_modified") or "").strip(),
        str(vulnerability.get("published") or "").strip(),
    ]
    for value in candidates:
        if not value:
            continue
        try:
            return datetime.fromisoformat(value.replace("Z", "+00:00")).timestamp()
        except ValueError:
            continue
    return 0.0


def _source_verified(source: Any) -> bool:
    """Return source verification flag from source payload."""
    if not isinstance(source, dict):
        return False
    if isinstance(source.get("verified"), bool):
        return source["verified"]
    url = str(source.get("url") or "")
    return url.startswith(("http://", "https://"))


def _description_text(vulnerability: dict[str, Any], item: dict[str, Any]) -> str:
    """Resolve best available entry description text."""
    return str(vulnerability.get("description_llm") or vulnerability.get("description") or item.get("notes") or "N/A")


def _epss_text(epss: Any) -> str:
    """'94.1% chance of exploitation in 30 days (99th percentile)' from an EPSS record."""
    if not isinstance(epss, dict):
        return ""
    try:
        score = float(epss["score"])
        percentile = round(float(epss["percentile"]) * 100)
    except (KeyError, TypeError, ValueError):
        return ""
    suffix = "th" if 10 <= percentile % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(percentile % 10, "th")
    return f"{score * 100:.1f}% chance of exploitation in 30 days ({percentile}{suffix} percentile)"


def _yes_no(value: Any) -> str:
    """Convert truthy values to Yes/No labels."""
    return "Yes" if bool(value) else "No"
