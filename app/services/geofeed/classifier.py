"""Classification helpers for geofeed entries."""

from __future__ import annotations

from typing import Any


def classify_domain(text: str) -> str:
    """Classify incident domain as air, maritime, land, multi, or unknown."""
    lowered = text.lower()
    air = any(term in lowered for term in ["air force", "airspace", "drone", "uav", "intercept", "notam"])
    maritime = any(term in lowered for term in ["navy", "warship", "shipping", "port", "maritime", "vessel"])
    land = any(term in lowered for term in ["army", "troops", "border", "incursion", "mobilization"])

    if sum([air, maritime, land]) >= 2:
        return "multi"
    if air:
        return "air"
    if maritime:
        return "maritime"
    if land:
        return "land"
    return "unknown"


def infer_event_type(text: str) -> str:
    """Infer event type label from entry text."""
    lowered = text.lower()
    if "sanction" in lowered:
        return "sanctions"
    if any(term in lowered for term in ["border", "dispute", "essequibo", "esequibo"]):
        return "territorial_dispute"
    if any(term in lowered for term in ["navy", "military", "intercept", "drone", "airspace"]):
        return "military_activity"
    return "unspecified"


def escalation_score(
    text: str,
    weights: dict[str, float],
    amplifiers: dict[str, float],
    dampeners: dict[str, float],
) -> tuple[float, list[str]]:
    """Compute escalation score and matched signal reasons."""
    lowered = text.lower()
    score = 0.0
    reasons: list[str] = []

    for key, weight in weights.items():
        if key.lower() in lowered:
            score += float(weight)
            reasons.append(key)

    for key, weight in amplifiers.items():
        if key.lower() in lowered:
            score += float(weight)
            reasons.append(key)

    for key, weight in dampeners.items():
        if key.lower() in lowered:
            score -= float(weight)
            reasons.append(f"-{key}")

    unique_reasons = list(dict.fromkeys(reasons))[:8]
    return score, unique_reasons


def risk_level(score: float) -> str:
    """Map escalation score to risk level."""
    if score >= 9.0:
        return "High"
    if score >= 6.0:
        return "Elevated"
    if score >= 3.0:
        return "Moderate"
    return "Low"


def decision_label(risk: str, score: float) -> str:
    """Return operational decision label from risk and score."""
    if risk == "High" or score >= 8.0:
        return "Action Required"
    if risk in {"Elevated", "Moderate"} or score >= 5.0:
        return "Prepare"
    return "Monitor"


def summary_metrics(entries: list[dict[str, Any]]) -> dict[str, int]:
    """Compute geofeed summary counters."""
    return {
        "records_checked": len(entries),
        "high_risk": sum(1 for item in entries if item.get("risk_level") == "High"),
        "elevated_risk": sum(1 for item in entries if item.get("risk_level") == "Elevated"),
        "action_required": sum(1 for item in entries if item.get("decision") == "Action Required"),
    }
