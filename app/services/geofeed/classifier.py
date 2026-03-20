"""Classification helpers for geofeed entries."""

from __future__ import annotations

import re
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
        if _contains_term(lowered, key):
            score += float(weight)
            reasons.append(key)

    for key, weight in amplifiers.items():
        if _contains_term(lowered, key):
            score += float(weight)
            reasons.append(key)

    for key, weight in dampeners.items():
        if _contains_term(lowered, key):
            score -= float(weight)
            reasons.append(f"-{key}")

    unique_reasons = list(dict.fromkeys(reasons))[:8]
    return score, unique_reasons


def risk_level(score: float, thresholds: dict[str, float] | None = None) -> str:
    """Map escalation score to risk level."""
    if not thresholds:
        thresholds = {"high": 9.0, "elevated": 6.0, "moderate": 3.0}
    if score >= float(thresholds.get("high", 9.0)):
        return "High"
    if score >= float(thresholds.get("elevated", 6.0)):
        return "Elevated"
    if score >= float(thresholds.get("moderate", 3.0)):
        return "Moderate"
    return "Low"


def decision_label(
    risk: str,
    score: float,
    thresholds: dict[str, float] | None = None,
    *,
    prepare_risks: set[str] | None = None,
    action_required_risks: set[str] | None = None,
) -> str:
    """Return operational decision label from risk and score."""
    if not thresholds:
        thresholds = {"prepare_score": 6.0, "action_required_score": 8.0}
    if prepare_risks is None:
        prepare_risks = {"Elevated", "High"}
    if action_required_risks is None:
        action_required_risks = {"High"}

    normalized_risk = (risk or "").strip().title()
    if normalized_risk in action_required_risks or score >= float(thresholds.get("action_required_score", 8.0)):
        return "Action Required"
    if normalized_risk in prepare_risks or score >= float(thresholds.get("prepare_score", 6.0)):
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


def _contains_term(lowered_text: str, term: str) -> bool:
    """Check term match with lightweight boundary logic."""
    normalized = term.strip().lower()
    if not normalized:
        return False
    if any(ch.isalnum() for ch in normalized):
        pattern = r"(?<![a-z0-9])" + re.escape(normalized) + r"(?![a-z0-9])"
        return re.search(pattern, lowered_text) is not None
    return normalized in lowered_text


COUNTRY_ALIASES: dict[str, tuple[str, ...]] = {
    "United States": ("u.s.", "us", "u.s", "united states", "america"),
    "Iran": ("iran",),
    "Israel": ("israel",),
    "Russia": ("russia",),
    "Ukraine": ("ukraine",),
    "China": ("china",),
    "Venezuela": ("venezuela",),
    "Guyana": ("guyana",),
    "Suriname": ("suriname",),
    "Colombia": ("colombia",),
    "Aruba": ("aruba",),
    "Japan": ("japan",),
    "Germany": ("germany",),
    "United Kingdom": ("u.k.", "uk", "united kingdom", "britain"),
}

ACTOR_PATTERNS: list[tuple[str, str]] = [
    (r"\b11th\s+MEU\b", "11th MEU"),
    (r"\bmarine expeditionary unit\b", "Marine Expeditionary Unit"),
    (r"\bmarines?\b", "U.S. Marines"),
    (r"\bu\.?s\.?\s+navy\b", "U.S. Navy"),
    (r"\bnavy\b", "Navy"),
    (r"\bu\.?s\.?\s+air\s+force\b", "U.S. Air Force"),
    (r"\bair force\b", "Air Force"),
    (r"\buss\s+[a-z0-9\-]+\b", "U.S. Navy"),
    (r"\biran(?:ian)?\b", "Iran"),
    (r"\bisrael(?:i)?\b", "Israel"),
    (r"\brussia(?:n)?\b", "Russia"),
    (r"\bukraine(?:ian)?\b", "Ukraine"),
]


def extract_countries(text: str) -> list[str]:
    """Extract explicitly named countries from text without LLM inference."""
    lowered = f" {text.lower()} "
    found: list[str] = []
    for country, aliases in COUNTRY_ALIASES.items():
        for alias in aliases:
            if re.search(rf"(?<![a-z0-9]){re.escape(alias)}(?![a-z0-9])", lowered):
                found.append(country)
                break
    return list(dict.fromkeys(found))


def extract_primary_actors(text: str) -> list[str]:
    """Extract explicit geopolitical actors/orgs from text as fallback."""
    lowered = text.lower()
    actors: list[str] = []
    for pattern, label in ACTOR_PATTERNS:
        if re.search(pattern, lowered):
            actors.append(label)
    actors.extend(extract_countries(text))
    deduped = list(dict.fromkeys(actors))
    return deduped[:4]
