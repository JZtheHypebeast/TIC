"""Legacy geofeed LLM prompts ported from previous TIC version."""

from __future__ import annotations

import json
from typing import Any


def build_situation_summary_prompt(title: str, text: str, profile_context: str = "") -> str:
    """Build the exact legacy geofeed situation summary prompt."""
    profile = str(profile_context or "").strip().lower()
    healthcare_profile = profile == "healthcare"
    profile_field_block = ""
    profile_guidance_block = ""
    if healthcare_profile:
        profile_field_block = (
            "  \"nl_healthcare_relevance\": \"<1-3 factual sentences on Dutch hospital relevance, or Not applicable>\",\n"
        )
        profile_guidance_block = (
            "12) nl_healthcare_relevance (healthcare profile only):\n"
            "- Assess whether this event could plausibly affect Dutch hospitals/healthcare providers.\n"
            "- Use ONLY evidence explicitly present in TEXT; do NOT speculate.\n"
            "- Mention concrete pathways only when supported by TEXT (e.g., ransomware affecting healthcare software, medical device/OT disruption, supply-chain exposure, credential theft, service disruption).\n"
            "- If no clear link exists, output exactly: Not applicable.\n\n"
        )
    return (
        "You are a geopolitical risk analyst generating an executive-friendly structured summary.\n"
        "You MUST follow these rules:\n"
        "- Use ONLY information explicitly present in TEXT.\n"
        "- Do NOT introduce assumptions, invented actors, invented locations, or speculative impacts.\n"
        "- If information is not explicitly stated in TEXT, output exactly: Not specified\n"
        "- Return a single valid JSON object and nothing else.\n"
        "- Do not wrap JSON in markdown.\n\n"
        "OUTPUT JSON SCHEMA (exact keys):\n"
        "{\n"
        "  \"risk_level\": \"Low|Moderate|Elevated|High|Not specified\",\n"
        "  \"trend\": \"New|Stable|Escalating|De-escalating|Not specified\",\n"
        "  \"decision\": \"Monitor|Prepare|Action Required|Not specified\",\n"
        "  \"primary_actors\": \"<string or Not specified>\",\n"
        "  \"countries_involved\": \"<comma-separated list or Not specified>\",\n"
        "  \"summary\": \"<2-3 sentences or Not specified>\",\n"
        "  \"situation\": {\n"
        "    \"key_indicators\": \"<bullet lines as one string or Not specified>\",\n"
        "    \"impact\": \"<bullet lines as one string or Not specified>\",\n"
        "    \"osint_indicators\": \"<string or Not specified>\",\n"
        "    \"state\": \"active|ongoing|planned|resolved|neutral|unknown\",\n"
        "    \"domain_category\": \"air|maritime|land|multi|unknown\",\n"
        "    \"domain\": \"air|maritime|land|multi|unknown\",\n"
        "    \"event_type\": \"<short label or Not specified>\",\n"
        "  }\n"
        f"{profile_field_block}"
        "}\n\n"
        "INSTRUCTIONS (follow in order):\n"
        "1) risk_level:\n"
        "- Low: minor event, limited escalation signals.\n"
        "- Moderate: meaningful event but limited spillover.\n"
        "- Elevated: credible escalation signal or regional spillover risk.\n"
        "- High: imminent/active conflict or severe disruption.\n"
        "- Choose based ONLY on TEXT.\n\n"
        "2) trend:\n"
        "- New: first report or new development in TEXT.\n"
        "- Stable: continuing without clear change.\n"
        "- Escalating: TEXT explicitly indicates escalation (e.g., 'escalated', 'expanded', 'strikes', 'blockade widened').\n"
        "- De-escalating: TEXT explicitly indicates reduction/ceasefire/rollback.\n"
        "- Otherwise Not specified.\n\n"
        "3) decision:\n"
        "- Monitor: routine awareness.\n"
        "- Prepare: plausible impact path requiring readiness.\n"
        "- Action Required: immediate operational/compliance action is explicitly suggested by TEXT.\n"
        "- If TEXT does not justify an action posture, use Monitor.\n\n"
        "4) primary_actors:\n"
        "- 1-3 main actors as a comma-separated string.\n"
        "- Must be explicitly named in TEXT.\n"
        "- If unclear, Not specified.\n\n"
        "5) countries_involved:\n"
        "- Comma-separated list of countries explicitly named in TEXT.\n"
        "- DO NOT infer. DO NOT add countries not explicitly named.\n"
        "- If none, Not specified.\n\n"
        "6) summary:\n"
        "- 5-6 sentences, factual.\n"
        "- No speculation.\n"
        "- Must reflect the core event described in TEXT.\n\n"
        "7) key_indicators (Key Signals):\n"
        "- 1-3 bullet lines as ONE string using this exact format:\n"
        "  - <indicator>\n"
        "  - <indicator>\n"
        "- Each indicator MUST be explicitly described in TEXT.\n"
        "- If none, Not specified.\n\n"
        "8) impact (Why it matters — evidence required):\n"
        "- VERY IMPORTANT: Do NOT add finance-related impact unless TEXT explicitly supports it.\n"
        "- Allowed channels (use these exact labels ONLY when supported by TEXT):\n"
        "  - Sanctions/compliance exposure\n"
        "  - Payment disruption\n"
        "  - Market/oil shock\n"
        "  - Shipping/insurance disruption\n"
        "- If TEXT does NOT explicitly mention sanctions/OFAC/Treasury/sanctions enforcement/asset freezes/banking/payments/SWIFT,\n"
        "  then you MUST NOT write 'Sanctions/compliance exposure' or 'Payment disruption'.\n"
        "- If TEXT does NOT explicitly mention prices/production/output/supply/oil/gas/energy markets,\n"
        "  then you MUST NOT write 'Market/oil shock'.\n"
        "- If TEXT does NOT explicitly mention shipping/ports/blocks/interdiction/insurance/routing,\n"
        "  then you MUST NOT write 'Shipping/insurance disruption'.\n"
        "- Every bullet MUST include an evidence phrase copied from TEXT in parentheses.\n"
        "  Example format:\n"
        "  - Shipping/insurance disruption: higher routing risk (evidence: \"naval blockade\")\n"
        "- Write 1-3 bullet lines as ONE string.\n"
        "- If you cannot cite evidence from TEXT for any channel, output exactly: Not specified.\n\n"
        "9) osint_indicators:\n"
        "- Only sources/methods explicitly mentioned in TEXT (e.g., AIS/ship-tracking, satellite imagery, official statement).\n"
        "- If none, Not specified.\n\n"
        "10) state:\n"
        "- Use one of: active, ongoing, planned, resolved, neutral, unknown.\n"
        "- Choose only if TEXT indicates status; otherwise unknown.\n\n"
        "11) domain_category and domain:\n"
        "- domain_category MUST be exactly one of: air, maritime, land, multi, unknown.\n"
        "- domain MUST match domain_category.\n"
        "- Choose based ONLY on what TEXT describes.\n"
        "- Use these cues:\n"
        "  air: air force, aircraft, fighter, drone, airspace, intercept, NOTAM\n"
        "  maritime: navy, warship, vessel, tanker, shipping, port, maritime, coast guard\n"
        "  land: army, ground forces, border, incursion, mobilization, troops\n"
        "  multi: two or more domains explicitly present\n"
        "  unknown: none of the above\n\n"
        "13) event_type:\n"
        "- Short concrete label based ONLY on TEXT (e.g., sanctions, blockade, naval interdiction, border clash).\n"
        "- If unclear, Not specified.\n\n"
        f"{profile_guidance_block}"
        "FINAL REMINDER:\n"
        "- Return JSON only.\n\n"
        f"TITLE: {title}\n\n"
        f"TEXT:\n{text[:6000]}"
    )


