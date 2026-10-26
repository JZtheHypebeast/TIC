"""Vendor matching logic for organizational awareness CVE processing."""

from __future__ import annotations

import re
from typing import Any


def build_vendor_pattern(vendor: str) -> re.Pattern[str]:
    """Build vendor-specific regex pattern with known aliases."""
    vendor_lower = vendor.lower()
    if vendor_lower.startswith("forti"):
        return re.compile(r"(?i)\bForti\w*\b")
    if vendor_lower.startswith("palo alto"):
        return re.compile(r"(?i)(\bPalo\s*Alto(\s*Networks)?\b|\bPAN-[A-Za-z0-9]+\b)")

    escaped = re.escape(vendor).replace(r"\ ", r"\s+")
    return re.compile(rf"(?i)\b{escaped}\b")


def build_vendor_patterns(vendors: list[str]) -> list[tuple[str, re.Pattern[str]]]:
    """Compile all vendor patterns used for matching."""
    return [(vendor, build_vendor_pattern(vendor)) for vendor in vendors]


def match_vendor(text: str, patterns: list[tuple[str, re.Pattern[str]]]) -> str | None:
    """Match first known vendor found in text."""
    if not text:
        return None
    for vendor, pattern in patterns:
        if pattern.search(text):
            return vendor
    return None


def extract_vendor_from_cpes(cve: dict[str, Any], patterns: list[tuple[str, re.Pattern[str]]]) -> str | None:
    """Try to extract vendor from CPE URIs."""
    for uri in iter_cpe_uris(cve):
        vendor = match_vendor(uri, patterns)
        if vendor:
            return vendor

        parts = uri.split(":")
        if len(parts) > 3:
            vendor_from_part = match_vendor(parts[3], patterns)
            if vendor_from_part:
                return vendor_from_part

    return None


def scan_text_fields_for_vendor(cve: dict[str, Any], patterns: list[tuple[str, re.Pattern[str]]]) -> str | None:
    """Try to detect vendor from descriptions and references."""
    texts: list[str] = []

    descriptions = cve.get("descriptions", [])
    if isinstance(descriptions, list):
        for item in descriptions:
            if isinstance(item, dict):
                texts.append(str(item.get("value", "")))

    references = cve.get("references", [])
    # NVD API 2.0 returns a list; the legacy 1.x feed nested it under reference_data.
    ref_items = references if isinstance(references, list) else []
    if isinstance(references, dict):
        ref_items = references.get("reference_data", []) or references.get("referenceData", [])
    if isinstance(ref_items, list):
        for ref in ref_items:
            if isinstance(ref, dict):
                texts.append(str(ref.get("url", "")))
                texts.append(str(ref.get("description", "")))

    combined = "\n".join(texts)
    return match_vendor(combined, patterns) if combined else None


def collect_cpe_products(cve: dict[str, Any]) -> list[str]:
    """Return affected product identifiers from CPE URIs."""
    products: list[str] = []
    for uri in iter_cpe_uris(cve):
        parts = uri.split(":")
        if len(parts) >= 5 and parts[0] == "cpe" and parts[1] == "2.3":
            product = parts[4]
            if product:
                products.append(product)
    return products


def iter_cpe_uris(cve: dict[str, Any]) -> list[str]:
    """Collect CPE URIs of the vulnerable products in CVE configuration nodes.

    Platform-only entries (vulnerable: false, e.g. "runs on Microsoft Windows") are skipped so they
    do not attribute a CVE to the platform vendor.
    """
    uris: list[str] = []
    configurations = cve.get("configurations") or []
    # NVD API 2.0: a list of {"nodes": [...]}; the legacy 1.x feed used a single {"nodes": [...]}.
    blocks = configurations if isinstance(configurations, list) else [configurations]
    nodes = [node for block in blocks if isinstance(block, dict) for node in block.get("nodes", []) or []]
    for node in nodes:
        if not isinstance(node, dict):
            continue
        matches = node.get("cpeMatch", []) or []
        if not isinstance(matches, list):
            continue
        for match in matches:
            if not isinstance(match, dict):
                continue
            if match.get("vulnerable") is False:
                continue
            uri = match.get("cpe23Uri") or match.get("criteria")
            if isinstance(uri, str) and uri and uri not in uris:
                uris.append(uri)
    return uris
