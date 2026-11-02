"""What a GeoFeed development means: war signals, aggressor and target, trend, and risk to the bank.

The LLM reads each item and proposes the analysis; everything it says is checked against the
item's own text before it is kept. War signals and trend need an evidence phrase that really is in
the text, aggressor and target must be named there, and countries must be mentioned. When the LLM
is unavailable the same fields come from keyword rules, so a run never loses its analysis.

The bank's exposure is deterministic: proximity to Aruba, hostile activity, the escalation trend
and the channels through which an event reaches a small, tourism-dependent island with a currency
pegged to the US dollar (fuel and import prices, sanctions, air travel, shipping, migration,
cyber retaliation and dollar funding).
"""

from __future__ import annotations

import re
import unicodedata
from collections import Counter
from datetime import datetime
from typing import Any, Iterable

from app.services.geofeed.region import TIERS, Location, canonical_country, locate

SIGNAL_TYPES = {
    "naval": "Naval deployment",
    "air": "Combat aircraft",
    "strike": "Strikes and attacks",
    "ground": "Ground forces",
    "blockade": "Blockade or seizure",
    "airspace": "Airspace restriction",
}
HOSTILE_SIGNALS = ("strike", "ground", "blockade")
TRENDS = ("Escalating", "Stable", "De-escalating")
RISK_LEVELS = ("Low", "Moderate", "Elevated", "High")
RELEVANCE_LEVELS = ("Low", "Medium", "High")
EVENTS = ("conflict", "military_activity", "military_exercise", "sanctions", "political", "economic", "crime", "disaster", "other")
NOT_SPECIFIED = "Not specified"

# Items without any of these words are not security or geopolitical news (tourism, sport, product
# launches) and are dropped before analysis.
_TOPIC = re.compile(
    r"\b(?:militar\w*|army|armies|navy|naval|marines?|troops?|soldiers?|infantry|armed forces|defen[cs]e|defensie|coast ?guard|kustwacht|"
    r"warships?|destroyers?|frigates?|carriers?|submarines?|fighter|jets?|bombers?|aircraft|drones?|missiles?|air ?strikes?|strikes?|"
    r"attack\w*|aanval\w*|war|wars|oorlog|conflict\w*|invasion|invade\w*|incursion\w*|mobili[sz]\w*|deploy\w*|blockade\w*|interdict\w*|"
    r"seiz\w*|sanction\w*|sancties|ofac|embargo\w*|tariffs?|ceasefire|truce|coup|unrest|protests?|riots?|gangs?|cartels?|smuggl\w*|"
    r"traffick\w*|narco\w*|drugs|migra\w*|refugees?|vluchteling\w*|asylum|border\w*|airspace|luchtruim|notam|no-fly|evacuat\w*|"
    r"emergency|terror\w*|hostages?|kidnap\w*|extradit\w*|oil|crude|fuel|refiner\w*|tankers?|shipping|ports?|pipelines?|lng|pdvsa|"
    r"elections?|opposition|regime|president|government|minister|cyber\w*|hack\w*|ransomware|security|veiligheid|threat\w*|tensions?|"
    r"escalat\w*|nuclear|weapons?|arms|intelligence|espionage|spy|spies)\b",
    re.IGNORECASE,
)

# Keyword rules, used when the LLM is unavailable. Forces count only next to a verb of movement or
# deployment ("deploys 450 troops", "carrier strike group enters"), so "special forces soldier
# pleads not guilty" or "historic aircraft carrier becomes a museum" is not a war signal.
_MOVEMENT = (
    r"(?:deploy\w*|dispatch\w*|send|sends|sending|sent|sail\w*|arriv\w*|head(?:s|ed|ing)|mov(?:e|es|ed|ing)|enter\w*|transit\w*|"
    r"reposition\w*|patrol\w*|mass(?:es|ed|ing)|surg(?:e|es|ed|ing)|station(?:s|ed|ing)|fl(?:y|ies|ew|own|ying)|scrambl\w*|"
    r"intercept\w*|cross(?:es|ed|ing)|mobili[sz]\w*|reinforc\w*|launch\w*|ingezet|gestuurd)"
)


def _forces_moving(nouns: str) -> re.Pattern[str]:
    gap = r"(?:\W+\w+){0,4}?\W+"
    return re.compile(rf"\b(?:{nouns})\b{gap}{_MOVEMENT}\b|\b{_MOVEMENT}{gap}(?:{nouns})\b", re.IGNORECASE)


