"""Markdown report builder for executive summary outputs."""

from __future__ import annotations

from typing import Any


CATEGORIES = ["organizational_awareness", "articles", "geofeed"]


def build_report(
    category_payloads: dict[str, dict[str, Any] | None],
    *,
    metrics: dict[str, Any] | None = None,
    llm_narrative: str | None = None,
) -> str:
    """Build executive summary markdown from latest category payloads."""
    lines = ["# Executive Summary", "", "## Category Overview"]

    for category in CATEGORIES:
        payload = category_payloads.get(category)
        if not payload:
            lines.append(f"- {category}: no data available")
            continue

        summary = payload.get("summary", {})
        item_count = len(payload.get("items", []))
        lines.append(f"- {category}: {item_count} item(s), summary={summary}")

    if metrics:
        lines.extend(
            [
                "",
                "## Aggregate Metrics",
                f"- Total items: {metrics.get('total_items', 0)}",
                f"- High priority/risk indicators: {metrics.get('high_priority_or_risk', 0)}",
                f"- Known exploited CVEs: {metrics.get('known_exploited_cves', 0)}",
                f"- Article IOC count: {metrics.get('article_ioc_count', 0)}",
                f"- GeoFeed action-required count: {metrics.get('geofeed_action_required', 0)}",
            ]
        )

    if llm_narrative:
        lines.extend(["", "## Executive Narrative", llm_narrative.strip()])

    return "\n".join(lines) + "\n"
