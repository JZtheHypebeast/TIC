"""Where a GeoFeed development happens, ranked by how close it is to Aruba.

GeoFeed exists to tell Centrale Bank van Aruba what is happening around the island, so every
item gets a proximity tier from the places its text names:

    0 Aruba  ·  1 Dutch Caribbean  ·  2 Venezuela & Colombia (the mainland 29 km away)
    3 Wider Caribbean (islands, the Caribbean Sea and the Caribbean coast of South and
      Central America)  ·  4 Rest of world

Tiers 0-3 are the focus region. Countries are also extracted for the "countries involved" field,
from names, demonyms, capitals and unambiguous institutions (Pentagon, Kremlin, PDVSA).
"""

from __future__ import annotations

import re
from dataclasses import dataclass

TIERS = ("Aruba", "Dutch Caribbean", "Venezuela & Colombia", "Wider Caribbean", "Rest of world")
FOCUS_TIERS = 4  # tiers below this are the focus region

# HPE sells networking gear under the Aruba brand; those mentions are not the island.
_HPE_ARUBA = re.compile(
    r"\bhpe\s+aruba\b|\barubaos\b|\baruba\s+(?:networking|networks|central|instant|clearpass|aos|os|switch(?:es)?|"
    r"access\s+points?|edgeconnect|orchestrator|fabric|mobility|controllers?|ap|sd-wan)\b",
    re.IGNORECASE,
)

# (place, tier, country it belongs to or "" for a region, aliases). Aliases are case-insensitive
# regular expressions matched on word boundaries; entries starting with "(?-i)" are case-sensitive.
_PLACES: tuple[tuple[str, int, str, tuple[str, ...]], ...] = (
    ("Aruba", 0, "Aruba", ("aruba", "aruban", "arubans", "arubaanse", "arubaan")),
    ("Curaçao", 1, "Curaçao", ("curaçao", "curacao", "curaçaose", "curacaose", "curaçaoënaars", "willemstad")),
    ("Bonaire", 1, "Bonaire", ("bonaire", "bonairiaanse", "kralendijk")),
    ("Sint Maarten", 1, "Sint Maarten", ("sint maarten", r"st\.? maarten", "philipsburg")),
    ("Sint Eustatius", 1, "Sint Eustatius", ("sint eustatius", r"st\.? eustatius", "statia")),
    ("Saba", 1, "Saba", ("(?-i)Saba",)),
    ("Dutch Caribbean", 1, "", ("dutch caribbean", "caribbean netherlands", "caribisch nederland", "abc islands", "abc-eilanden", "caribisch deel van het koninkrijk", "caribisch koninkrijk", "caribbean part of the kingdom", "koninkrijkseilanden")),
    ("Venezuela", 2, "Venezuela", ("venezuela", "venezuelan", "venezuelans", "venezolaanse", "venezolaans", "venezolanen", "caracas", "maracaibo", "paraguaná", "paraguana", "punto fijo", "pdvsa", "gulf of venezuela", "maduro", "chavista", "chavistas", "apure", "zulia", "táchira", "tachira", "falcón state", "delcy rodríguez", "delcy rodriguez", "tren de aragua")),
    ("Colombia", 2, "Colombia", ("colombia", "colombian", "colombians", "colombiaanse", "bogotá", "bogota", "la guajira", "barranquilla", "santa marta", "(?-i)ELN", "(?-i)FARC", "clan del golfo", "catatumbo", "arauca", "medellín", "medellin")),
    ("Cuba", 3, "Cuba", ("cuba", "cuban", "cubans", "havana")),
    ("Haiti", 3, "Haiti", ("haiti", "haitian", "haitians", "port-au-prince", "viv ansanm")),
    ("Dominican Republic", 3, "Dominican Republic", ("dominican republic", "santo domingo")),
    ("Jamaica", 3, "Jamaica", ("jamaica", "jamaican", "jamaicans")),
    ("Puerto Rico", 3, "Puerto Rico", ("puerto rico", "puerto rican")),
    ("Trinidad and Tobago", 3, "Trinidad and Tobago", ("trinidad and tobago", "trinidad", "tobago", "port of spain")),
    ("Barbados", 3, "Barbados", ("barbados", "barbadian")),
    ("Bahamas", 3, "Bahamas", ("bahamas", "bahamian")),
    ("Grenada", 3, "Grenada", ("grenada",)),
    ("Saint Lucia", 3, "Saint Lucia", (r"saint lucia", r"st\.? lucia")),
    ("Saint Vincent and the Grenadines", 3, "Saint Vincent and the Grenadines", (r"saint vincent", r"st\.? vincent", "grenadines")),
    ("Antigua and Barbuda", 3, "Antigua and Barbuda", ("antigua", "barbuda")),
    ("Dominica", 3, "Dominica", ("dominica",)),
    ("Saint Kitts and Nevis", 3, "Saint Kitts and Nevis", (r"saint kitts", r"st\.? kitts", "nevis")),
    ("Turks and Caicos", 3, "Turks and Caicos", ("turks and caicos",)),
    ("Cayman Islands", 3, "Cayman Islands", ("cayman islands", "caymans")),
    ("Virgin Islands", 3, "Virgin Islands", ("virgin islands",)),
    ("Guadeloupe", 3, "Guadeloupe", ("guadeloupe",)),
    ("Martinique", 3, "Martinique", ("martinique",)),
    ("Montserrat", 3, "Montserrat", ("montserrat",)),
    ("Anguilla", 3, "Anguilla", ("anguilla",)),
    ("Guyana", 3, "Guyana", ("guyana", "guyanese", "essequibo", "esequibo", "stabroek")),
    ("Suriname", 3, "Suriname", ("suriname", "surinamese", "surinaamse", "paramaribo")),
    ("French Guiana", 3, "French Guiana", ("french guiana",)),
    ("Belize", 3, "Belize", ("belize", "belizean")),
    ("Panama", 3, "Panama", ("panama", "panamanian")),
    ("Caribbean", 3, "", ("caribbean", "caribbean sea", "caribisch", "caribisch gebied", "caribe", "west indies", "antilles", "caricom")),
)