_SIGNAL_RULES: dict[str, re.Pattern[str]] = {
    "naval": _forces_moving(
        r"aircraft carriers?|carrier strike groups?|amphibious (?:assault ships?|ready groups?|squadrons?)|warships?|destroyers?|frigates?|"
        r"guided-missile (?:destroyers?|cruisers?)|naval (?:task force|flotilla|armada|vessels?)|navy ships?|submarines?|oorlogsschip\w*|fregat\w*"
    ),
    "air": _forces_moving(
        r"fighter jets?|fighter (?:aircraft|planes?)|bombers?|warplanes?|military (?:aircraft|drones?)|reaper drones?|gevechtsvliegtuig\w*|"
        r"F-(?:35|16|15|18|22)s?|F/A-18s?|B-(?:52|1B?|2)s?|MQ-9s?|Su-(?:27|30|35)s?"
    ),
    "strike": re.compile(
        r"\b(?:air ?strikes?|missile (?:strikes?|attacks?)|drone (?:strikes?|attacks?)|boat strikes?|(?:military|army|naval|armed|rebel|guerrilla|militia|terrorist|bomb|explosives?) attacks?|"
        r"attack(?:s|ed)? (?:on|against) (?:an? |the )?(?:[\w-]+ ){0,3}(?:camps?|bases?|barracks|convoys?|patrols?|outposts?|vessels?|tankers?|ships?|refiner(?:y|ies)|pipelines?|platforms?)|"
        r"(?<!hunger )(?<!general )(?<!labor )strikes? (?:on|against) (?:an? |the )?(?:[\w-]+ ){0,3}(?:camps?|bases?|targets?|vessels?|tankers?|ships?|boats?|ports?|refiner(?:y|ies))|"
        r"attacks? (?:that|which) (?:killed|left)|hit [\w' -]{0,40} with (?:an? )?(?:missiles?|drones?|rockets?)|bomb(?:s|ing|ings|ed)|car bombs?|shell(?:ing|ed)|opened fire|ambush(?:ed)?|hit by (?:an? )?(?:projectile|missile|drone|rocket|shell|limpet)|limpet mines?|luchtaanval\w*)\b",
        re.IGNORECASE,
    ),
    "ground": re.compile(
        _forces_moving(r"troops|soldiers|infantry|ground forces|special forces|paratroopers|battalions?|brigades?|militias?|marines").pattern
        + r"|\b(?:invasion|invad(?:e|es|ed|ing)|incursions?)\b",
        re.IGNORECASE,
    ),
    "blockade": re.compile(r"\b(?:blockades?|naval interdiction|interdicted|seiz(?:ed|es|ing|ure) (?:of )?(?:an? |the )?(?:oil )?(?:tankers?|vessels?|ships?|cargo)|boarded)\b", re.IGNORECASE),
    "airspace": re.compile(r"\b(?:airspace (?:closure|closed|restrictions?)|closed (?:its |the )?airspace|no-fly zones?|notams?|luchtruim (?:gesloten|dicht))\b", re.IGNORECASE),
}
# A proposed signal's evidence must name the kind of activity: "being trucked" is not ground forces.
_SIGNAL_VOCABULARY: dict[str, re.Pattern[str]] = {
    "naval": re.compile(r"\b(?:navy|navies|naval|warships?|carriers?|destroyers?|frigates?|corvettes?|cruisers?|submarines?|fleets?|flotillas?|task force|coast ?guard|amphibious|patrol (?:boats?|ships?)|marines?|uss|hms|kustwacht|marine)\b", re.IGNORECASE),
    "air": re.compile(r"\b(?:jets?|fighters?|bombers?|aircraft|warplanes?|planes?|drones?|helicopters?|air force|air ?strikes?|sorties?|squadrons?|f-\d+|b-\d+|mq-\d+|su-\d+|uavs?)\b", re.IGNORECASE),
    "strike": re.compile(r"\b(?:strikes?|struck|attack\w*|missiles?|rockets?|bomb\w*|shell\w*|fired|fire on|opened fire|hit|hits|explosions?|blasts?|drones?|killed|shot|raids?|aanval\w*)\b", re.IGNORECASE),
    "ground": re.compile(r"\b(?:troops?|soldiers?|infantry|forces|marines?|army|armies|battalions?|brigades?|militias?|personnel|paratroopers?|special forces|ground|invasion|invad\w*|mobili[sz]\w*|incursions?|guerrillas?|militair\w*)\b", re.IGNORECASE),
    "blockade": re.compile(r"\b(?:blockad\w*|seiz\w*|interdict\w*|board\w*|detain\w*|captur\w*|quarantine|embargo|mines?|blocked)\b", re.IGNORECASE),
    "airspace": re.compile(r"\b(?:airspace|no-fly|notams?|flights?|airports?|luchtruim)\b", re.IGNORECASE),
}
# Reports about the past are not current war signals, however violent their words.
_HISTORICAL = re.compile(r"\b(?:wwii|ww2|world war|anniversary|decades? ago|years? ago|in 19\d\d|historic|museum|wreck|memorial|veterans?)\b", re.IGNORECASE)
# Troops moving is a build-up; only fighting makes it armed conflict, unless it happens next door to Aruba.
_FIGHTING = re.compile(r"\b(?:fight\w*|clash\w*|battl\w*|invad\w*|invasion|incursions?|attack\w*|assault\w*|killed|firefights?|offensive|raids?|ambush\w*|shots?|opened fire)\b", re.IGNORECASE)
# Forces leaving the region reduce the risk around Aruba, even though they read like a deployment.
_DEPARTURE = re.compile(
    r"\b(?:mov(?:e|es|ed|ing)|redeploy\w*|withdraw\w*|leav(?:e|es|ing)|depart\w*|pull(?:s|ed|ing)? out|shift(?:s|ed|ing)?)\b[^.]{0,70}\bfrom (?:the )?(?:caribbean|venezuela|aruba|cura[cç]ao|bonaire|colombia|puerto rico|southern command)\b",
    re.IGNORECASE,
)
NEIGHBOURHOOD_TIERS = 3  # Aruba, the Dutch Caribbean, Venezuela and Colombia
# Headlines that mention an attack without reporting one: court cases, debate and worries about the future.
_NOT_AN_ATTACK_REPORT = re.compile(r"\b(?:judges?|courts?|lawsuits?|sues?|hearings?|congress|senate|bills?|fears?|warns?|could|may|might|opinion|analysis|what we know)\b", re.IGNORECASE)
_EXERCISE = re.compile(r"\b(?:exercises?|drills?|training|wargames?|war games|manoeuvres|maneuvers|oefening\w*)\b", re.IGNORECASE)
_ESCALATION = re.compile(
    r"\b(?:escalat(?:e|es|ed|ing|ion)|intensif\w*|build-?up|mobili[sz]\w*|ultimatums?|retaliat\w*|threat(?:en|ens|ened|ening)|new sanctions|"
    r"tighten\w* sanctions|deploy(?:s|ed|ing|ment|ments)?|sends? (?:troops|warships|forces|jets)|surge\w*|tensions? (?:rise|rising|mount\w*|grow\w*)|"
    r"invasion|military intervention|strikes?|attack(?:s|ed)?|clash\w*|killed)\b",
    re.IGNORECASE,
)
_DEESCALATION = re.compile(
    r"\b(?:ceasefire|cease-fire|truce|peace (?:talks|deal|agreement|plan|process)|de-?escalat\w*|withdraw(?:s|n|al|ing)?|pull(?:s|ed|ing)? (?:back|out)|"
    r"eas(?:e|es|ed|ing) sanctions|lift(?:s|ed|ing)? sanctions|sanctions relief|licen[cs]es? authori[sz]\w*|talks|dialogue|negotiat\w*|"
    r"releas(?:e|ed|es) (?:of )?(?:prisoners|hostages|detainees)|agreement|returns? home|concludes? deployment)\b",
    re.IGNORECASE,
)


