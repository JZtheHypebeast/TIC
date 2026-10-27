"""LLM prompts for reporting workflows."""

from __future__ import annotations

from typing import Any


def build_executive_summary_prompt(*, facts: list[str], risk_level: str, organization: str = "", sector: str = "") -> str:
    """Executive narrative prompt grounded only in the report's computed facts.

    Small local models restate numbered sentences far more reliably than they reason over raw figures,
    so every number the narrative may use arrives already written out.
    """
    audience = organization or "the organization"
    if sector:
        audience += f", a {sector.replace('_', ' ')}"
    numbered = "\n".join(f"{index}. {fact}" for index, fact in enumerate(facts, start=1))
    return (
        f"You are a cyber threat intelligence analyst writing the executive summary of a periodic threat report "
        f"that the SOC of {audience} presents to executive management.\n"
        "Return valid JSON only with this exact shape:\n"
        "{\n"
        '  "executive_summary": "2 short paragraphs separated by a blank line: first what happened in the threat landscape, then what it means for the organization",\n'
        f'  "risk_posture": "one full sentence that starts with \\"{risk_level}:\\" and gives the main reason",\n'
        '  "recommended_actions": ["3-6 actionable management recommendations"]\n'
        "}\n"
        "Rules:\n"
        "- Use ONLY the FACTS below. Copy every number exactly as written. Never add, combine or calculate numbers.\n"
        "- Never connect a CVE, number or vendor to anything a fact does not connect it to.\n"
        "- Write for executives: plain language, decision-oriented, no unexplained jargon.\n"
        "- Mention the most common attack type, the most referenced threat actor (or that none was named) and the known exploited vulnerabilities.\n"
        f"- The overall risk level is {risk_level}; do not state any other level.\n"
        "- Do not describe trends or changes over time.\n"
        "- This is external intelligence: never say or imply that anything was seen 'in our environment'.\n"
        "- Every recommendation must contain a timeframe (within 24h, 48h or 7 days), an owner/team, and a measurable objective taken from the facts.\n"
        "- If a fact says coverage is missing or runs failed, mention the reduced coverage.\n\n"
        f"FACTS:\n{numbered}\n"
    )
