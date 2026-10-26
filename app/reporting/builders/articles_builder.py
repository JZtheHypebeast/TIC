"""Markdown report builder for article outputs."""

from __future__ import annotations

from typing import Any

from urllib.parse import urlparse

from app.reporting.builders.common import format_generated_utc, link_label, unavailable_sources_line

# Cited reports can list hundreds of indicators; the JSON output keeps all of them.
CITED_IOC_DISPLAY_LIMIT = 40


def build_report(data: dict[str, Any]) -> str:
    """Build markdown article report using legacy visual structure."""
    summary = data.get("summary", {})
    items = data.get("items", [])
    window = data.get("window", {})

    lines = [
        "# LLM Unstructured Threat Intelligence Report",
        "",
        f"**Generated:** {format_generated_utc(data.get('generated_at'))}",
        f"**Window:** Last {window.get('hours', 'n/a')} hours",
        f"**Collected:** {summary.get('deduped', len(items) if isinstance(items, list) else 0)} items",
    ]
    unavailable = unavailable_sources_line(data)
    if unavailable:
        lines.append(unavailable)
    lines.append("")

    if not isinstance(items, list) or not items:
        lines.append("_No article entries found in the selected window._")
        return "\n".join(lines) + "\n"

    for idx, item in enumerate(items, start=1):
        if not isinstance(item, dict):
            continue

        title = str(item.get("title") or "Untitled")
        url = str(item.get("url") or "")
        source = str(item.get("source") or "unknown")
        source_feed = str(item.get("source_feed") or source)
        published = str(item.get("published") or "Not specified")

        lines.append(f"## {idx}. {link_label(title, url)}")
        lines.append(f"_Source: {source_feed} | Timestamp: {published}_")
        cited = [str(url) for url in item.get("cited_reports") or [] if url]
        if cited:
            lines.append(f"_Cited report: {', '.join(link_label(_host(url), url) for url in cited)}_")
        lines.append("")

        llm = item.get("llm", {}) if isinstance(item.get("llm"), dict) else {}
        summary_text = _render_article_summary(item, llm)

        lines.append(f"**Summary:** {summary_text}")
        technical = str(llm.get("technical_analysis") or llm.get("attack_summary") or "").strip()
        if technical:
            lines.append(f"**Technical Analysis:** {technical}")
        nl_healthcare_relevance = str(item.get("nl_healthcare_relevance") or "").strip()
        if nl_healthcare_relevance and nl_healthcare_relevance.casefold() != "not applicable":
            lines.append(f"**Dutch Healthcare Relevance:** {nl_healthcare_relevance}")
        healthcare_label = _format_healthcare_relevance(item)
        if healthcare_label:
            lines.append(healthcare_label)
        financial_label = _format_financial_relevance(item)
        if financial_label:
            lines.append(financial_label)
        lines.append(f"**Classification:** {item.get('classification') or 'Not specified'}")
        actor_label = _format_threat_actors(item)
        if actor_label:
            lines.append(f"**Threat Actor:** {actor_label}")
        vulns_label = _format_vulnerabilities(item)
        if vulns_label:
            lines.append(f"**Vulnerabilities:** {vulns_label}")
        mitre_label = _format_mitre_techniques(item)
        if mitre_label:
            lines.append(f"**MITRE Techniques:** {mitre_label}")

        iocs = item.get("iocs", [])
        if isinstance(iocs, list) and iocs:
            own = [ioc for ioc in iocs if isinstance(ioc, dict) and not ioc.get("source")]
            ioc_lines = [line for line in (_ioc_line(ioc) for ioc in own) if line]
            if ioc_lines:
                lines.append("")
                lines.append("**IOCs:**")
                lines.extend(ioc_lines)
            by_report: dict[str, list[dict[str, Any]]] = {}
            for ioc in iocs:
                if isinstance(ioc, dict) and ioc.get("source"):
                    by_report.setdefault(str(ioc["source"]), []).append(ioc)
            for report_url, report_iocs in by_report.items():
                report_lines = [line for line in (_ioc_line(ioc) for ioc in report_iocs) if line]
                if not report_lines:
                    continue
                lines.append("")
                lines.append(f"**IOCs from cited report ({link_label(_host(report_url), report_url)}):**")
                lines.extend(report_lines[:CITED_IOC_DISPLAY_LIMIT])
                if len(report_lines) > CITED_IOC_DISPLAY_LIMIT:
                    lines.append(f"- {len(report_lines) - CITED_IOC_DISPLAY_LIMIT} more in the JSON output")

        detections = item.get("detection_artifacts")
        if not isinstance(detections, list) and isinstance(llm, dict):
            detections = llm.get("detections")
        if isinstance(detections, list) and detections:
            det_lines: list[str] = []
            for det in detections:
                if not isinstance(det, dict):
                    continue
                name = str(det.get("name") or "").strip()
                idea = str(det.get("idea") or "").strip()
                det_type = str(det.get("type") or "").strip()
                if not name and not idea:
                    continue
                prefix = f"{name}: " if name else ""
                suffix = f" [{det_type}]" if det_type else ""
                det_lines.append(f"- {prefix}{idea}{suffix}".strip())
            if det_lines:
                lines.append("")
                lines.append("**Detection Artifacts:**")
                lines.extend(det_lines)

        if idx < len(items):
            lines.extend(["", "[[PAGE_BREAK]]", ""])

    return "\n".join(lines) + "\n"