def build_comparison_prompt(
    current_entries: list[dict[str, Any]],
    baseline_entries: list[dict[str, Any]],
    label: str,
    strict: bool,
    anchors: list[str],
) -> str:
    """Build the exact latest legacy geofeed comparison prompt variant."""
    strict_block = ""
    if strict:
        strict_block = (
            "STRICT OUTPUT MODE:\n"
            "- Output MUST be a single JSON object with exactly one key: comparison_markdown.\n"
            "- Do NOT output any other keys.\n"
            "- Do NOT include any preamble text.\n\n"
        )

    return (
        "You are GeoFeed. Write an executive COMPARISON narrative in paragraph form.\n"
        f"You are comparing CURRENT_ENTRIES versus {label} (BASELINE_ENTRIES).\n\n"
        "NON-NEGOTIABLE RULES:\n"
        "- Use ONLY the provided entries. Do NOT invent facts.\n"
        "- No tables. The '|' character is forbidden anywhere.\n"
        "- No markdown headings (#). No numbered lists or bullets.\n"
        "- Output must be 6–8 paragraphs separated by a blank line.\n\n"
        "FORMAT REQUIREMENTS (MUST MATCH):\n"
        f"- Paragraph 1 must explicitly mention \"Compared with {label}\" and set the narrative context.\n"
        "- Each paragraph is 2–4 sentences, executive tone.\n"
        "- Final paragraph must explicitly mention Aruba/Caribbean relevance.\n\n"
        "ANCHOR FACTS (MUST BE CONSISTENT WITH THESE COUNTS):\n"
        + "\n".join([f"- {a}" for a in anchors])
        + "\n\n"
        f"{strict_block}"
        "CURRENT_ENTRIES:\n"
        f"{json.dumps(current_entries, ensure_ascii=True)}\n\n"
        "BASELINE_ENTRIES:\n"
        f"{json.dumps(baseline_entries, ensure_ascii=True)}\n"
    )