# Channels through which a development reaches the bank. `focus_only` channels need the event to be
# in the region; the others (oil prices, sanctions, dollar funding) travel from anywhere.
CHANNELS: tuple[dict[str, Any], ...] = (
    {
        "id": "regional_security",
        "label": "Regional security",
        "focus_only": True,
        "meaning": "Military activity this close to Aruba raises physical, operational and business-continuity risk for the bank and the island.",
        "pattern": None,  # set from war signals and conflict events
    },
    {
        "id": "energy",
        "label": "Fuel and import prices",
        "focus_only": False,
        "meaning": "Aruba imports its fuel and most of its goods, so oil price moves feed into local inflation, which the bank tracks for monetary policy.",
        "pattern": re.compile(r"\b(?:oil|crude|fuel|diesel|gasoline|petrol|refiner(?:y|ies)|lng|natural gas|barrels?|opec|pdvsa|brent|wti|energy prices)\b", re.IGNORECASE),
    },
    {
        "id": "sanctions",
        "label": "Sanctions and compliance",
        "focus_only": False,
        "meaning": "Sanctions changes, especially on Venezuela, change what supervised Aruban institutions may process, and the bank must check them against its own correspondent relationships.",
        "pattern": re.compile(r"\b(?:sanction\w*|sancties|ofac|embargo\w*|asset freezes?|general licen[cs]e|licen[cs]es? authori[sz]\w*|export controls?|(?:us|u\.s\.) treasury|treasury (?:department|secretary|sanctions)|designated (?:as|by))\b", re.IGNORECASE),
    },
    {
        "id": "tourism",
        "label": "Tourism and air travel",
        "focus_only": True,
        "meaning": "Flight disruption, airspace closures or travel warnings hit tourism, Aruba's main source of foreign exchange.",
        "pattern": re.compile(r"\b(?:airspace|luchtruim|notams?|no-fly|flights? (?:cancel\w*|suspend\w*|divert\w*|halt\w*|grounded)|airports? (?:closed|closure|shut)|travel (?:advisory|advisories|warning|warnings|ban)|cruises?|cruise (?:ships?|lines?)|cruiseschip\w*|touris\w*|toeris\w*|airlines? (?:suspend\w*|cancel\w*|halt\w*))\b", re.IGNORECASE),
    },
    {
        "id": "shipping",
        "label": "Shipping and supply",
        "focus_only": False,
        "meaning": "Disrupted shipping raises freight and insurance costs and can delay supplies to the island.",
        "pattern": re.compile(r"\b(?:shipping|ports?|freight|container ships?|tankers?|maritime traffic|shipping lanes|war risk|insurance premiums|blockades?|interdiction|strait of hormuz|panama canal|scheepvaart)\b", re.IGNORECASE),
    },
    {
        "id": "migration",
        "label": "Migration",
        "focus_only": True,
        "meaning": "Migration flows from the mainland put pressure on Aruba's public finances, services and labour market.",
        "pattern": re.compile(r"\b(?:migra(?:nt|nts|tion)|migranten|refugees?|vluchteling\w*|asylum|exodus|displaced|deport\w*)\b", re.IGNORECASE),
    },
    {
        "id": "cyber",
        "label": "Cyber retaliation",
        "focus_only": False,
        "meaning": "State conflicts are often accompanied by cyberattacks on financial institutions; raise monitoring of the bank's own systems.",
        "pattern": re.compile(r"\b(?:cyber ?attacks?|cyber\w*|hack(?:er|ers|ed|ing|s)?|ransomware|ddos|hacktivists?)\b", re.IGNORECASE),
    },
    {
        "id": "financial",
        "label": "Dollar funding and payments",
        "focus_only": False,
        "meaning": "The florin is pegged to the US dollar, so pressure on dollar funding, correspondent banking or payments reaches the bank's reserves directly.",
        "pattern": re.compile(r"\b(?:central banks?|(?<!west )banks?|banking|correspondent|payments?|swift|remittances?|dollar|federal reserve|interest rates?|capital flows|currenc(?:y|ies)|imf|credit rating|default\w*)\b", re.IGNORECASE),
    },
)
CHANNEL_LABELS = {channel["id"]: channel["label"] for channel in CHANNELS}
CHANNEL_MEANINGS = {channel["id"]: channel["meaning"] for channel in CHANNELS}


