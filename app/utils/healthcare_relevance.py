"""Healthcare profile relevance scoring helpers."""

from __future__ import annotations

from typing import Any


def compute_healthcare_relevance(
    *,
    profile_name: str,
    title: str,
    text: str,
    nl_healthcare_relevance: str,
    iocs: list[dict[str, Any]] | None = None,
    vulnerabilities: list[dict[str, Any]] | None = None,
    threat_actors: list[dict[str, Any]] | None = None,
    llm_payload: dict[str, Any] | None = None,
) -> dict[str, Any] | None:
    """Compute healthcare relevance score using a bounded 0-4 factor model."""
    if str(profile_name).strip().lower() != "healthcare":
        return None

    llm = llm_payload if isinstance(llm_payload, dict) else {}
    merged_text = "\n".join(
        [
            str(title or ""),
            str(text or ""),
            str(nl_healthcare_relevance or ""),
            str(llm.get("summary") or ""),
            str(llm.get("technical_analysis") or ""),
        ]
    ).lower()
    relevance_text = str(nl_healthcare_relevance or "").strip().lower()
    not_applicable = relevance_text == "not applicable"

    likelihood = _factor_likelihood(merged_text, iocs=iocs, vulnerabilities=vulnerabilities, threat_actors=threat_actors)
    patient_safety = _factor_patient_safety(merged_text)
    continuity = _factor_continuity_of_care(merged_text)
    asset_criticality = _factor_asset_criticality(merged_text)
    cascade = _factor_cascade_risk(merged_text)
    mitigation = _factor_mitigation_strength(merged_text)

    # If healthcare context is explicitly not applicable, keep patient-focused
    # dimensions conservative while still reflecting global threat activity.
    if not_applicable:
        patient_safety = min(patient_safety, 1)
        continuity = min(continuity, 1)
        asset_criticality = min(asset_criticality, 1)

    raw_total = (likelihood + patient_safety + continuity + asset_criticality + cascade) - mitigation
    bounded_total = max(0, min(20, raw_total))
    score = int(round((bounded_total / 20.0) * 100))

    evidence_hits = _evidence_hits(merged_text)
    confidence = "low"
    if evidence_hits >= 8:
        confidence = "high"
    elif evidence_hits >= 4:
        confidence = "medium"
    if not_applicable and confidence == "high":
        confidence = "medium"

    return {
        "score": score,
        "level": _level_from_score(score),
        "confidence": confidence,
        "meter": _meter(score),
        "formula": "((L + PS + CC + AC + CR) - M) / 20 * 100",
        "factors": {
            "likelihood": likelihood,
            "patient_safety": patient_safety,
            "continuity_of_care": continuity,
            "asset_criticality": asset_criticality,
            "cascade_risk": cascade,
            "mitigation_strength": mitigation,
        },
    }


def compute_financial_relevance(
    *,
    profile_name: str,
    title: str,
    text: str,
    iocs: list[dict[str, Any]] | None = None,
    vulnerabilities: list[dict[str, Any]] | None = None,
    threat_actors: list[dict[str, Any]] | None = None,
    llm_payload: dict[str, Any] | None = None,
) -> dict[str, Any] | None:
    """Compute financial profile relevance score using the same 0-4 factor model."""
    if str(profile_name).strip().lower() != "financial_institution":
        return None

    llm = llm_payload if isinstance(llm_payload, dict) else {}
    financial_block = llm.get("financial_relevance")
    financial = financial_block if isinstance(financial_block, dict) else {}

    merged_text = "\n".join(
        [
            str(title or ""),
            str(text or ""),
            str(llm.get("summary") or ""),
            str(llm.get("technical_analysis") or ""),
            str(financial.get("reason") or ""),
        ]
    ).lower()

    label = str(financial.get("label") or "").strip().lower()
    reason = str(financial.get("reason") or "").strip().lower()
    explicitly_not_relevant = label == "none" or "not important to financial" in reason or "not relevant" in reason

    likelihood = _factor_likelihood(merged_text, iocs=iocs, vulnerabilities=vulnerabilities, threat_actors=threat_actors)
    financial_operations = _factor_financial_operations_impact(merged_text)
    customer_assets_data = _factor_customer_assets_data_impact(merged_text)
    asset_criticality = _factor_financial_asset_criticality(merged_text)
    cascade = _factor_financial_cascade_risk(merged_text)
    mitigation = _factor_mitigation_strength(merged_text)

    if explicitly_not_relevant:
        financial_operations = min(financial_operations, 1)
        customer_assets_data = min(customer_assets_data, 1)
        asset_criticality = min(asset_criticality, 1)

    raw_total = (likelihood + financial_operations + customer_assets_data + asset_criticality + cascade) - mitigation
    bounded_total = max(0, min(20, raw_total))
    heuristic_score = int(round((bounded_total / 20.0) * 100))

    llm_score = _to_int_0_100(financial.get("score"))
    score = heuristic_score if llm_score is None else int(round((heuristic_score * 0.7) + (llm_score * 0.3)))

    evidence_hits = _financial_evidence_hits(merged_text)
    confidence = "low"
    if evidence_hits >= 8:
        confidence = "high"
    elif evidence_hits >= 4:
        confidence = "medium"
    if explicitly_not_relevant and confidence == "high":
        confidence = "medium"

    return {
        "score": score,
        "level": _level_from_score(score),
        "confidence": confidence,
        "meter": _meter(score),
        "formula": "((L + FO + CA + AC + CR) - M) / 20 * 100",
        "factors": {
            "likelihood": likelihood,
            "financial_operations": financial_operations,
            "customer_assets_data": customer_assets_data,
            "asset_criticality": asset_criticality,
            "cascade_risk": cascade,
            "mitigation_strength": mitigation,
        },
    }


