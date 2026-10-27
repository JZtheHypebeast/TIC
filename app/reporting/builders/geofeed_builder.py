"""Markdown report builder for geofeed outputs (the run itself is reported as a PDF by geofeed_pdf)."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from app.reporting.builders.common import link_label
from app.services.geofeed.analysis import NOT_SPECIFIED, assess, backfill, display_title, is_relevant, sort_key


def build_report(data: dict[str, Any]) -> str:
    """Region-first GeoFeed summary: the picture around Aruba, then each relevant development."""
    window = data.get("window", {})
    raw = data.get("items", [])
    items = sorted((backfill(item) for item in raw if isinstance(item, dict) and "example.invalid" not in str(item.get("url") or "")), key=sort_key) if isinstance(raw, list) else []
    lines = [
        "# GeoFeed Situation Report",
        "",
        f"Window: last {window.get('hours', 'n/a')} hours",
        f"Generated: {data.get('generated_at', 'unknown')}",
        "",
    ]
    if not items:
        lines.append("_No geofeed entries found in the selected window._")
        return "\n".join(lines) + "\n"

    assessment = assess(items)
    trend = assessment["trend"]
    lines += [
        "## At a glance",
        "",
        f"- Developments analysed: {assessment['items']} ({assessment['focus_items']} in the Aruba and Caribbean focus region)",
        f"- With war signals: {assessment['war_signal_items']} ({assessment['war_signal_focus_items']} in the focus region)",
        f"- Regional conflict trend: {trend['overall']} ({trend['escalating']} escalating, {trend['de_escalating']} de-escalating, {trend['stable']} stable)",
        f"- Regional risk posture: {assessment['posture']}",
        f"- Relevance to the bank: {assessment['relevance']['High']} high, {assessment['relevance']['Medium']} medium, {assessment['relevance']['Low']} low",
        "",
    ]
    if assessment["channels"]:
        lines += ["## Risk to the bank", "", "| Channel | In region | All | What it means |", "| --- | ---: | ---: | --- |"]
        lines += [f"| {row['label']} | {row['focus_items']} | {row['items']} | {row['meaning']} |" for row in assessment["channels"]]
        lines.append("")

    sections = (
        ("Aruba and Caribbean developments", [item for item in items if item["region"].get("in_focus") and is_relevant(item)]),
        ("Elsewhere in the world", [item for item in items if not item["region"].get("in_focus") and is_relevant(item)]),
    )
    for heading, chosen in sections:
        if not chosen:
            continue
        lines += [f"## {heading}", ""]
        for item in chosen:
            lines += _development(item)
    comparison = data.get("comparison", {})
    comparison_md = comparison.get("markdown") if isinstance(comparison, dict) else None
    comparison_error = comparison.get("error") if isinstance(comparison, dict) else None
    if isinstance(comparison_md, str) and comparison_md.strip():
        lines.extend(["## Comparison", comparison_md.strip()])
    elif comparison_error:
        lines.extend(["## Comparison", f"Status: unavailable ({comparison_error})"])
    return "\n".join(lines).rstrip() + "\n"


def _development(item: dict[str, Any]) -> list[str]:
    cba = item.get("cba") if isinstance(item.get("cba"), dict) else {}
    lines = [
        f"### {link_label(display_title(item), str(item.get('url') or ''))}",
        f"**Region:** {item['region'].get('name')} | **Risk:** {item.get('risk_level') or 'Low'} | **Trend:** {item.get('trend') or 'Stable'} | "
        f"**Relevance to the bank:** {cba.get('level') or 'Low'} | **Date:** {_date_label(item.get('published'))}",
    ]
    if item.get("aggressor", NOT_SPECIFIED) != NOT_SPECIFIED or item.get("target", NOT_SPECIFIED) != NOT_SPECIFIED:
        lines.append(f"**Aggressor:** {item.get('aggressor') or NOT_SPECIFIED} | **Target:** {item.get('target') or NOT_SPECIFIED}")
    lines.append(f"**Countries involved:** {', '.join(item.get('countries') or []) or NOT_SPECIFIED}")
    signals = item.get("war_signals") or []
    if signals:
        exercise = " (exercise or training)" if item.get("military_exercise") else ""
        lines.append(f"**War signals{exercise}:** " + "; ".join(f"{signal['label']} (\"{signal['evidence']}\")" for signal in signals))
    channels = cba.get("channels") or []
    if channels:
        lines.append(f"**Reaches the bank through:** {', '.join(channel['label'] for channel in channels)}")
    summary = str(item.get("summary") or "").strip()
    if summary and summary.rstrip(".") != display_title(item).rstrip("."):
        lines += ["", summary]
    nl_healthcare_relevance = str(item.get("nl_healthcare_relevance") or "").strip()
    if nl_healthcare_relevance and nl_healthcare_relevance.casefold() != "not applicable":
        lines += ["", f"**Dutch Healthcare Relevance:** {nl_healthcare_relevance}"]
    return lines + [""]


def _date_label(value: Any) -> str:
    """Format item datetime into readable date label."""
    if not isinstance(value, str) or not value:
        return NOT_SPECIFIED
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(timezone.utc)
    except ValueError:
        return value
    return dt.strftime("%d %b %Y")
