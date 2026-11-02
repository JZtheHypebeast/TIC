"""Group reports of the same event into one development.

News searches return the same event from many outlets under different headlines. Counted separately
they inflate every number the report gives ("5 Action Required" was one attack), and each copy gets
its own analysis from a single headline. Headlines are compared by their content words, with variant
forms folded together ("Venezuelan army" = "Venezuela military", "19 dead" = "kills 19").
"""

from __future__ import annotations

import re
import unicodedata
from typing import Callable, Iterable, TypeVar

from app.services.geofeed.region import locate

T = TypeVar("T")

_MIN_SHARED_WORDS = 3
_MIN_OVERLAP = 0.7
# Five shared content words are rarely a coincidence, so half the words is enough. "Hit in an attack in
# the Strait of Hormuz" shares four with the next attack there, which is why four are not enough alone.
_STRONG_SHARED_WORDS = 5
_MIN_STRONG_OVERLAP = 0.5
# Two countries in common pin an event down well enough for four shared words.
_PLACE_PAIR_SHARED_WORDS = 4
# Below this share, only a report that also names the same place and a number is the same event.
_MIN_OVERLAP_WITH_ANCHOR = 0.5

_STOPWORDS = frozenset(
    """
    a about above after again against all along also am an and another any are around as at be because been before being below between both but by can could did do does down during each
    few for from further had has have he her here hers him his how i if in into is it its just like may me more most my near new no nor not now of off on once one only or other our out over
    own said same says she should so some such than that the their them then there these they this those through to too under until up upon us very was we were what when where which while who
    whom why will with would you your amid among despite per via just still set seen say according official officials report reports reported least several many some source sources
    news latest update updates breaking live video watch read top el la los las de del
    """.split()
)
# Variant forms of the words headlines use for the same thing.
_SAME_WORD = {
    "venezuelan": "venezuela", "venezuelans": "venezuela", "colombian": "colombia", "colombians": "colombia", "salvadoran": "salvador", "salvadorean": "salvador", "haitian": "haiti",
    "haitians": "haiti", "cuban": "cuba", "cubans": "cuba", "aruban": "aruba", "curacaoan": "curacao", "guyanese": "guyana", "trinidadian": "trinidad", "american": "us", "amerikaanse": "us",
    "army": "military", "armed": "military", "militar": "military", "soldier": "troop", "soldiers": "troop", "troops": "troop", "personnel": "troop", "forces": "troop", "force": "troop", "infantry": "troop",
    "dead": "killed", "kills": "killed", "kill": "killed", "killing": "killed", "die": "killed", "dies": "killed", "death": "killed", "deaths": "killed", "leaves": "killed", "fatal": "killed",
    "bombing": "bomb", "bombings": "bomb", "bombed": "bomb", "bombs": "bomb", "explosion": "bomb", "blast": "bomb", "explosive": "bomb", "explosives": "bomb",
    "attacks": "attack", "attacked": "attack", "attacking": "attack", "assault": "attack", "strikes": "strike", "struck": "strike", "airstrike": "strike", "airstrikes": "strike",
    "sends": "deploy", "send": "deploy", "sent": "deploy", "sending": "deploy", "rushes": "deploy", "rush": "deploy", "deploys": "deploy", "deployed": "deploy", "deploying": "deploy", "deployment": "deploy",
    "dispatches": "deploy", "head": "deploy", "heads": "deploy", "flood": "deploy", "rebels": "rebel", "guerrillas": "rebel", "guerrilla": "rebel", "leftist": "rebel", "eln": "rebel", "farc": "rebel", "paramilitary": "rebel", "paramilitaries": "rebel", "camps": "camp",
    "ship": "vessel", "ships": "vessel", "vessels": "vessel", "boat": "vessel", "boats": "vessel", "tankers": "tanker", "seizes": "seize", "seized": "seize", "seizure": "seize",
    "sanctions": "sanction", "sanctioned": "sanction", "sanctioning": "sanction", "two": "2", "three": "3", "four": "4", "five": "5", "six": "6", "seven": "7", "eight": "8", "nine": "9", "ten": "10",
}
_SUFFIX_K = re.compile(r"^(\d+(?:\.\d+)?)k$")


def headline_words(headline: str) -> frozenset[str]:
    """The content words of a headline, in one spelling."""
    value = unicodedata.normalize("NFKD", headline).encode("ascii", "ignore").decode().lower().replace(",", "")
    words: set[str] = set()
    for raw in re.findall(r"[a-z0-9][a-z0-9.'-]*", value):
        word = raw.strip(".'-").removesuffix("'s")
        if len(word) < 2 and not word.isdigit():
            continue
        if word in _STOPWORDS:
            continue
        thousands = _SUFFIX_K.match(word)
        if thousands:
            word = str(int(float(thousands.group(1)) * 1000))
        word = _SAME_WORD.get(word, word)
        if word in _STOPWORDS:
            continue
        words.add(word)
    return frozenset(words)


def same_event(left: frozenset[str], right: frozenset[str], left_places: frozenset[str] = frozenset(), right_places: frozenset[str] = frozenset()) -> bool:
    """True when two headlines report one event: most of the shorter one's content words are in the other."""
    shared = left & right
    if len(shared) < _MIN_SHARED_WORDS or not left or not right:
        return False
    overlap = len(shared) / min(len(left), len(right))
    if overlap >= _MIN_OVERLAP or (len(shared) >= _STRONG_SHARED_WORDS and overlap >= _MIN_STRONG_OVERLAP):
        return True
    common_places = left_places & right_places
    if len(common_places) >= 2 and len(shared) >= _PLACE_PAIR_SHARED_WORDS:
        return True
    anchored = bool(common_places) and any(word.isdigit() for word in shared)
    return anchored and overlap >= _MIN_OVERLAP_WITH_ANCHOR


def places_of(headline: str) -> frozenset[str]:
    """Countries a headline names, which anchor weaker matches."""
    return frozenset(locate(headline).countries)


def group_stories(entries: Iterable[T], headline: Callable[[T], str]) -> list[list[T]]:
    """Reports grouped by event, keeping first-seen order; a report joins the first group it matches."""
    groups: list[list[T]] = []
    signatures: list[list[tuple[frozenset[str], frozenset[str]]]] = []
    for entry in entries:
        title = headline(entry)
        words, places = headline_words(title), places_of(title)
        for group, members in zip(groups, signatures):
            if any(same_event(words, other_words, places, other_places) for other_words, other_places in members):
                group.append(entry)
                members.append((words, places))
                break
        else:
            groups.append([entry])
            signatures.append([(words, places)])
    return groups