# Countries outside the focus region, for "countries involved".
_WORLD: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("United States", ("(?-i)US", "(?-i)U\\.S\\.?", "(?-i)USA", "united states", "u\\.s\\.a\\.", "american forces", "pentagon", "white house", "washington", "southcom", "southern command", "us navy", "us military", "amerikaanse", "verenigde staten")),
    ("Netherlands", ("netherlands", "the hague", "den haag", "nederland", "nederlandse", "defensie")),
    ("Mexico", ("mexico", "mexican")),
    ("Brazil", ("brazil", "brazilian")),
    ("Ecuador", ("ecuador", "ecuadorian")),
    ("Peru", ("peru", "peruvian")),
    ("Argentina", ("argentina", "argentine")),
    ("Chile", ("chile", "chilean")),
    ("Nicaragua", ("nicaragua", "nicaraguan")),
    ("Honduras", ("honduras", "honduran")),
    ("Guatemala", ("guatemala", "guatemalan")),
    ("El Salvador", ("el salvador", "salvadoran", "salvadorean", "bukele")),
    ("Costa Rica", ("costa rica", "costa rican")),
    ("Canada", ("canada", "canadian")),
    ("United Kingdom", ("united kingdom", "(?-i)UK", "(?-i)U\\.K\\.", "britain", "british", "royal navy")),
    ("France", ("france", "french government", "french navy", "élysée")),
    ("Spain", ("spain", "madrid")),
    ("Germany", ("germany", "german")),
    ("Italy", ("italy", "italian")),
    ("Poland", ("poland",)),
    ("Greece", ("greece", "greek")),
    ("Sweden", ("sweden", "swedish")),
    ("Finland", ("finland", "finnish")),
    ("Denmark", ("denmark", "danish")),
    ("Bulgaria", ("bulgaria", "bulgarian")),
    ("Norway", ("norway", "norwegian")),
    ("Russia", ("russia", "russian", "russians", "kremlin", "moscow", "putin")),
    ("Ukraine", ("ukraine", "ukrainian", "ukrainians", "kyiv", "kiev", "zelensky", "zelenskyy")),
    ("Belarus", ("belarus", "belarusian")),
    ("Turkey", ("turkey", "türkiye", "turkish", "ankara")),
    ("Israel", ("israel", "israeli", "israelis", "idf", "netanyahu")),
    ("Palestine", ("palestine", "palestinian", "palestinians", "gaza", "hamas", "west bank")),
    ("Lebanon", ("lebanon", "lebanese", "hezbollah", "beirut")),
    ("Syria", ("syria", "syrian", "damascus")),
    ("Iraq", ("iraq", "iraqi", "baghdad")),
    ("Iran", ("iran", "iranian", "iranians", "tehran", "irgc")),
    ("Saudi Arabia", ("saudi arabia", "saudi", "saudis", "riyadh", "ras tanura", "aramco")),
    ("Yemen", ("yemen", "yemeni", "houthi", "houthis")),
    ("United Arab Emirates", ("united arab emirates", "(?-i)UAE", "emirati", "abu dhabi", "dubai")),
    ("Qatar", ("qatar", "qatari", "doha")),
    ("Oman", ("oman", "omani")),
    ("Egypt", ("egypt", "egyptian", "cairo")),
    ("Afghanistan", ("afghanistan", "afghan", "taliban")),
    ("Pakistan", ("pakistan", "pakistani")),
    ("India", ("india", "indian government", "indian navy", "new delhi")),
    ("China", ("china", "chinese", "beijing", "(?-i)PLA")),
    ("Taiwan", ("taiwan", "taiwanese", "taipei")),
    ("North Korea", ("north korea", "north korean", "pyongyang", "dprk")),
    ("South Korea", ("south korea", "south korean", "seoul")),
    ("Japan", ("japan", "japanese", "tokyo")),
    ("Philippines", ("philippines", "philippine", "filipino", "manila")),
    ("Australia", ("australia", "australian", "canberra")),
    ("Niger", ("(?-i)Niger",)),
    ("Nigeria", ("nigeria", "nigerian")),
    ("Kenya", ("kenya", "kenyan")),
    ("Somalia", ("somalia", "somali")),
    ("Sudan", ("sudan", "sudanese")),
    ("Ethiopia", ("ethiopia", "ethiopian")),
    ("Libya", ("libya", "libyan")),
    ("Morocco", ("morocco", "moroccan")),
    ("Rwanda", ("rwanda", "rwandan", "kagame")),
    ("DR Congo", ("dr congo", "democratic republic of the congo", "drc", "kinshasa")),
    ("Algeria", ("algeria", "algerian")),
)


