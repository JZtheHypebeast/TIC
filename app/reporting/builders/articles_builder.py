"""Markdown report builder for article outputs."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any


def build_report(data: dict[str, Any]) -> str:
    """Build markdown article report using legacy visual structure."""
    summary = data.get("summary", {})
    items = data.get("items", [])
    window = data.get("window", {})

    lines = [
        "# LLM Unstructured Threat Intelligence Report",
        "",
        f"**Generated:** {_format_generated(data.get('generated_at'))}",
        f"**Window:** Last {window.get('hours', 'n/a')} hours",
        f"**Collected:** {summary.get('deduped', len(items) if isinstance(items, list) else 0)} items",
        "",
    ]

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

        lines.append(f"## {idx}. {_link_label(title, url)}")
        lines.append(f"_Source: {source_feed} | Timestamp: {published}_")
        lines.append("")

        llm = item.get("llm", {}) if isinstance(item.get("llm"), dict) else {}
        summary_text = str(llm.get("summary") or item.get("text_preview") or "Not specified")

        lines.append(f"**Summary:** {summary_text}")
        lines.append(f"**Classification:** {item.get('classification') or 'Not specified'}")
        lines.append(f"**Priority:** {item.get('priority') or 'Not specified'}")
        lines.append(f"**Source Verified:** {_yes_no(item.get('source_verified'))}")

        iocs = item.get("iocs", [])
        if isinstance(iocs, list) and iocs:
            ioc_lines: list[str] = []
            for ioc in iocs[:8]:
                if not isinstance(ioc, dict):
                    continue
                ioc_type = str(ioc.get("type") or "ioc")
                ioc_value = str(ioc.get("value") or "")
                if ioc_value:
                    ioc_lines.append(f"- {ioc_type}: {ioc_value}")
            if ioc_lines:
                lines.append("")
                lines.append("**IOCs:**")
                lines.extend(ioc_lines)

        if llm:
            lines.append("")
            lines.append(f"**Why It Matters:** {llm.get('why_it_matters') or 'Not specified'}")

        if idx < len(items):
            lines.extend(["", "[[PAGE_BREAK]]", ""])

    return "\n".join(lines) + "\n"


def _link_label(label: str, url: str) -> str:
    """Render markdown hyperlink when URL is available."""
    if url.startswith(("http://", "https://")):
        return f"[{label}]({url})"
    return label


def _yes_no(value: Any) -> str:
    """Convert truthy values to Yes/No labels."""
    return "Yes" if bool(value) else "No"


def _format_generated(value: Any) -> str:
    """Format generated timestamp for report header."""
    if not isinstance(value, str) or not value:
        return "unknown"
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(timezone.utc)
    except ValueError:
        return value
    return dt.strftime("%Y-%m-%d %H:%M UTC")