def _ioc_line(ioc: dict[str, Any]) -> str:
    """One IOC as a markdown list line: '- type: value (extras)'."""
    ioc_type = str(ioc.get("type") or "ioc")
    ioc_value = str(ioc.get("value") or "")
    if not ioc_value:
        return ""
    extra_parts: list[str] = []
    if ioc_type == "ip":
        scope = str(ioc.get("ip_scope") or "").strip()
        details = str(ioc.get("details") or "").strip()
        if scope:
            extra_parts.append(f"scope={scope}")
        if details:
            extra_parts.append(f"details={details}")
    if ioc_type == "hash":
        algorithm = str(ioc.get("algorithm") or "").strip()
        context = " ".join(str(ioc.get("context") or "").split())
        if algorithm:
            extra_parts.append(algorithm.upper())
        if context and len(context) <= 60 and ioc_value not in context and not context.startswith("..."):
            extra_parts.append(context)
    suffix = f" ({'; '.join(extra_parts)})" if extra_parts else ""
    return f"- {ioc_type}: {ioc_value}{suffix}"


def _host(url: str) -> str:
    host = urlparse(url).hostname or url
    return host.removeprefix("www.")


def _render_article_summary(item: dict[str, Any], llm: dict[str, Any]) -> str:
    """Render clean summary with deterministic fallback when LLM summary is poor/missing."""
    llm_summary = str(llm.get("summary") or "").strip()
    if llm_summary:
        return llm_summary
    preview = str(item.get("text_preview") or "").strip()
    if not preview:
        return "Not specified"
    lines = [line.strip() for line in preview.splitlines() if line.strip()]
    noise_markers = (
        "follow us",
        "facebook",
        "twitter",
        "linkedin",
        "pinterest",
        "home",
        "search",
        "rss",
    )
    cleaned_lines = [line for line in lines if not any(marker in line.casefold() for marker in noise_markers)]
    text = " ".join(cleaned_lines) if cleaned_lines else " ".join(lines)
    text = " ".join(text.split())
    if not text:
        return "Not specified"
    if len(text) <= 380:
        return text
    # Prefer first 2 sentence-like chunks for readability.
    chunks = [part.strip() for part in text.split(".") if part.strip()]
    if chunks:
        return ". ".join(chunks[:2])[:380].rstrip(".") + "."
    return text[:380].rstrip() + "..."


