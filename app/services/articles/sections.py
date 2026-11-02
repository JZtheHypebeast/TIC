"""Which part of an article a position falls in: its indicator section, its advice, or the story.

An indicator table means something different from a sentence in the story, and a hunting query or
a list of references should not be read as attacker behaviour. Cleaned articles keep one block
element per line, so headings can be told apart from prose by their shape.
"""

from __future__ import annotations

import re
from bisect import bisect_right

INDICATORS = "indicators"
ADVICE = "advice"
STORY = "story"

_MAX_HEADING_WORDS = 9
# A long sentence ends an indicator section: indicator tables are made of short lines.
_MAX_TABLE_LINE_WORDS = 40
# Advice comes after the story. The same words higher up are menus, tags and tables of contents
# ("Related Topics", "Microsoft Defender"), and treating them as advice would discard the story.
_ADVICE_STARTS_AFTER = 0.4
# A heading opens an indicator section only when indicators follow it, not in a table of contents.
_INDICATOR_LOOKAHEAD_LINES = 15
_INDICATOR_SHAPE = re.compile(r"\b[a-fA-F0-9]{32,128}\b|\b(?:\d{1,3}\.){3}\d{1,3}\b|https?://|\b[a-z0-9-]+\.[a-z]{2,}\b", re.IGNORECASE)

_PREFIX = r"(?:(?:table|figure|appendix|section|step)\s*\w*\s*[:.\-]?\s*|\d+(?:\.\d+)*\.?\s+)?"
_INDICATOR_HEADING = re.compile(
    rf"^{_PREFIX}(?:"
    r"(?:(?:selected|additional|related|known|observed|key|technical)\s+)?indicators?(?:\s+of\s+(?:compromise|attack))?(?:\s*\(?iocs?\)?)?"
    r"|iocs?(?:\s+list)?"
    r"|(?:network|host|file|file[- ]based|host[- ]based|network[- ]based|atomic)\s+(?:indicators?|iocs?|observables?)"
    r"|observables"
    r"|(?:malicious|attacker|threat[- ]actor|adversary)(?:[- ]controlled)?\s+(?:infrastructure|domains?|ips?|ip\s+addresses|urls?|files?|hashes)"
    r"|file\s+hash(?:es)?(?:\s*\(.{0,12}\))?"
    r"|(?:sha-?(?:1|256)|md5)(?:\s+hash(?:es)?)?"
    r"|(?:c2|c&c)\s+(?:servers?|domains?|infrastructure|endpoints?|urls?|addresses|ips?)"
    r"|domains?\s+and\s+ips?|ips?\s+and\s+domains?"
    r"|(?:malware\s+)?samples?\s+hash(?:es)?"
    r")\s*:?$",
    re.IGNORECASE,
)
# Headings that end an indicator section without being advice.
_NEUTRAL_HEADING = re.compile(
    rf"^{_PREFIX}(?:conclusions?|summary|final thoughts|wrapping up|takeaways?|key takeaways|acknowledge?ments?|disclosure timeline|timeline|"
    r"(?:mitre\s+)?att&ck(?:\s+\w+){0,4}|ttps?|tactics,?\s+techniques(?:,?\s+and\s+procedures)?|appendix(?:\s*[:\-]?\s*\S+){0,8})\s*:?$",
    re.IGNORECASE,
)
_ADVICE_HEADING = re.compile(
    rf"^{_PREFIX}(?:"
    r"mitigations?(?:\s+\w+){0,4}|remediation(?:\s+\w+){0,5}|recommendations?(?:\s+\w+){0,3}|recommended\s+\w+(?:\s+\w+){0,3}|temporary\s+mitigations?|"
    r"how\s+to\s+(?:protect|check|patch|fix|mitigate|stay|detect|defend|prevent|respond|hunt|update)(?:\s+\S+){0,8}|what\s+to\s+do(?:\s+\w+){0,3}|what\s+(?:you|organi[sz]ations|defenders)\s+(?:can|should)(?:\s+\w+){0,5}|"
    r"protect(?:ion|ing)?(?:\s+\w+){0,6}|use\s+advanced\s+protection(?:\s+\w+){0,4}|defen[cs]e\s+(?:recommendations?|guidance)|"
    # A bare "Detection" or "Sources" is usually a table column.
    r"detections?\s+\S+(?:\s+\S+){0,5}|\S+\s+detections?|microsoft\s+(?:defender|sentinel|security)(?:\s+\S+){0,5}|palo\s+alto\s+networks\s+protection(?:\s+\S+){0,4}|"
    r"(?:advanced\s+|threat[- ])?hunting(?:\s+\S+){0,4}|threat[- ]hunting(?:\s+\S+){0,4}|unit\s*42\s+managed(?:\s+\S+){0,4}|"
    r"references?|further\s+reading|additional\s+resources?|resources|learn\s+more(?:\s+\S+){0,3}|read\s+more|see\s+also|"
    r"related(?:\s+\S+){0,4}|more\s+from(?:\s+\S+){0,3}|about(?:\s+\S+){0,4}|about\s+the\s+author"
    r")\s*[:?]?$",
    re.IGNORECASE,
)


def map_sections(text: str) -> list[tuple[int, str]]:
    """(start offset, kind) of every section; kinds run until the next entry."""
    spans: list[tuple[int, str]] = [(0, STORY)]
    offset = 0
    current = STORY
    lines = text.split("\n")
    advice_from = int(len(text) * _ADVICE_STARTS_AFTER)
    for index, line in enumerate(lines):
        stripped = line.strip()
        next_kind = None
        if stripped:
            if _is_heading(stripped):
                if _INDICATOR_HEADING.match(stripped):
                    if _indicators_follow(lines, index):
                        next_kind = INDICATORS
                elif _ADVICE_HEADING.match(stripped):
                    if offset >= advice_from:
                        next_kind = ADVICE
                elif _NEUTRAL_HEADING.match(stripped):
                    next_kind = STORY
            if next_kind is None and current == INDICATORS and len(stripped.split()) > _MAX_TABLE_LINE_WORDS:
                next_kind = STORY
        if next_kind is not None and next_kind != current:
            spans.append((offset, next_kind))
            current = next_kind
        offset += len(line) + 1
    return spans


def section_at(spans: list[tuple[int, str]], position: int) -> str:
    """The kind of section that holds a character offset."""
    index = bisect_right([start for start, _kind in spans], position) - 1
    return spans[max(index, 0)][1]


def _indicators_follow(lines: list[str], index: int) -> bool:
    """True when the short lines after a heading hold something shaped like an indicator."""
    for line in lines[index + 1 : index + 1 + _INDICATOR_LOOKAHEAD_LINES]:
        if len(line.split()) > _MAX_TABLE_LINE_WORDS:
            return False
        if _INDICATOR_SHAPE.search(line):
            return True
    return False


def _is_heading(line: str) -> bool:
    return len(line) <= 90 and len(line.split()) <= _MAX_HEADING_WORDS and not line.endswith((".", ",", ";"))
