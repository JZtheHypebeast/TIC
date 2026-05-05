"""LLM prompts for reporting workflows."""

from __future__ import annotations

import json
from typing import Any


def build_executive_summary_prompt(
    *,
    lookback_days: int,
    metrics: dict[str, Any],
    category_payloads: dict[str, dict[str, Any] | None],
) -> str:
    """Build executive-summary prompt with strict JSON response requirements."""
    signals = _collect_signals(category_payloads)
    coverage = _collect_coverage(category_payloads)
    payload = {
        "lookback_days": lookback_days,
        "metrics": metrics,
        "signals": signals,
        "coverage": coverage,
    }

    return (
        "You are a cyber threat intelligence analyst writing for executive management.\n"
        "Use ONLY the provided data. Do not invent incidents, actors, CVEs, or conclusions.\n"
        "Return valid JSON only with this exact shape:\n"
        "{\n"
        '  "executive_summary": "2-3 short paragraphs max",\n'
        '  "risk_posture": "single concise sentence",\n'
        '  "key_highlights": ["3-6 concise bullet lines"],\n'
        '  "recommended_actions": ["3-6 actionable management recommendations"]\n'
        "}\n"
        "Rules:\n"
        "- Keep language management-friendly and decision-oriented.\n"
        "- You may describe pressure level from current metrics, but do NOT claim increases/decreases/trends unless baseline values are explicitly provided.\n"
        "- Do NOT use wording that implies internal telemetry proof such as 'in our environment' unless explicitly provided as internal evidence.\n"
        "- Do NOT claim IOC uniqueness unless an explicit unique metric is provided.\n"
        "- Recommendations must be concrete and realistic.\n"
        "- Every recommendation must contain: timeframe (e.g. within 24h/48h/7 days), owner/team, and a measurable objective tied to provided metrics/signals.\n"
        "- Prefer recommendations that mention the most prominent threat actors when relevant.\n"
        "- If any category has no data, explicitly mention reduced confidence and coverage gaps.\n\n"
        f"INPUT_DATA={json.dumps(payload, ensure_ascii=True)}"
    )


def _collect_signals(category_payloads: dict[str, dict[str, Any] | None]) -> dict[str, list[str]]:
    """Collect compact top signals from category payloads for prompt grounding."""
    out: dict[str, list[str]] = {
        "organizational_awareness": [],
        "articles": [],
        "geofeed": [],
    }

    for category in out:
        payload = category_payloads.get(category)
        if not isinstance(payload, dict):
            continue
        items = payload.get("items")
        if not isinstance(items, list):
            continue

        signals: list[str] = []
        for item in items:
            if not isinstance(item, dict):
                continue
            if category == "organizational_awareness":
                cve = str(item.get("cve_id", "")).strip()
                title = str(item.get("title", "")).strip()
                signal = cve or title
            else:
                signal = str(item.get("title", "")).strip() or str(item.get("headline", "")).strip()
            if signal:
                signals.append(signal)
            if len(signals) >= 10:
                break
        out[category] = signals

    return out


def _collect_coverage(category_payloads: dict[str, dict[str, Any] | None]) -> dict[str, dict[str, Any]]:
    """Collect category coverage metadata for LLM confidence calibration."""
    coverage: dict[str, dict[str, Any]] = {}
    for category in ("organizational_awareness", "articles", "geofeed"):
        payload = category_payloads.get(category)
        if not isinstance(payload, dict):
            coverage[category] = {"available": False, "runs_considered": 0, "item_count": 0}
            continue
        summary = payload.get("summary", {})
        runs = int(summary.get("runs_considered", 0)) if isinstance(summary, dict) else 0
        items = payload.get("items", [])
        item_count = len(items) if isinstance(items, list) else 0
        coverage[category] = {
            "available": True,
            "runs_considered": runs,
            "item_count": item_count,
        }
    return coverage
