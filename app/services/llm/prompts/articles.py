"""Legacy article LLM prompts ported verbatim from the previous TIC version."""

from __future__ import annotations

from typing import Any


SYSTEM_INSTRUCTION = (
    "You are a senior threat intelligence analyst. "
    "You convert raw security articles into structured, actionable threat intelligence."
)


def build_prompt_from_raw(record: dict[str, Any]) -> str:
    """Build the exact legacy article extraction prompt."""
    title = record.get("title") or "(no title)"
    source = record.get("url") or record.get("source") or ""
    ts = record.get("@timestamp") or record.get("timestamp") or ""
    raw_text = (
        record.get("llm_text")
        or record.get("raw_text")
        or record.get("text")
        or record.get("full_text")
        or ""
    )
    profile_context = str(record.get("profile_context") or "").strip().lower()
    healthcare_profile = profile_context == "healthcare"
    snippet = str(raw_text)

    profile_field_block = ""
    profile_guidance_block = ""
    if healthcare_profile:
        profile_field_block = (
            '- "nl_healthcare_relevance": string (1–3 sentences, assess whether/how the described threat could affect Dutch hospitals or healthcare providers; if not applicable, return exactly "Not applicable")\n'
        )
        profile_guidance_block = (
            "- For nl_healthcare_relevance: only use evidence in the article; do not speculate. Mention Dutch hospital impact only when a plausible path is explicitly supported by the text (e.g., ransomware, medical device/OT exposure, supply-chain software used by healthcare, credential theft, service disruption). If no clear link exists, return exactly \"Not applicable\".\n"
        )

    prompt = (
        "You will receive the full raw text of a cyber security article plus metadata.\n"
        "From this raw text alone, extract structured, actionable threat intelligence.\n\n"
        "Return a STRICT JSON object with these fields, in this order:\n\n"
        '- "summary": string (1–3 sentences, plain language, high-level summary of what is happening in the article: who/what/impact)\n'
        '- "technical_analysis": string (2–6 sentences, technical explanation of how the vulnerability/attack/abuse works based only on the article; if no concrete mechanism is described, return an empty string)\n'
        '- "category": string, one of ["Active Exploitation","Malware/Campaign","Tooling/Kit","Vulnerability (no exploitation known)","Patch","Product/Feature Update","Opinion/Editorial","Research","Other"]\n'
        '- "priority": object, representing overall threat relevance:\n'
        '    - "score": integer 0–100 (0 = informational only, 100 = critical/urgent)\n'
        '    - "label": one of ["Informational","Low","Medium","High","Critical"]\n'
        '    - "reason": short explanation based on impact, exploitability, and exposure, only using information in the article\n'
        '- "financial_relevance": object, for financial-sector (banks, PSPs, card schemes, trading, insurance, etc.):\n'
        '    - "score": integer 0–100\n'
        '    - "label": one of ["None","Low","Medium","High","Critical"]\n'
        '    - "reason": short explanation of why this is or is not important to financial institutions\n'
        '- "mitre_techniques": list of objects:\n'
        '    - "id": MITRE ATT&CK ID, e.g. "T1190", or null if unknown\n'
        '    - "name": technique name\n'
        '    - "tactic": ATT&CK tactic, e.g. "Initial Access"\n'
        '    - "confidence": float 0–1\n'
        '    - "reason": short explanation based on the article text\n'
        '- "threat_actors": list of objects:\n'
        '    - "name": actor/campaign name if stated (e.g. "Scattered Spider","Lazarus"), otherwise empty string\n'
        '    - "type": e.g. "APT","Cybercrime","Ransomware group","Insider","Unknown"\n'
        '    - "country": country/region if explicitly stated or strongly implied, otherwise empty string\n'
        '    - "motivation": e.g. "Financial","Espionage","Hacktivism","Unknown"\n'
        '    - "confidence": float 0–1\n'
        '- "countries": list of objects (countries mentioned as victims, infrastructure, or attribution):\n'
        '    - "name": country name\n'
        '    - "role": e.g. "victim","infrastructure","attributed actor","other"\n'
        '    - "confidence": float 0–1\n'
        '- "vendors": list of objects:\n'
        '    - "name": vendor name (e.g. "Microsoft","Cisco","GitLab")\n'
        '    - "product": product or service name if stated (e.g. "Exchange Server","GitLab CE/EE")\n'
        '    - "confidence": float 0–1\n'
        '- "iocs": list of objects (indicators of compromise, ONLY if explicitly present in text):\n'
        '    - "type": e.g. "domain","ip","url","hash","email","filename","registry","other"\n'
        '    - "value": the exact IOC string as seen in the text\n'
        '    - "context": short description of how this IOC is used (e.g. "phishing URL","payload hash","C2 domain","malicious Docker image")\n'
        '    - "confidence": float 0–1\n'
        '- "cves": list of objects (must include every CVE ID explicitly mentioned in the text):\n'
        '    - "id": string CVE identifier, e.g. "CVE-2025-12345"\n'
        '    - "severity": string or null (e.g. "Critical","High","Medium","Low") if stated\n'
        '    - "cvss": string or null if a CVSS score is stated\n'
        '    - "description": short description of what is affected and impact, based only on the article\n'
        '- "detections": list of objects describing practical detection ideas/analytics:\n'
        '    - "name": short name, e.g. "AMOS macOS infostealer execution"\n'
        '    - "type": e.g. "Network","Endpoint","Email","Cloud","Identity","Generic"\n'
        '    - "idea": 1–3 sentences describing what to look for (conditions, patterns, logs)\n'
        '- "recommendations": list of objects for actionable response/hardening:\n'
        '    - "type": e.g. "Technical","Process","Awareness"\n'
        '    - "text": 1–3 sentences with concrete mitigation or response guidance\n'
        '- "tags": list of short strings (e.g. ["ransomware","windows","cloud","ddos","apt","phishing","infostealer"])\n'
        '- "source_analysis": object:\n'
        '    - "source_name": short name (e.g. "BleepingComputer","Vendor advisory","NCSC")\n'
        '    - "source_url": the URL you see below\n'
        '    - "trust_level": one of ["Low","Medium","High"] based on how reliable the source appears\n'
        '    - "reason": why this source is low/medium/high confidence\n'
        f"{profile_field_block}"
        "Guidelines:\n"
        "- Base everything only on the article text and general MITRE ATT&CK knowledge.\n"
        "- If the article does not clearly state an actor/country/vendor/IOC/CVE, omit it or set low confidence and explain; do NOT invent names, values, or vendors.\n"
        '- For MITRE, only provide an ID if the technique is clearly inferable from the described behavior. If unsure, set "id" to null or omit the technique.\n'
        "- For IOCs, ONLY extract values explicitly present in the text (domains, IPs, URLs, hashes, emails, filenames, registry keys, etc.). Do NOT fabricate or normalize beyond what is visible.\n"
        "- IOC extraction must include indicators listed in dedicated IOC/Indicators sections and tables when present. Preserve one-to-one mappings from indicator to its described role/details when the article provides them.\n"
        '- Do NOT treat generic service/platform domains (e.g. "docker.com","hub.docker.com","chatgpt.com") as IOCs unless the article explicitly states they are used as malicious infrastructure.\n'
        "- Empty lists for mitre_techniques, iocs, cves, detections, or recommendations are acceptable if the article does not provide that information. Do NOT guess just to fill fields.\n"
        "- Priority should reflect overall threat relevance and urgency based on impact, signs of active exploitation, availability of PoC/exploit, and breadth of exposure.\n"
        '- If the article is mainly a product feature update, minor bugfix, marketing, or high-level advice, set category accordingly (e.g. "Product/Feature Update" or "Opinion/Editorial") and keep priority.score low (e.g. <= 20).\n'
        "- Financial relevance is about banks, PSPs, card data, securities, trading platforms, insurance, and related financial infrastructure. Explain your reasoning.\n"
        f"{profile_guidance_block}"
        "- technical_analysis should clearly describe concrete attack/vulnerability mechanics at a conceptual technical level without reproducing raw commands or low-level exploit syntax.\n"
        "- When the source text names specific attacker utilities/tooling used in the intrusion chain (for example data exfiltration clients, anti-security tools, remote access tools, credential theft tools), include those exact tool names in technical_analysis.\n"
        "- Detections must be generalized and reusable across incidents: avoid article-specific names (company, campaign, product, actor, CVE ID, domain, hash, file name) in detection titles. Focus on behavioral patterns, telemetry, and log conditions.\n"
        "- Detections and recommendations should be concise but concrete enough to guide SOC and incident response teams.\n"
        "- Do NOT include any markdown, bullet points, or commentary outside the JSON object.\n\n"
        "Return ONLY the JSON object, no extra commentary.\n\n"
        f"Article metadata:\n- Title: {title}\n- URL: {source}\n- Timestamp: {ts}\n\n"
        f'Full raw text:\n"""{snippet}"""'
    )
    return prompt