def _contains_any(text: str, terms: tuple[str, ...]) -> bool:
    """Return True when text contains at least one term."""
    return any(term in text for term in terms)


def _count_hits(text: str, terms: tuple[str, ...]) -> int:
    """Return count of term hits in text."""
    return sum(1 for term in terms if term in text)


def _factor_likelihood(
    text: str,
    *,
    iocs: list[dict[str, Any]] | None,
    vulnerabilities: list[dict[str, Any]] | None,
    threat_actors: list[dict[str, Any]] | None,
) -> int:
    """Score likelihood (0-4)."""
    strong_terms = (
        "actively exploited",
        "exploited in the wild",
        "active exploitation",
        "zero-day",
        "ongoing campaign",
    )
    medium_terms = (
        "phishing campaign",
        "malware campaign",
        "ransomware",
        "backdoor",
        "supply chain attack",
        "command-and-control",
    )
    weak_terms = (
        "vulnerability",
        "proof of concept",
        "poc",
        "advisory",
    )

    score = 1
    if _contains_any(text, strong_terms):
        score = 4
    elif _count_hits(text, medium_terms) >= 2:
        score = 3
    elif _contains_any(text, medium_terms):
        score = 2
    elif _contains_any(text, weak_terms):
        score = 1

    ioc_count = len(iocs or [])
    vuln_count = len(vulnerabilities or [])
    actor_count = len(threat_actors or [])
    if ioc_count >= 5 or vuln_count >= 2 or actor_count >= 1:
        score = min(4, max(score, 3))
    elif ioc_count >= 1 or vuln_count >= 1:
        score = min(4, max(score, 2))
    return score


def _factor_patient_safety(text: str) -> int:
    """Score patient safety impact (0-4)."""
    strong_terms = (
        "patient safety",
        "life support",
        "icu",
        "emergency department",
        "surgery",
        "critical care",
    )
    medium_terms = (
        "medical device",
        "clinical system",
        "diagnostic",
        "radiology",
        "infusion pump",
        "ehr",
        "electronic health record",
    )
    if _contains_any(text, strong_terms):
        return 4
    if _count_hits(text, medium_terms) >= 2:
        return 3
    if _contains_any(text, medium_terms):
        return 2
    if _contains_any(text, ("hospital", "healthcare", "clinic")):
        return 1
    return 0


def _factor_continuity_of_care(text: str) -> int:
    """Score continuity-of-care impact (0-4)."""
    strong_terms = (
        "ambulance diversion",
        "patient diversion",
        "service outage",
        "hospital-wide outage",
        "cancelled appointments",
    )
    medium_terms = (
        "downtime",
        "service disruption",
        "unavailable",
        "operations impact",
        "degraded service",
    )
    if _contains_any(text, strong_terms):
        return 4
    hits = _count_hits(text, medium_terms)
    if hits >= 2:
        return 3
    if hits == 1:
        return 2
    if _contains_any(text, ("hospital", "care delivery", "clinical workflow")):
        return 1
    return 0


def _factor_asset_criticality(text: str) -> int:
    """Score asset criticality (0-4)."""
    strong_terms = (
        "medical device",
        "pacs",
        "lis",
        "ehr",
        "electronic health record",
        "identity provider",
        "active directory",
        "clinical systems",
    )
    medium_terms = (
        "email server",
        "database",
        "vpn",
        "domain controller",
        "shared infrastructure",
    )
    if _count_hits(text, strong_terms) >= 2:
        return 4
    if _contains_any(text, strong_terms):
        return 3
    if _contains_any(text, medium_terms):
        return 2
    if _contains_any(text, ("it system", "application", "workstation")):
        return 1
    return 0


def _factor_cascade_risk(text: str) -> int:
    """Score cascade risk (0-4)."""
    strong_terms = (
        "supply chain",
        "third-party",
        "vendor",
        "managed service provider",
        "across hospitals",
        "multiple organizations",
        "nationwide",
    )
    medium_terms = (
        "lateral movement",
        "worm",
        "propagation",
        "shared platform",
        "cross-tenant",
    )
    if _count_hits(text, strong_terms) >= 2:
        return 4
    if _contains_any(text, strong_terms):
        return 3
    if _contains_any(text, medium_terms):
        return 2
    if _contains_any(text, ("single environment", "isolated", "localized")):
        return 1
    return 1


