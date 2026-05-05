"""Markdown report builder for executive summary outputs."""

from __future__ import annotations

from datetime import datetime
from typing import Any


CATEGORIES = ["organizational_awareness", "articles", "geofeed"]


def build_report(
    category_payloads: dict[str, dict[str, Any] | None],
    *,
    metrics: dict[str, Any] | None = None,
    llm_brief: dict[str, Any] | None = None,
    lookback_days: int | None = None,
) -> str:
    """Build executive summary markdown from aggregated category payloads."""
    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M")
    lines = ["# Executive Summary", "", f"Generated: {generated_at}"]
    if lookback_days is not None:
        lines.extend(["", f"Window: last {lookback_days} day(s)"])
    lines.extend(["", "## Executive Snapshot"])

    snapshot = _snapshot_lines(metrics or {})
    if snapshot:
        lines.extend(snapshot)
    else:
        lines.append("- No aggregate metrics available.")

    lines.extend(["", "## Executive Narrative"])
    narrative = _llm_text(llm_brief, "executive_summary")
    lines.append(narrative if narrative else "_LLM executive narrative unavailable for this run._")

    lines.extend(["", "## Risk Posture"])
    posture = _llm_text(llm_brief, "risk_posture")
    if posture:
        lines.append(f"- {_augment_posture_with_coverage(posture, category_payloads)}")
    else:
        lines.append(f"- {_deterministic_risk_posture(metrics or {}, category_payloads)}")

    lines.extend(["", "## Category Overview"])

    for category in CATEGORIES:
        payload = category_payloads.get(category)
        if not payload:
            lines.append(f"- {_label(category)}: no data available")
            continue

        summary = payload.get("summary", {})
        item_count = len(payload.get("items", []))
        runs = summary.get("runs_considered", "n/a") if isinstance(summary, dict) else "n/a"
        lines.append(f"- {_label(category)}: {item_count} items reviewed across {runs} run(s)")

    lines.extend(["", "## Data Coverage"])
    lines.extend(_coverage_lines(category_payloads))

    lines.extend(["", "## Top Threat Actors (Recent)"])
    lines.extend(_top_actor_lines(metrics or {}))
    lines.extend(["", "## Key Highlights"])
    highlights = _llm_list(llm_brief, "key_highlights")
    if highlights:
        lines.extend([f"- {item}" for item in highlights])
    else:
        lines.append("- _LLM highlights unavailable for this run._")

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

    lines.extend(["", "## Recommended Management Actions"])
    actions = _llm_list(llm_brief, "recommended_actions")
    if actions:
        lines.extend([f"- {item}" for item in actions])
    else:
        lines.append("- _LLM recommendations unavailable for this run._")

    return "\n".join(lines) + "\n"


def _snapshot_lines(metrics: dict[str, Any]) -> list[str]:
    total_items = int(metrics.get("total_items", 0) or 0)
    high = int(metrics.get("high_priority_or_risk", 0) or 0)
    kev = int(metrics.get("known_exploited_cves", 0) or 0)
    iocs = int(metrics.get("article_ioc_count", 0) or 0)
    action_required = int(metrics.get("geofeed_action_required", 0) or 0)

    return [
        f"- Total intelligence items reviewed: **{total_items}**",
        f"- High-priority/risk indicators: **{high}**",
        f"- Known exploited vulnerabilities (KEV-linked): **{kev}**",
        f"- Action-required geopolitical developments: **{action_required}**",
        f"- IOC volume for detection/hunting: **{iocs}**",
    ]


def _top_actor_lines(metrics: dict[str, Any]) -> list[str]:
    """Render top threat actor leaderboard from deterministic metrics."""
    actors = metrics.get("top_threat_actors", [])
    if not isinstance(actors, list) or not actors:
        return ["- No actor concentration identified in selected window."]
    lines: list[str] = []
    top_count = 0
    for idx, actor in enumerate(actors[:3], start=1):
        if not isinstance(actor, dict):
            continue
        name = str(actor.get("name", "")).strip() or "Unknown"
        count = int(actor.get("count", 0) or 0)
        top_count = max(top_count, count)
        lines.append(f"- {idx}. {name} ({count} mention(s))")
    if top_count <= 2:
        lines.append("- Concentration: low (actor mentions are sparse in this window).")
    elif top_count <= 5:
        lines.append("- Concentration: moderate (repeat actor presence observed).")
    else:
        lines.append("- Concentration: high (strong repeated actor presence observed).")
    lines.append("- Note: actor prominence is based on mention frequency in ingested intelligence, not confirmed direct targeting.")
    return lines or ["- No actor concentration identified in selected window."]


