"""Normalization helpers for LLM response payloads."""

from __future__ import annotations

from typing import Any


def normalize_article_payload(payload: dict[str, Any]) -> dict[str, Any]:
    """Normalize article LLM payload shape using legacy compatibility rules."""
    out = dict(payload)
    if "iocs" not in out and "indicators_of_compromise" in out:
        out["iocs"] = out.get("indicators_of_compromise") or []

    for key in (
        "mitre_techniques",
        "threat_actors",
        "countries",
        "vendors",
        "iocs",
        "cves",
        "detections",
        "recommendations",
        "tags",
    ):
        if key not in out or out.get(key) is None:
            out[key] = []

    return out
