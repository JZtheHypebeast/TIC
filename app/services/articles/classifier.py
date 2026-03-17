"""Classification and IOC extraction for article records."""

from __future__ import annotations

import re


def classify_article(text: str) -> str:
    """Classify an article into a lightweight threat intel category."""
    lowered = text.lower()
    if any(term in lowered for term in ["actively exploited", "in the wild", "exploitation"]):
        return "active_exploitation"
    if any(term in lowered for term in ["ransomware", "malware", "botnet", "campaign"]):
        return "malware_campaign"
    if any(term in lowered for term in ["cve-", "vulnerability", "patch", "advisory"]):
        return "vulnerability"
    return "informational"


def compute_priority(label: str) -> str:
    """Map classification label into a priority string."""
    if label == "active_exploitation":
        return "high"
    if label in {"malware_campaign", "vulnerability"}:
        return "medium"
    return "low"


def extract_iocs(text: str) -> list[dict[str, str]]:
    """Extract basic IOCs from article text."""
    if not text:
        return []

    url_re = re.compile(r"https?://[\w\-.\/?&=%#]+", re.IGNORECASE)
    ip_re = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
    domain_re = re.compile(r"\b([A-Za-z0-9.-]+\.[A-Za-z]{2,})\b")
    hash_re = re.compile(r"\b[a-fA-F0-9]{32,64}\b")

    found: list[dict[str, str]] = []
    for match in url_re.findall(text):
        found.append({"type": "url", "value": match})
    for match in ip_re.findall(text):
        found.append({"type": "ip", "value": match})
    for match in hash_re.findall(text):
        found.append({"type": "hash", "value": match.lower()})
    for match in domain_re.findall(text):
        value = match.lower()
        if value.startswith("www."):
            value = value[4:]
        if value.count(".") >= 1 and not value.replace(".", "").isdigit():
            found.append({"type": "domain", "value": value})

    deduped: list[dict[str, str]] = []
    seen: set[tuple[str, str]] = set()
    for item in found:
        key = (item["type"], item["value"])
        if key in seen:
            continue
        seen.add(key)
        deduped.append(item)
    return deduped
