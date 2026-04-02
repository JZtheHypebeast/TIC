"""Markdown report builder for geofeed outputs."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any


def build_report(data: dict[str, Any]) -> str:
    """Build markdown geofeed report using legacy visual structure."""
    summary = data.get("summary", {})
    items = data.get("items", [])
    window = data.get("window", {})
    comparison = data.get("comparison", {})

    lines = [
        "# GeoFeed Summary",
        "",
        f"Window: last {window.get('hours', 'n/a')} hours",
        f"Generated: {data.get('generated_at', 'unknown')}",
        f"Collected: {summary.get('records_checked', len(items) if isinstance(items, list) else 0)} items",
        "",
    ]

    if not isinstance(items, list) or not items:
        lines.append("_No geofeed entries found in the selected window._")
        return "\n".join(lines) + "\n"

    for idx, item in enumerate(items, start=1):
        if not isinstance(item, dict):
            continue

        title = str(item.get("title") or "Untitled")
        url = str(item.get("url") or "")
        published = _date_label(item.get("published"))
        llm = item.get("llm", {}) if isinstance(item.get("llm"), dict) else {}

        risk = str(llm.get("risk_level") or item.get("risk_level") or "Not specified")
        trend = str(llm.get("trend") or _trend_from_status(item.get("status")))
        decision = str(llm.get("decision") or item.get("decision") or "Monitor")
        actors = str(llm.get("primary_actors") or item.get("primary_actors") or "Not specified")
        countries = str(llm.get("countries_involved") or item.get("countries_involved") or "Not specified")
        summary_text = str(llm.get("summary") or item.get("summary") or "Not specified")
        impact = str(llm.get("situation", {}).get("impact") or "Not specified") if isinstance(llm.get("situation"), dict) else "Not specified"
        key_signals = str(llm.get("situation", {}).get("key_indicators") or "Not specified") if isinstance(llm.get("situation"), dict) else "Not specified"
        osint = str(llm.get("situation", {}).get("osint_indicators") or "Not specified") if isinstance(llm.get("situation"), dict) else "Not specified"
        nl_healthcare_relevance = str(
            item.get("nl_healthcare_relevance")
            or llm.get("nl_healthcare_relevance")
            or ""
        ).strip()

        lines.append(f"### {idx}. {_link_label(title, url)}")
        lines.append(f"**Risk:** {risk} | **Trend:** {trend} | **Date:** {published}")
        lines.append(f"**Decision:** {decision}")
        lines.append(f"**Primary Actors:** {actors}  ")
        lines.append(f"**Countries Involved:** {countries}")
        lines.append("")
        lines.append("**Summary**")
        lines.append(summary_text)
        lines.append("")
        lines.append("**Why It Matters**")
        lines.append(impact)
        if nl_healthcare_relevance and nl_healthcare_relevance.casefold() != "not applicable":
            lines.append("")
            lines.append("**Dutch Healthcare Relevance**")
            lines.append(nl_healthcare_relevance)
        healthcare_label = _format_healthcare_relevance(item)
        if healthcare_label:
            lines.append("")
            lines.append(healthcare_label)
        financial_label = _format_financial_relevance(item)
        if financial_label:
            lines.append("")
            lines.append(financial_label)
        lines.append("")
        lines.append("**Key Signals**")
        lines.append(f"Key Indicators: {key_signals}")
        lines.append(f"OSINT Indicators: {osint}")

        if idx < len(items):
            lines.extend(["", "[[PAGE_BREAK]]", ""])

    comparison_md = comparison.get("markdown") if isinstance(comparison, dict) else None
    comparison_error = comparison.get("error") if isinstance(comparison, dict) else None
    if isinstance(comparison_md, str) and comparison_md.strip():
        lines.extend(["", "## Comparison", comparison_md.strip()])
    elif comparison_error:
        lines.extend(["", "## Comparison", f"Status: unavailable ({comparison_error})"])

    return "\n".join(lines) + "\n"


def _link_label(label: str, url: str) -> str:
    """Render markdown hyperlink when URL is available."""
    if url.startswith(("http://", "https://")):
        return f"[{label}]({url})"
    return label


def _trend_from_status(status: Any) -> str:
    """Map internal comparison status to report trend label."""
    status_text = str(status or "").lower()
    if status_text == "new":
        return "New"
    if status_text == "unchanged":
        return "Stable"
    return "Not specified"


def _date_label(value: Any) -> str:
    """Format item datetime into readable date label."""
    if not isinstance(value, str) or not value:
        return "Not specified"
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(timezone.utc)
    except ValueError:
        return value
    return dt.strftime("%d %b %Y")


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