def _factor_mitigation_strength(text: str) -> int:
    """Score mitigation strength (0-4), where higher means better mitigations."""
    strong_terms = (
        "patched",
        "fix available",
        "fixed in",
        "update immediately",
        "mitigation available",
        "workaround available",
    )
    medium_terms = (
        "recommended to patch",
        "advisory published",
        "hardening guidance",
        "monitoring guidance",
    )
    weak_terms = (
        "no patch",
        "not yet fixed",
        "unpatched",
        "unknown mitigation",
    )
    if _contains_any(text, weak_terms):
        return 0
    if _count_hits(text, strong_terms) >= 2:
        return 4
    if _contains_any(text, strong_terms):
        return 3
    if _contains_any(text, medium_terms):
        return 2
    return 1


def _factor_financial_operations_impact(text: str) -> int:
    """Score impact on financial service operations (0-4)."""
    strong_terms = (
        "core banking",
        "payment outage",
        "trading halt",
        "settlement failure",
        "swift disruption",
        "sepa disruption",
    )
    medium_terms = (
        "payment processing",
        "banking operations",
        "atm",
        "cards processing",
        "online banking unavailable",
        "service disruption",
    )
    if _contains_any(text, strong_terms):
        return 4
    hits = _count_hits(text, medium_terms)
    if hits >= 2:
        return 3
    if hits == 1:
        return 2
    if _contains_any(text, ("bank", "payment", "finance", "psp", "fintech")):
        return 1
    return 0


def _factor_customer_assets_data_impact(text: str) -> int:
    """Score customer asset/data impact (0-4)."""
    strong_terms = (
        "account takeover",
        "fund transfer",
        "wire fraud",
        "card theft",
        "wallet drain",
        "transaction manipulation",
    )
    medium_terms = (
        "credential theft",
        "payment card",
        "iban",
        "pii exposure",
        "financial data",
        "fraud campaign",
    )
    if _contains_any(text, strong_terms):
        return 4
    if _count_hits(text, medium_terms) >= 2:
        return 3
    if _contains_any(text, medium_terms):
        return 2
    if _contains_any(text, ("customer data", "accounts", "payment details")):
        return 1
    return 0


def _factor_financial_asset_criticality(text: str) -> int:
    """Score asset criticality for financial institutions (0-4)."""
    strong_terms = (
        "core banking platform",
        "payment gateway",
        "swift",
        "sepa",
        "card processor",
        "trading platform",
        "risk engine",
        "fraud engine",
    )
    medium_terms = (
        "identity provider",
        "active directory",
        "database",
        "vpn",
        "email server",
    )
    if _count_hits(text, strong_terms) >= 2:
        return 4
    if _contains_any(text, strong_terms):
        return 3
    if _contains_any(text, medium_terms):
        return 2
    if _contains_any(text, ("it system", "application", "workstation")):
        return 1
    return 0


def _factor_financial_cascade_risk(text: str) -> int:
    """Score cascade risk for financial ecosystem propagation (0-4)."""
    strong_terms = (
        "supply chain",
        "third-party",
        "vendor",
        "managed service provider",
        "interbank",
        "clearing house",
        "multiple banks",
        "nationwide",
    )
    medium_terms = (
        "lateral movement",
        "worm",
        "propagation",
        "shared platform",
        "cloud provider",
    )
    if _count_hits(text, strong_terms) >= 2:
        return 4
    if _contains_any(text, strong_terms):
        return 3
    if _contains_any(text, medium_terms):
        return 2
    if _contains_any(text, ("single environment", "isolated", "localized")):
        return 1
    return 1


def _evidence_hits(text: str) -> int:
    """Estimate evidence richness from incident-specific language."""
    terms = (
        "cve-",
        "ioc",
        "hash",
        "command-and-control",
        "ransomware",
        "exploited",
        "vulnerability",
        "phishing",
        "supply chain",
        "medical device",
        "hospital",
    )
    return _count_hits(text, terms)


def _financial_evidence_hits(text: str) -> int:
    """Estimate evidence richness from financial incident language."""
    terms = (
        "bank",
        "payment",
        "psp",
        "fintech",
        "swift",
        "sepa",
        "card",
        "fraud",
        "account takeover",
        "credential theft",
        "cve-",
        "ransomware",
        "supply chain",
    )
    return _count_hits(text, terms)


def _level_from_score(score: int) -> str:
    """Map numeric score to stable level labels."""
    if score >= 75:
        return "critical"
    if score >= 50:
        return "high"
    if score >= 25:
        return "moderate"
    return "low"


def _meter(score: int) -> str:
    """Render a fixed-width ASCII meter from score."""
    width = 20
    filled = int(round((max(0, min(100, score)) / 100.0) * width))
    return "[" + ("#" * filled) + ("-" * (width - filled)) + "]"


def _to_int_0_100(value: Any) -> int | None:
    """Convert value to bounded int score when possible."""
    try:
        parsed = int(float(value))
    except (TypeError, ValueError):
        return None
    return max(0, min(100, parsed))