def _format_threat_actors(item: dict[str, Any]) -> str:
    """Format first known threat actor names from normalized record fields."""
    actors = item.get("threat_actors")
    names: list[str] = []
    if isinstance(actors, list):
        for actor in actors:
            if isinstance(actor, dict):
                name = str(actor.get("name") or "").strip()
            else:
                name = str(actor or "").strip()
            if name:
                names.append(name)
    if names:
        return ", ".join(dict.fromkeys(names))

    llm = item.get("llm")
    if isinstance(llm, dict):
        raw = llm.get("threat_actors")
        if isinstance(raw, list):
            for actor in raw:
                if isinstance(actor, dict):
                    name = str(actor.get("name") or "").strip()
                else:
                    name = str(actor or "").strip()
                if name:
                    names.append(name)
    if names:
        return ", ".join(dict.fromkeys(names))
    return ""


def _format_vulnerabilities(item: dict[str, Any]) -> str:
    """Format CVE list for report output."""
    values: list[str] = []
    seen: set[str] = set()

    direct = item.get("vulnerabilities")
    if isinstance(direct, list):
        for vuln in direct:
            cve = _vuln_to_label(vuln)
            if not cve:
                continue
            key = cve.casefold()
            if key in seen:
                continue
            seen.add(key)
            values.append(cve)

    llm = item.get("llm")
    if isinstance(llm, dict):
        cves = llm.get("cves")
        if isinstance(cves, list):
            for vuln in cves:
                cve = _vuln_to_label(vuln)
                if not cve:
                    continue
                key = cve.casefold()
                if key in seen:
                    continue
                seen.add(key)
                values.append(cve)
    return ", ".join(values)


def _vuln_to_label(vuln: Any) -> str:
    """Normalize vulnerability entry to CVE label string."""
    if isinstance(vuln, dict):
        value = str(vuln.get("id") or "").strip()
    else:
        value = str(vuln or "").strip()
    if not value:
        return ""
    upper = value.upper()
    if not upper.startswith("CVE-"):
        return ""
    return upper


def _format_mitre_techniques(item: dict[str, Any]) -> str:
    """Format validated MITRE ATT&CK techniques for report output."""
    values: list[str] = []
    seen: set[str] = set()

    direct = item.get("mitre_techniques")
    if isinstance(direct, list):
        for technique in direct:
            label = _mitre_to_label(technique)
            if not label:
                continue
            key = label.casefold()
            if key in seen:
                continue
            seen.add(key)
            values.append(label)
    return ", ".join(values)


def _format_healthcare_relevance(item: dict[str, Any]) -> str:
    """Render healthcare relevance score/meter for healthcare-profile entries."""
    relevance = item.get("healthcare_relevance")
    if not isinstance(relevance, dict):
        return ""
    score = relevance.get("score")
    level = str(relevance.get("level") or "").strip()
    meter = str(relevance.get("meter") or "").strip()
    confidence = str(relevance.get("confidence") or "").strip()
    if not isinstance(score, int):
        return ""
    label = f"**Healthcare Relevance:** {score}/100"
    if level:
        label += f" ({level})"
    if meter:
        label += f" {meter}"
    if confidence:
        label += f" | confidence={confidence}"
    return label


def _format_financial_relevance(item: dict[str, Any]) -> str:
    """Render financial relevance score/meter for financial profile entries."""
    relevance = item.get("financial_relevance")
    if not isinstance(relevance, dict):
        return ""
    score = relevance.get("score")
    level = str(relevance.get("level") or "").strip()
    meter = str(relevance.get("meter") or "").strip()
    confidence = str(relevance.get("confidence") or "").strip()
    if not isinstance(score, int):
        return ""
    label = f"**Financial Relevance:** {score}/100"
    if level:
        label += f" ({level})"
    if meter:
        label += f" {meter}"
    if confidence:
        label += f" | confidence={confidence}"
    return label


def _mitre_to_label(technique: Any) -> str:
    """Normalize MITRE technique entry to compact display label."""
    if not isinstance(technique, dict):
        return ""
    technique_id = str(technique.get("id") or "").strip().upper()
    if not technique_id.startswith("T") or len(technique_id) < 5:
        return ""
    name = str(technique.get("name") or "").strip()
    if name:
        return f"{technique_id} ({name})"
    return technique_id