def _compile(alias: str) -> re.Pattern[str]:
    flags = 0 if alias.startswith("(?-i)") else re.IGNORECASE
    body = alias.removeprefix("(?-i)")
    return re.compile(rf"(?<![\w.]){body}(?!\w)", flags)


_PLACE_PATTERNS = [(name, tier, country, [_compile(alias) for alias in aliases]) for name, tier, country, aliases in _PLACES]
_WORLD_PATTERNS = [(country, [_compile(alias) for alias in aliases]) for country, aliases in _WORLD]
_ALL_COUNTRIES = {country for _name, _tier, country, _aliases in _PLACES if country} | {country for country, _ in _WORLD}


@dataclass(frozen=True)
class Location:
    """Proximity of one development to Aruba, and the countries its text names (first mention first)."""

    tier: int
    places: tuple[str, ...]
    countries: tuple[str, ...]

    @property
    def name(self) -> str:
        return TIERS[self.tier]

    @property
    def in_focus(self) -> bool:
        return self.tier < FOCUS_TIERS

    def as_dict(self) -> dict[str, object]:
        return {"name": self.name, "tier": self.tier, "in_focus": self.in_focus, "places": list(self.places)}


def locate(text: str) -> Location:
    """Rank `text` by the closest place it names; HPE's Aruba networking products do not count."""
    cleaned = _HPE_ARUBA.sub(" ", text)
    found: list[tuple[int, int, str]] = []  # (first position, tier, place)
    countries: list[tuple[int, str]] = []
    for name, tier, country, patterns in _PLACE_PATTERNS:
        position = _first_match(cleaned, patterns)
        if position is not None:
            found.append((position, tier, name))
            if country:
                countries.append((position, country))
    for country, patterns in _WORLD_PATTERNS:
        position = _first_match(cleaned, patterns)
        if position is not None:
            countries.append((position, country))
    tier = min((tier for _position, tier, _name in found), default=len(TIERS) - 1)
    places = tuple(name for _position, _tier, name in sorted(found, key=lambda row: (row[1], row[0])))
    return Location(tier=tier, places=places, countries=tuple(country for _position, country in sorted(countries)))


def canonical_country(name: str) -> str:
    """The gazetteer's name for a country an LLM wrote ("USA", "Venezuelan government"), or ""."""
    value = " ".join(str(name or "").split())
    if not value:
        return ""
    if value in _ALL_COUNTRIES:
        return value
    located = locate(value)
    return located.countries[0] if located.countries else ""


def _first_match(text: str, patterns: list[re.Pattern[str]]) -> int | None:
    positions = [match.start() for pattern in patterns if (match := pattern.search(text))]
    return min(positions) if positions else None
