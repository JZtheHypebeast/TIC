"""GeoFeed LLM prompts: per-item analysis and the optional run-to-run comparison."""

from __future__ import annotations

import json
from typing import Any


def build_assessment_prompt(title: str, text: str, *, organization: str, profile_context: str = "") -> str:
    """Per-item GeoFeed analysis; app.services.geofeed.analysis checks every answer against TEXT."""
    healthcare = str(profile_context or "").strip().lower() == "healthcare"
    healthcare_field = ',\n  "nl_healthcare_relevance": "1-3 factual sentences on relevance to Dutch hospitals, or Not applicable"' if healthcare else ""
    healthcare_rule = (
        "nl_healthcare_relevance: only pathways TEXT supports (ransomware on healthcare software, medical device or OT "
        "disruption, supply chain, service disruption); otherwise exactly Not applicable.\n\n"
        if healthcare
        else ""
    )
    return (
        f"You are a geopolitical analyst for {organization}, the central bank of Aruba, a Dutch Caribbean island "
        "29 km off the coast of Venezuela. Read one news item and describe what it reports.\n\n"
        "Rules:\n"
        "- Use ONLY what TITLE and TEXT state. Do not guess or add outside knowledge.\n"
        "- Write Not specified for any text field the item does not answer, and [] for an empty list.\n"
        "- Return one JSON object and nothing else.\n\n"
        "{\n"
        '  "summary": "1-3 short factual sentences on what happened",\n'
        '  "event": "conflict | military_activity | military_exercise | sanctions | political | economic | crime | disaster | other",\n'
        '  "aggressor": "who is using force or pressure: the country, armed force or group, or Not specified",\n'
        '  "target": "who or what it is aimed at (the victim), or Not specified",\n'
        '  "war_signals": [{"type": "naval | air | strike | ground | blockade | airspace", "evidence": "words copied exactly from TITLE or TEXT"}],\n'
        '  "trend": "Escalating | Stable | De-escalating",\n'
        '  "trend_evidence": "words copied exactly from TITLE or TEXT, or empty",\n'
        f'  "risk_level": "Low | Moderate | Elevated | High"{healthcare_field}\n'
        "}\n\n"
        "war_signals lists military activity the item reports as happening now or ordered, not history, opinion, analysis or product news:\n"
        "- naval: warships, aircraft carriers, submarines or naval task forces deploying, moving or arriving\n"
        "- air: fighter jets, bombers, military drones or other combat aircraft deploying or flying missions\n"
        "- strike: missile, air, drone or artillery strikes, bombings, or armed attacks\n"
        "- ground: troops, infantry, marines or special forces deploying, mobilising, invading or fighting\n"
        "- blockade: blockades, naval interdictions, ship seizures or boardings\n"
        "- airspace: airspace closures, no-fly zones or NOTAMs\n"
        "Exercises, drills and training are military_exercise events; still list their signals.\n\n"
        "trend: Escalating when the item reports conflict or pressure increasing (deployments, strikes, threats, ultimatums, "
        "new sanctions); De-escalating when it reports a reduction (ceasefire, talks, withdrawal, sanctions eased, prisoners "
        "released); otherwise Stable.\n\n"
        "risk_level rates the event itself: High = armed conflict or attack under way; Elevated = military build-up, credible "
        "threats or major new sanctions; Moderate = tension with limited spillover; Low = routine news.\n\n"
        f"{healthcare_rule}"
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