def is_on_topic(text: str) -> bool:
    """True when the text is about security, conflict, politics or the economy at all."""
    return bool(_TOPIC.search(text))


def split_publisher(title: str, summary: str = "") -> tuple[str, str, str]:
    """(headline, summary, publisher) without the outlet name news aggregators append to both.

    Google News titles end in " - Publisher" and their summary repeats the headline followed by
    the publisher. Left in, "Amigoe Aruba" places a Curaçao story on Aruba. Publisher names can
    contain " - " themselves ("ABC News - Breaking News, Latest News and Videos"), so the split is
    at the first separator that leaves a real headline.
    """
    title, summary = " ".join(str(title or "").split()), " ".join(str(summary or "").split())
    position = title.find(" - ")
    while position != -1 and position < 20:
        position = title.find(" - ", position + 3)
    if position == -1 or len(title) - position - 3 > 90:
        return title, summary, ""
    head, publisher = title[:position].strip(), title[position + 3 :].strip()
    if summary.endswith(publisher):
        summary = summary[: -len(publisher)].strip()
    if summary.rstrip(" .") in {head.rstrip(" ."), ""}:
        summary = ""
    return head, summary, publisher.split(" - ")[0].strip()


def display_title(item: dict[str, Any]) -> str:
    """The headline without the publisher Google News appends (new items store the publisher separately)."""
    title = " ".join(str(item.get("title") or "").split()) or "Untitled"
    if "publisher" in item:
        return split_publisher(title)[0] if item["publisher"] else title
    return split_publisher(title)[0] if "news.google." in str(item.get("url") or "") else title


def headline_key(title: str) -> str:
    """Normalized headline for de-duplication, without the publisher suffix."""
    value = unicodedata.normalize("NFKD", split_publisher(title)[0]).encode("ascii", "ignore").decode().lower()
    return " ".join(re.sub(r"[^a-z0-9]+", " ", value).split())