def _coverage_lines(category_payloads: dict[str, dict[str, Any] | None]) -> list[str]:
    """Render concise data coverage statements by category."""
    lines: list[str] = []
    missing = 0
    for category in CATEGORIES:
        payload = category_payloads.get(category)
        if not isinstance(payload, dict):
            lines.append(f"- {_label(category)}: unavailable in selected window")
            missing += 1
            continue
        summary = payload.get("summary", {})
        runs = summary.get("runs_considered", 0) if isinstance(summary, dict) else 0
        items = payload.get("items", [])
        item_count = len(items) if isinstance(items, list) else 0
        lines.append(f"- {_label(category)}: available ({runs} run(s), {item_count} items)")
    if missing > 0:
        lines.append(f"- Coverage note: {missing} category(ies) missing; confidence should be treated as reduced.")
    return lines


def _label(category: str) -> str:
    """Return human-friendly category label."""
    mapping = {
        "organizational_awareness": "Organizational Awareness",
        "articles": "Articles",
        "geofeed": "GeoFeed",
    }
    return mapping.get(category, category)


def _deterministic_risk_posture(
    metrics: dict[str, Any],
    category_payloads: dict[str, dict[str, Any] | None],
) -> str:
    """Return deterministic risk posture fallback when LLM posture is unavailable."""
    total = int(metrics.get("total_items", 0) or 0)
    high = int(metrics.get("high_priority_or_risk", 0) or 0)
    kev = int(metrics.get("known_exploited_cves", 0) or 0)

    missing_categories = sum(
        1
        for category in CATEGORIES
        if not isinstance(category_payloads.get(category), dict)
    )

    if total <= 0:
        return "No significant signal observed in selected window; confidence limited by low input volume."

    pressure = (high / max(total, 1)) + (kev / max(total, 1))
    if pressure >= 0.75:
        label = "Critical"
    elif pressure >= 0.45:
        label = "High"
    elif pressure >= 0.2:
        label = "Moderate"
    else:
        label = "Low"

    if missing_categories > 0:
        return (
            f"Overall posture is {label}; interpret with reduced confidence because "
            f"{missing_categories} category(ies) have no data in this window."
        )
    return f"Overall posture is {label} based on current hard metrics for this reporting window."


def _augment_posture_with_coverage(
    posture: str,
    category_payloads: dict[str, dict[str, Any] | None],
) -> str:
    """Append coverage-confidence caveat to LLM posture when categories are missing."""
    missing_categories = sum(
        1
        for category in CATEGORIES
        if not isinstance(category_payloads.get(category), dict)
    )
    if missing_categories <= 0:
        return posture
    lowered = posture.lower()
    if "reduced confidence" in lowered or "coverage gap" in lowered:
        return posture
    return (
        f"{posture} Confidence is reduced because {missing_categories} category(ies) "
        "have no data in this window."
    )


def _llm_text(llm_brief: dict[str, Any] | None, key: str) -> str | None:
    """Return trimmed LLM text field when available."""
    if not isinstance(llm_brief, dict):
        return None
    raw = llm_brief.get(key)
    if not isinstance(raw, str):
        return None
    value = raw.strip()
    return value if value else None


def _llm_list(llm_brief: dict[str, Any] | None, key: str) -> list[str]:
    """Return cleaned non-empty string list from LLM brief payload."""
    if not isinstance(llm_brief, dict):
        return []
    raw = llm_brief.get(key)
    if not isinstance(raw, list):
        return []
    items: list[str] = []
    for entry in raw:
        if not isinstance(entry, str):
            continue
        value = entry.strip()
        if value:
            items.append(value)
    return items