def build_comparison_repair_prompt(bad_text: str, label: str) -> str:
    """Build the legacy-style repair prompt for malformed comparison output."""
    return (
        "You are GeoFeed.\n"
        f"Convert the following MODEL OUTPUT into STRICT JSON for the comparison versus {label}.\n\n"
        "STRICT OUTPUT RULES:\n"
        "- Output JSON only, with exactly one key: comparison_markdown\n"
        "- comparison_markdown must be a single string\n"
        "- Use \\n for newlines inside the JSON string\n"
        "- Do not include any other keys, commentary, or surrounding text\n\n"
        "CONTENT RULES:\n"
        "- Keep meaning as close as possible to the input\n"
        "- Remove any tables/| characters and any headings that start with '#'\n"
        "- No numbered lists or bullets\n"
        f"- Use 6–8 paragraphs; paragraph 1 must mention \"Compared with {label}\"\n"
        "- Final paragraph must mention Aruba/Caribbean relevance\n\n"
        "MODEL OUTPUT TO CONVERT:\n"
        f"{bad_text}"
    )


def build_comparison_retry_min_prompt(
    current_entries: list[dict[str, Any]],
    baseline_entries: list[dict[str, Any]],
    label: str,
) -> str:
    """Build legacy minimal retry comparison prompt."""
    return (
        f"You are GeoFeed. Write an executive COMPARISON narrative versus {label}.\n"
        "Use ONLY the provided entries. Do NOT invent facts.\n"
        "Output 6–8 paragraphs with blank lines.\n"
        f"Paragraph 1 must mention \"Compared with {label}\"; final paragraph must mention Aruba/Caribbean relevance.\n\n"
        "CURRENT_ENTRIES (trimmed):\n"
        f"{json.dumps(current_entries, ensure_ascii=True)}\n\n"
        "BASELINE_ENTRIES (trimmed):\n"
        f"{json.dumps(baseline_entries, ensure_ascii=True)}\n"
    )