def analyze(title: str, text: str, llm: dict[str, Any] | None, *, headlines: Iterable[str] = ()) -> dict[str, Any]:
    """Grounded analysis of one item from its text and (optionally) the LLM's proposal.

    `headlines` are other outlets' headlines for the same story; `text` should already include them.
    """
    full = f"{title}\n{text}".strip()
    location = locate(full)
    proposal = llm if isinstance(llm, dict) else None
    # Only the report's own words make something an exercise: the model also labels real troop moves that way.
    exercise = bool(_EXERCISE.search(full))
    if proposal:
        proposed_event = str(proposal.get("event") or "").strip().lower()
        # A signal the model attaches to what it calls economic, political or other news contradicts itself.
        military = proposed_event in {"", "conflict", "military_activity", "military_exercise"}
        signals = _verified_signals(proposal.get("war_signals"), full) if military else []
        # The model files bomb attacks under "disaster", and a missed attack is the worst error here, so a
        # headline naming an attack counts whatever it says. Other signal types are too easy to misread.
        signals = _with_headline_attacks(signals, [title, *headlines])
    else:
        signals = _keyword_signals(full)
    # Only forces leaving count: tankers moving from Venezuela to a new trade route are not a de-escalation.
    departing = bool(signals and _DEPARTURE.search(full))
    trend, trend_evidence = _trend(proposal, full)
    if departing:
        trend, trend_evidence = "De-escalating", _DEPARTURE.search(full).group(0)
    aggressor = _named_in(proposal.get("aggressor") if proposal else "", full)
    target = _named_in(proposal.get("target") if proposal else "", full)
    if aggressor != NOT_SPECIFIED and aggressor.lower() == target.lower():
        target = NOT_SPECIFIED
    event = str(proposal.get("event") or "").strip().lower() if proposal else ""
    event = event if event in EVENTS else ("military_exercise" if exercise and signals else "")
    event = _corrected_event(event, signals, exercise)
    risk = _risk(signals, exercise, trend, full, proposal, location, departing)
    channels = _channels(full, location, signals, event)
    relevance = _relevance(location, signals, exercise, channels, risk, trend)
    summary = _grounded(_clean(proposal.get("summary")), full) if proposal else ""
    return {
        "summary": summary if summary and summary != NOT_SPECIFIED else "",
        "region": location.as_dict(),
        "countries": list(location.countries),
        "aggressor": aggressor,
        "target": target,
        "event": event or "other",
        "war_signals": signals,
        "military_exercise": exercise and bool(signals or event == "military_exercise"),
        "trend": trend,
        "trend_evidence": trend_evidence,
        "risk_level": risk,
        "cba": {"level": relevance[0], "score": relevance[1], "channels": [{"id": cid, "label": CHANNEL_LABELS[cid]} for cid in channels]},
        "analysis_source": "llm" if proposal else "keywords",
    }


def backfill(item: dict[str, Any]) -> dict[str, Any]:
    """An item from a run made before this analysis existed, analysed now from its stored text by keyword rules."""
    if isinstance(item.get("region"), dict):
        return item
    llm = item.get("llm") if isinstance(item.get("llm"), dict) else {}
    title, summary = display_title(item), str(item.get("summary") or "")
    if "news.google." in str(item.get("url") or ""):
        summary = split_publisher(str(item.get("title") or ""), summary)[1]
    return {**item, **analyze(title, summary, None), "summary": str(llm.get("summary") or summary or title)}


def decision(relevance: str, risk: str) -> str:
    """What the bank should do: act on serious events that reach it, prepare for likely ones, else monitor."""
    severe = risk in {"High", "Elevated"}
    if relevance == "High" and severe:
        return "Action Required"
    if relevance == "High" or (relevance == "Medium" and severe):
        return "Prepare"
    return "Monitor"


def is_relevant(item: dict[str, Any]) -> bool:
    """Worth a reader's time: war signals or a channel to the bank, or a real event in the focus region."""
    region = item.get("region") if isinstance(item.get("region"), dict) else {}
    cba = item.get("cba") if isinstance(item.get("cba"), dict) else {}
    if item.get("war_signals") or cba.get("channels"):
        return True
    eventful = item.get("event") not in {None, "", "other"} or item.get("risk_level") not in {None, "", "Low"} or item.get("trend") not in {None, "", "Stable"}
    return bool(region.get("in_focus")) and eventful


def sort_key(item: dict[str, Any]) -> tuple:
    """Closest to Aruba first, then by relevance to the bank, severity and recency."""
    region = item.get("region") if isinstance(item.get("region"), dict) else {}
    cba = item.get("cba") if isinstance(item.get("cba"), dict) else {}
    risk = str(item.get("risk_level") or "Low")
    return (
        int(region.get("tier", len(TIERS) - 1)),
        -float(cba.get("score") or 0),
        -(RISK_LEVELS.index(risk) if risk in RISK_LEVELS else 0),
        -_timestamp(item.get("published")),
    )


