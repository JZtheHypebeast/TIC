"""Legacy organizational-awareness LLM prompt builder."""

from __future__ import annotations

from typing import Any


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
        "   - The vendor MUST come directly from the CPEs (cpe:2.3:a:<vendor>:<product>:...) if any exist.",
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
        "   - Derive ONLY from CPE URIs or explicit version ranges in the description.",
        "   - For each object in 'affected', include product and version.",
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
        "CPE URIs:",
    ]

    if cpes:
        prompt_parts.extend(cpes)
    else:
        prompt_parts.append("(none)")

    return "\n".join(prompt_parts)
