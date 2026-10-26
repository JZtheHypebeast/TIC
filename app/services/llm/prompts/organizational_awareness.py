"""Legacy organizational-awareness LLM prompt builder."""

from __future__ import annotations

import re
from typing import Any

# Versions listed per product before the rest are summarised as a range. Vendors such as Cisco
# publish one CPE per firmware build (300+ per CVE); listing them all overflows the model's output.
MAX_LISTED_VERSIONS = 5
_CPE_ESCAPE_RE = re.compile(r"\\(.)")


def build_cve_refine_prompt(entry: dict[str, Any], cve_raw: dict[str, Any], cpes: list[str], current_vendor: str) -> str:
    """Build the exact legacy CVE metadata refinement prompt."""
    cve_id = entry.get("vulnerability", {}).get("id") or cve_raw.get("id") or ""
    score = entry.get("vulnerability", {}).get("score", {}).get("base")
    severity = entry.get("vulnerability", {}).get("severity")
    known_exploited = entry.get("vulnerability", {}).get("known_exploited")

    description = ""
    descriptions = cve_raw.get("descriptions", [])
    if isinstance(descriptions, list):
        for item in descriptions:
            if isinstance(item, dict) and item.get("lang") == "en":
                description = str(item.get("value", ""))
                break

    prompt_parts: list[str] = [
        "You are validating CVE metadata.",
        "You must use ONLY the information explicitly present in the provided description and CPE URIs.",
        "Do NOT infer, guess, or rely on any outside knowledge.",
        "",
        "Return a single JSON object with EXACTLY these keys:",
        '- "vendor": string',
        '- "description": string',
        '- "affected": list of objects with keys "product" (string) and "version" (string)',
        "",
        "STRICT RULES:",
        "1. VENDOR",
        "   - The vendor MUST come directly from the CPE products (<vendor>:<product>) if any exist.",
        "   - If NO CPEs exist, and the description explicitly names a clear software vendor, you MAY use that.",
        "   - If multiple vendors appear, choose the one associated with the affected product according to the CPEs or description.",
        "   - If you are not certain, set vendor to \"\" (empty string). Never guess.",
        "",
        "2. DESCRIPTION",
        "   - Produce a concise 1–3 sentence human-readable summary.",
        "   - Base it ONLY on the provided description text.",
        "   - Do NOT add details not explicitly stated.",
        "",
        "3. AFFECTED",
        "   - Derive ONLY from the CPE products or explicit version ranges in the description.",
        "   - Return ONE object per product, never one per version.",
        "   - 'version' is a short summary: one version, a few comma-separated versions, or a range such as \"3.3.1 through 4.9.2\".",
        "   - If no clear product/version information exists, return an empty list.",
        "",
        "4. PROHIBITIONS",
        "   - NEVER invent vendors, products, or versions.",
        "   - NEVER infer vendor from the organization reporting or fixing the issue.",
        "   - NEVER infer vendor from typical vendors of a vulnerability class.",
        "   - NEVER alter, omit, or restate the CVE ID.",
        "   - Do NOT include any extra keys beyond vendor, description, affected.",
        "",
        "5. FORMAT",
        "   - Return ONLY raw JSON.",
        "",
        f"CVE: {cve_id}",
        f"Current vendor: {current_vendor}",
        f"CVSS: {score} severity={severity}",
        f"Known exploited: {known_exploited}",
        "",
        "Description:",
        description,
        "",
        "CPE products (<vendor>:<product> and affected versions):",
    ]

    prompt_parts.extend(summarize_cpes(cpes) or ["(none)"])
    return "\n".join(prompt_parts)


def summarize_cpes(cpes: list[str]) -> list[str]:
    """Collapse CPE URIs to one line per vendor:product with its versions listed or ranged."""
    versions_by_product: dict[str, list[str]] = {}
    for uri in cpes:
        parts = str(uri).split(":")
        if len(parts) < 6 or parts[0] != "cpe" or not parts[3] or not parts[4]:
            continue
        versions = versions_by_product.setdefault(f"{parts[3]}:{parts[4]}", [])
        version = _CPE_ESCAPE_RE.sub(r"\1", parts[5])
        if version not in ("*", "-", "") and version not in versions:
            versions.append(version)

    return [f"{product} - {summarize_versions(versions)}" if versions else product for product, versions in versions_by_product.items()]


def summarize_versions(versions: list[str]) -> str:
    """List a few versions, or summarise many as a lowest-to-highest range."""
    if len(versions) <= MAX_LISTED_VERSIONS:
        return ", ".join(versions)
    ordered = sorted(versions, key=_version_key)
    return f"{len(versions)} versions from {ordered[0]} through {ordered[-1]}"


def _version_key(version: str) -> list[tuple[int, int | str]]:
    """Natural sort key so 4.10 sorts after 4.9 and 4.1(3a) after 4.1(2b)."""
    return [(0, int(chunk)) if chunk.isdigit() else (1, chunk.casefold()) for chunk in re.findall(r"\d+|[^\d]+", version)]