def assess(items: list[dict[str, Any]]) -> dict[str, Any]:
    """Region-wide picture across a run's items: trend, war signals, countries and channels."""
    analysed = [item for item in items if isinstance(item, dict) and isinstance(item.get("region"), dict)]
    focus = [item for item in analysed if item["region"].get("in_focus")]
    trends = Counter(str(item.get("trend") or "Stable") for item in focus)
    escalating, de_escalating = trends.get("Escalating", 0), trends.get("De-escalating", 0)
    net, margin = escalating - de_escalating, max(2.0, 0.15 * len(focus))
    overall = "Escalating" if escalating >= 2 and net >= margin else "De-escalating" if de_escalating >= 2 and -net >= margin else "Stable"

    signal_rows = []
    for signal_type, label in SIGNAL_TYPES.items():
        carrying = [item for item in analysed if any(signal.get("type") == signal_type for signal in item.get("war_signals") or [])]
        signal_rows.append(
            {
                "type": signal_type,
                "label": label,
                "focus": sum(1 for item in carrying if item["region"].get("in_focus")),
                "world": sum(1 for item in carrying if not item["region"].get("in_focus")),
                "exercises": sum(1 for item in carrying if item.get("military_exercise")),
                "examples": [_reference(item) for item in sorted(carrying, key=sort_key)[:2]],
            }
        )

    countries: Counter[str] = Counter()
    for item in analysed:
        countries.update(set(item.get("countries") or []))
    channel_rows = []
    for channel in CHANNELS:
        carrying = [item for item in analysed if any(row.get("id") == channel["id"] for row in (item.get("cba") or {}).get("channels") or [])]
        if carrying:
            carrying.sort(key=sort_key)
            channel_rows.append(
                {
                    "id": channel["id"],
                    "label": channel["label"],
                    "meaning": channel["meaning"],
                    "items": len(carrying),
                    "focus_items": sum(1 for item in carrying if item["region"].get("in_focus")),
                    "lead": _reference(carrying[0]),
                }
            )
    channel_rows.sort(key=lambda row: (-row["focus_items"], -row["items"]))
    relevance = Counter(str((item.get("cba") or {}).get("level") or "Low") for item in analysed)
    posture, posture_reason = _posture(focus)
    return {
        "items": len(analysed),
        "focus_items": len(focus),
        "by_tier": [{"tier": tier, "name": name, "items": sum(1 for item in analysed if item["region"].get("tier") == tier)} for tier, name in enumerate(TIERS)],
        "trend": {"overall": overall, "escalating": escalating, "stable": trends.get("Stable", 0), "de_escalating": de_escalating},
        "war_signals": signal_rows,
        "war_signal_items": sum(1 for item in analysed if item.get("war_signals")),
        "war_signal_focus_items": sum(1 for item in focus if item.get("war_signals")),
        "active_focus_items": sum(1 for item in focus if _active_signals(item)),
        "countries": [{"name": name, "items": count} for name, count in countries.most_common(10)],
        "channels": channel_rows,
        "relevance": {level: relevance.get(level, 0) for level in reversed(RELEVANCE_LEVELS)},
        "posture": posture,
        "posture_reason": POSTURE_REASONS[posture_reason],
    }


# -- checks on the LLM's proposal ---------------------------------------------------------------


def _normalize(text: str) -> str:
    value = unicodedata.normalize("NFKC", str(text or "")).lower()
    value = re.sub(r"[‘’‚‛′`´]", "'", value)
    value = re.sub(r"[“”„‟″]", '"', value)
    value = re.sub(r"[‐-―−]", "-", value)
    return " ".join(value.split())


def _in_text(phrase: str, text: str) -> bool:
    """True when the phrase is in the text, or nearly all of its content words are."""
    needle = _normalize(phrase).strip(" .,;:'\"()[]")
    if len(needle) < 3:
        return False
    haystack = _normalize(text)
    if needle in haystack:
        return True
    words = [word for word in re.findall(r"[a-z0-9][a-z0-9'-]*", needle) if len(word) >= 4]
    if len(words) < 2:
        return False
    present = set(re.findall(r"[a-z0-9][a-z0-9'-]*", haystack))
    return sum(word in present for word in words) / len(words) >= 0.75


def _verified_signals(raw: Any, text: str) -> list[dict[str, str]]:
    signals: list[dict[str, str]] = []
    seen: set[str] = set()
    for entry in raw if isinstance(raw, list) else []:
        if not isinstance(entry, dict):
            continue
        signal_type = str(entry.get("type") or "").strip().lower()
        evidence = _clean(entry.get("evidence"))
        if signal_type not in SIGNAL_TYPES or signal_type in seen or not _in_text(evidence, text) or not _SIGNAL_VOCABULARY[signal_type].search(evidence):
            continue
        seen.add(signal_type)
        signals.append({"type": signal_type, "label": SIGNAL_TYPES[signal_type], "evidence": evidence})
    return _ordered(signals)


def _keyword_signals(text: str) -> list[dict[str, str]]:
    # Sentence by sentence, so a verb in one sentence never pairs with forces in the next ("U.S." stays whole).
    sentences = re.split(r"(?<=[a-z0-9)\"'][.!?])\s+|\n+", text)
    signals = []
    for signal_type, pattern in _SIGNAL_RULES.items():
        match = next((found for sentence in sentences if (found := pattern.search(sentence))), None)
        if match:
            signals.append({"type": signal_type, "label": SIGNAL_TYPES[signal_type], "evidence": match.group(0)})
    return _ordered(signals)


def _with_headline_attacks(signals: list[dict[str, str]], headlines: list[str]) -> list[dict[str, str]]:
    """Verified LLM signals, plus a strike when a current headline names an attack the model did not list."""
    if any(signal["type"] == "strike" for signal in signals):
        return signals
    for headline in headlines:
        match = _SIGNAL_RULES["strike"].search(headline)
        if match and not _HISTORICAL.search(headline) and not _NOT_AN_ATTACK_REPORT.search(headline):
            return _ordered([*signals, {"type": "strike", "label": SIGNAL_TYPES["strike"], "evidence": match.group(0)}])
    return signals


def _corrected_event(event: str, signals: list[dict[str, str]], exercise: bool) -> str:
    """Where the checked evidence contradicts the model's label, the evidence decides."""
    military = {"conflict", "military_activity", "military_exercise"}
    if event == "military_exercise" and not exercise:
        event = "military_activity" if signals else "other"
    if signals and event not in military:
        return "military_exercise" if exercise else "conflict" if {signal["type"] for signal in signals} & set(HOSTILE_SIGNALS) else "military_activity"
    return event


def _ordered(signals: list[dict[str, str]]) -> list[dict[str, str]]:
    order = list(SIGNAL_TYPES)
    return sorted(signals, key=lambda signal: order.index(signal["type"]))


def _trend(proposal: dict[str, Any] | None, text: str) -> tuple[str, str]:
    """The LLM's trend when it is Stable or backed by a phrase in the text or by cue words; else cue words decide."""
    escalation = _ESCALATION.findall(text)
    de_escalation = _DEESCALATION.findall(text)
    cued = "Escalating" if len(escalation) > len(de_escalation) else "De-escalating" if len(de_escalation) > len(escalation) else "Stable"
    if proposal:
        proposed = str(proposal.get("trend") or "").strip().title().replace("De-Escalating", "De-escalating")
        evidence = _clean(proposal.get("trend_evidence"))
        if proposed in TRENDS:
            if proposed != "Stable" and evidence and _in_text(evidence, text):
                return proposed, evidence
            if proposed == "Stable" or proposed == cued:
                return proposed, ""
    cue = (escalation if cued == "Escalating" else de_escalation if cued == "De-escalating" else [])
    return cued, cue[0] if cue else ""


_GENERIC_WORDS = {"the", "and", "for", "its", "forces", "force", "government", "military", "officials", "authorities", "state", "states", "group", "groups", "unknown", "specified", "not", "applicable"}


_SENTENCE_STARTERS = {"the", "this", "that", "these", "those", "a", "an", "it", "its", "in", "on", "at", "as", "according", "however", "after", "before", "while", "their", "they", "he", "she", "there", "not", "officials"}


def _grounded(summary: str, text: str) -> str:
    """The summary's sentences whose names and numbers all appear in the text; the model sometimes adds history."""
    if not summary or summary == NOT_SPECIFIED:
        return ""
    haystack = _normalize(text)
    kept = []
    for sentence in re.split(r"(?<=[.!?])\s+", summary):
        names = [re.sub(r"'s$", "", word) for word in re.findall(r"\b[A-Z][\w'-]{2,}", _normalize_quotes(sentence)) if word.lower() not in _SENTENCE_STARTERS]
        numbers = [number.rstrip(".,") for number in re.findall(r"\d[\d,.]*", sentence)]
        if all(name.lower() in haystack for name in names) and all(number in haystack for number in numbers):
            kept.append(sentence)
    return " ".join(kept)


def _normalize_quotes(text: str) -> str:
    return re.sub(r"[‘’‚‛′`´]", "'", text)


def _named_in(value: Any, text: str) -> str:
    """Keep an aggressor or target only when the text names it."""
    name = _clean(value)
    if not name or name.lower() in {"not specified", "not applicable", "none", "n/a", "unknown"}:
        return NOT_SPECIFIED
    if canonical_country(name) and canonical_country(name) in locate(text).countries:
        return name
    haystack = _normalize(text)
    words = [word for word in re.findall(r"[a-z0-9][a-z0-9'.-]*", _normalize(name)) if len(word) >= 3 and word not in _GENERIC_WORDS]
    return name if words and any(re.search(rf"(?<![a-z0-9]){re.escape(word)}", haystack) for word in words) else NOT_SPECIFIED


# -- deterministic judgements -------------------------------------------------------------------


def _active_signals(item: dict[str, Any]) -> bool:
    """War signals from real operations rather than exercises."""
    return bool(item.get("war_signals")) and not item.get("military_exercise")


def _risk(signals: list[dict[str, str]], exercise: bool, trend: str, text: str, proposal: dict[str, Any] | None, location: Location, departing: bool = False) -> str:
    """Severity of the event itself; without checked signals the LLM may rate it one step higher."""
    types = {signal["type"] for signal in signals}
    hostile = types & {"strike", "blockade"} or ("ground" in types and (location.tier < NEIGHBOURHOOD_TIERS or _FIGHTING.search(text)))
    if departing and types and not hostile:
        return "Moderate"
    if hostile and not exercise:
        level = "High"
    elif types and not exercise:
        level = "Elevated"
    elif types or re.search(r"\bsanction\w*|ultimatum|coup|unrest|protests?|riots?|gangs?\b", text, re.IGNORECASE) or trend == "Escalating":
        level = "Moderate"
    else:
        level = "Low"
    proposed = str((proposal or {}).get("risk_level") or "").strip().title()
    if not types and proposed in RISK_LEVELS and RISK_LEVELS.index(proposed) > RISK_LEVELS.index(level):
        # One step above the evidence at most: the model tends to inflate headlines.
        level = RISK_LEVELS[min(RISK_LEVELS.index(level) + 1, RISK_LEVELS.index(proposed))]
    return level


def _channels(text: str, location: Location, signals: list[dict[str, str]], event: str) -> list[str]:
    found = []
    for channel in CHANNELS:
        if channel["focus_only"] and not location.in_focus:
            continue
        if channel["id"] == "regional_security":
            if signals or event in {"conflict", "military_activity", "military_exercise"}:
                found.append(channel["id"])
        elif channel["pattern"].search(text):
            found.append(channel["id"])
    return found


def _relevance(location: Location, signals: list[dict[str, str]], exercise: bool, channels: list[str], risk: str, trend: str) -> tuple[str, float]:
    """High, Medium or Low relevance to the bank, with the score behind it (for ordering)."""
    score = (3.0, 2.5, 1.5, 1.0, 0.0)[location.tier]
    if signals:
        # Force used next door to Aruba reaches the bank directly; further away it takes a channel to do so.
        active = 2.0 if location.tier < NEIGHBOURHOOD_TIERS else 1.0
        score += (0.5 if exercise else active) if location.in_focus else (0.0 if exercise else 0.5)
    score += min(1.5, 0.5 * len([channel for channel in channels if channel != "regional_security"]))
    score += {"High": 1.0, "Elevated": 0.75, "Moderate": 0.5}.get(risk, 0.0)
    if trend == "Escalating" and location.in_focus:
        score += 1.0 if location.tier < NEIGHBOURHOOD_TIERS else 0.25
    level = "High" if score >= 3.5 else "Medium" if score >= 2.0 else "Low"
    # Being on Aruba is not enough: a medical evacuation or a legal-aid story is no threat to the bank.
    if level == "High" and risk == "Low" and not signals and trend != "Escalating":
        level = "Medium"
    return level, round(score, 2)


# Why the regional posture is what it is, in the words the reports use.
POSTURE_REASONS = {
    "neighbourhood_conflict": "armed activity is reported in Aruba's immediate neighbourhood (the Dutch Caribbean, Venezuela or Colombia).",
    "regional_conflict": "armed activity is reported in more than one place in the wider Caribbean.",
    "military_activity": "military activity or credible escalation is reported in the region, without armed conflict in Aruba's immediate neighbourhood.",
    "tension": "there is political or economic tension in the region, without military escalation that affects Aruba.",
    "quiet": "no significant security developments were reported in the region.",
}


def _posture(focus: list[dict[str, Any]]) -> tuple[str, str]:
    """Regional risk posture, the worst credible situation in the focus region, and the reason for it."""
    near = [item for item in focus if int(item["region"].get("tier", 4)) <= 2]
    if any(item.get("risk_level") == "High" for item in near):
        return "High", "neighbourhood_conflict"
    if sum(1 for item in focus if item.get("risk_level") == "High") >= 2:
        return "High", "regional_conflict"
    if any(item.get("risk_level") in {"High", "Elevated"} for item in focus) or any(_active_signals(item) for item in near):
        return "Elevated", "military_activity"
    if any(item.get("risk_level") == "Moderate" for item in focus):
        return "Moderate", "tension"
    return "Low", "quiet"


def _reference(item: dict[str, Any]) -> dict[str, str]:
    return {"title": display_title(item), "url": str(item.get("url") or "")}


def _clean(value: Any) -> str:
    return " ".join(str(value or "").split()).strip()


def _timestamp(value: Any) -> float:
    try:
        return datetime.fromisoformat(str(value).replace("Z", "+00:00")).timestamp()
    except (TypeError, ValueError):
        return 0.0

