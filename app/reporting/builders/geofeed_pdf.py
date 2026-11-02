"""GeoFeed situation report: what is happening around Aruba and what it means for the bank, as a designed PDF."""

from __future__ import annotations

from datetime import date, datetime
from typing import Any
from urllib.parse import urlparse

from app.reporting.builders.pdf_layout import (
    ACCENT,
    BAD,
    GOOD,
    HAIRLINE,
    INK,
    INK_2,
    MARGIN,
    MUTED,
    SEVERITY_COLORS,
    WIDTH,
    ReportLayout,
    day_label,
)
from app.services.geofeed.analysis import NOT_SPECIFIED, RISK_LEVELS, assess, backfill, display_title, is_relevant, sort_key, split_publisher
from app.services.geofeed.region import TIERS

TITLE = "GeoFeed Situation Report"
RISK_COLORS = {"High": SEVERITY_COLORS["Critical"], "Elevated": SEVERITY_COLORS["High"], "Moderate": SEVERITY_COLORS["Medium"], "Low": SEVERITY_COLORS["Low"]}
RELEVANCE_COLORS = {"High": SEVERITY_COLORS["Critical"], "Medium": SEVERITY_COLORS["Medium"], "Low": SEVERITY_COLORS["Low"]}
FOCUS_LIMIT = 40  # developments drawn in full; the JSON output keeps every item
WORLD_LIMIT = 15
_SIGNAL_NOUNS = {
    "naval": ("naval deployment", "naval deployments"),
    "air": ("combat aircraft report", "combat aircraft reports"),
    "strike": ("strike or attack", "strikes or attacks"),
    "ground": ("ground force movement", "ground force movements"),
    "blockade": ("blockade or seizure", "blockades or seizures"),
    "airspace": ("airspace restriction", "airspace restrictions"),
}
_TIER_PHRASES = {0: "on Aruba", 1: "in the Dutch Caribbean", 2: "in Venezuela and Colombia", 3: "in the wider Caribbean"}


def build_pdf(data: dict[str, Any], *, organization: str, generated: datetime | None = None, marking: str = "") -> bytes:
    """Render one GeoFeed run's payload."""
    return _Report(data, organization, generated or datetime.now(), marking).build()


def period_label(data: dict[str, Any]) -> str:
    """'26–27 Oct 2026' for a window that crosses midnight, '27 Oct 2026' otherwise."""
    window = data.get("window") if isinstance(data.get("window"), dict) else {}
    try:
        start = datetime.fromisoformat(str(window["start"])).date()
        end = datetime.fromisoformat(str(window["end"])).date()
    except (KeyError, ValueError):
        return day_label(date.today(), year=True)
    if start == end:
        return day_label(end, year=True)
    if (start.year, start.month) == (end.year, end.month):
        return f"{start.day}–{day_label(end, year=True)}"
    return f"{day_label(start, year=start.year != end.year)} – {day_label(end, year=True)}"


def short_name(organization: str) -> str:
    """'CBA' for Centrale Bank van Aruba; short names stay as they are."""
    initials = "".join(word[0] for word in organization.split() if word[:1].isupper())
    return organization if len(organization) <= 14 or len(initials) < 2 else initials


class _Report(ReportLayout):
    def __init__(self, data: dict[str, Any], organization: str, generated: datetime, marking: str = "") -> None:
        super().__init__(title=TITLE, period=period_label(data), organization=organization, generated=generated, footer_label="TIC GeoFeed situation report", marking=marking)
        self.data = data
        raw = data.get("items") if isinstance(data.get("items"), list) else []
        self.items = sorted((backfill(item) for item in raw if isinstance(item, dict) and not _is_placeholder(item)), key=sort_key)
        self.assessment = assess(self.items)
        self.hours = int((data.get("window") or {}).get("hours") or 24)
        self.bank = short_name(organization)

    def build(self) -> bytes:
        self.c.add_page()
        self.cover(f"{self.period}  ·  Last {self.hours} hours  ·  Aruba and Caribbean focus")
        self.at_a_glance()
        self.overview()
        self.bank_risk()
        self.week_comparison()
        if self.c.page_number == 1:
            self.new_page()
        self.war_signals()
        self.countries()
        self.focus_developments()
        self.wider_world()
        self.coverage()
        self.footers()
        return self.c.to_bytes()

    # -- page 1 ------------------------------------------------------------------------------

    def at_a_glance(self) -> None:
        a = self.assessment
        trend = a["trend"]
        self.eyebrow(MARGIN, self.y + 6, "At a glance")
        self.y += 14
        trend_color = BAD if trend["overall"] == "Escalating" else GOOD if trend["overall"] == "De-escalating" else INK_2
        relevance = a["relevance"]
        self.kpi_tiles(
            [
                ("Developments analysed", f"{a['items']:,}", f"{a['focus_items']} in the focus region", INK_2),
                ("With war signals", f"{a['war_signal_items']:,}", f"{a['war_signal_focus_items']} in the focus region", BAD if a["active_focus_items"] else INK_2),
                ("Regional conflict trend", trend["overall"], f"{trend['escalating']} escalating · {trend['de_escalating']} de-escalating", trend_color),
                (f"High relevance to {self.bank}", f"{relevance['High']:,}", f"{relevance['Medium']} medium · {relevance['Low']} low", INK_2),
            ]
        )

    def week_comparison(self) -> None:
        history = self.data.get("history") if isinstance(self.data.get("history"), dict) else {}
        rows = [row for row in history.get("runs") or [] if isinstance(row, dict)]
        current = history.get("current") if isinstance(history.get("current"), dict) else None
        if not rows or not current:
            return
        self.section(
            f"Compared with the last {history.get('days', 7)} days",
            "Earlier runs are counted the same way as this one: one development per story.",
            keep=90,
        )
        direction = str(history.get("direction") or "")
        word = {"Rising": "is higher than", "Falling": "is lower than", "Steady": "is about the same as"}.get(direction, "compares with")
        self.y += self.paragraph(
            MARGIN,
            self.y,
            WIDTH,
            f"Armed activity in the focus region {word} earlier this week. {_plural(int(history.get('new') or 0), 'development is', 'developments are')} new and "
            f"{_plural(int(history.get('continuing') or 0), 'continues', 'continue')} from an earlier run.",
            size=9.5,
        ) + 6
        self.table(
            [("Run", 86, "left"), ("Developments", 72, "right"), ("In region", 54, "right"), ("Armed activity", 84, "right"), ("Action required", 90, "right"), ("Posture", 62, "left"), ("Trend", 67.28, "left")],
            [_week_row(row, RISK_COLORS) for row in rows] + [_week_row(current, RISK_COLORS, latest=True)],
        )

    def overview(self) -> None:
        self.section("Situation overview", keep=60)
        for paragraph in self.overview_text():
            self.need(self.measure(paragraph, WIDTH, size=9.5))
            self.y += self.paragraph(MARGIN, self.y, WIDTH, paragraph, size=9.5) + 7
        posture = self.assessment["posture"]
        focus = [item for item in self.items if item["region"].get("in_focus") and is_relevant(item)]
        # The development behind the posture: the most severe, then the closest and most relevant.
        driver = min(focus, key=lambda item: (-RISK_LEVELS.index(str(item.get("risk_level") or "Low")), sort_key(item))) if focus else None
        lead = f" Most significant: {display_title(driver).rstrip('.')}." if driver and posture != "Low" else ""
        self.callout("Regional risk posture", f"{posture}: {self.assessment['posture_reason']}{lead}")

    def overview_text(self) -> list[str]:
        """Three paragraphs: what happened and where, which way it is heading, and what it means for the bank."""
        a = self.assessment
        if not a["items"]:
            return [f"GeoFeed found no security or geopolitical developments in the last {self.hours} hours."]
        tiers = [f"{row['items']} {_TIER_PHRASES[row['tier']]}" for row in a["by_tier"] if row["items"] and row["tier"] in _TIER_PHRASES]
        where = (
            f"GeoFeed analysed {_plural(a['items'], 'development')} from the last {self.hours} hours; {a['focus_items']} concern Aruba and the wider Caribbean"
            + (f" ({_join(tiers)})." if tiers else ".")
        )
        signals = [row for row in a["war_signals"] if row["focus"]]
        if signals:
            parts = [f"{row['focus']} {_SIGNAL_NOUNS[row['type']][0 if row['focus'] == 1 else 1]}" for row in signals]
            exercises = sum(1 for item in self.items if item["region"].get("in_focus") and item.get("war_signals") and item.get("military_exercise"))
            war = f"War signals appear in {_plural(a['war_signal_focus_items'], 'development')} in the focus region: {_join(parts)}."
            if exercises:
                war += f" {_plural(exercises, 'of these is an exercise or training', 'of these are exercises or training')}."
        else:
            war = "No war signals (naval or air deployments, strikes, ground forces, blockades or airspace closures) were reported in the focus region."
        trend = a["trend"]
        heading = (
            f"The conflict trend in the focus region is {trend['overall'].lower()}: {_plural(trend['escalating'], 'report describes', 'reports describe')} "
            f"escalation, {trend['de_escalating']} de-escalation and {trend['stable']} no clear change."
        )
        involved = [f"{row['name']} ({row['items']})" for row in a["countries"][:4]]
        if involved:
            heading += f" Countries most involved: {_join(involved)}."
        relevance = a["relevance"]
        channels = [row["label"].lower() for row in a["channels"][:2]]
        bank = (
            f"For {self.organization}, {_plural(relevance['High'], 'development is', 'developments are')} of high relevance and {relevance['Medium']} of medium relevance"
            + (f", mainly through {_join(channels)}." if channels else ".")
        )
        return [f"{where} {war}", heading, bank]

    def bank_risk(self) -> None:
        rows = self.assessment["channels"]
        self.section(
            f"Risk to {self.organization}",
            "How this period's developments can reach the bank, with the most relevant development for each channel.",
            keep=60,
        )
        if not rows:
            self.note("None of this period's developments touches a channel that reaches the bank directly.")
            return
        self.table(
            [("Channel", 112, "left"), ("In region", 50, "right"), ("All", 36, "right"), ("What it means for the bank", 192, "left"), ("Leading development", 125.28, "left")],
            [
                [
                    {"text": row["label"], "bold": True},
                    str(row["focus_items"]),
                    str(row["items"]),
                    {"text": row["meaning"], "max_lines": 4, "color": INK_2},
                    {"text": row["lead"]["title"], "link": row["lead"]["url"], "max_lines": 4},
                ]
                for row in rows
            ],
        )

    # -- detail pages --------------------------------------------------------------------------

    def war_signals(self) -> None:
        self.section(
            "War signals",
            "Military activity reported as happening or ordered: warships and carriers moving, combat aircraft, strikes, troops, "
            "blockades and airspace closures. Exercises and training are included and counted separately.",
            keep=120,
        )
        self.table(
            [("Signal", 118, "left"), ("In region", 54, "right"), ("Elsewhere", 58, "right"), ("Exercises", 58, "right"), ("Most relevant report", 227.28, "left")],
            [
                [
                    {"text": row["label"], "bold": True},
                    {"text": str(row["focus"]), "color": BAD if row["focus"] else MUTED, "bold": bool(row["focus"])},
                    {"text": str(row["world"]), "color": INK if row["world"] else MUTED},
                    {"text": str(row["exercises"]), "color": INK if row["exercises"] else MUTED},
                    {"text": row["examples"][0]["title"], "link": row["examples"][0]["url"]} if row["examples"] else {"text": "None reported", "color": MUTED},
                ]
                for row in self.assessment["war_signals"]
            ],
        )

    def countries(self) -> None:
        rows = self.assessment["countries"]
        if not rows:
            return
        self.section("Countries involved", "Countries named in this period's developments, by number of developments.", keep=80)
        self.bars([(row["name"], row["items"]) for row in rows], label_width=140, unit="development")

    def focus_developments(self) -> None:
        items = [item for item in self.items if item["region"].get("in_focus") and is_relevant(item)]
        self.section(
            "Aruba and Caribbean developments",
            "Closest to Aruba first, then by relevance to the bank. Aggressor and target are shown only when the report names them.",
            keep=110,
        )
        if not items:
            self.note("No security or geopolitical developments were reported in Aruba or the wider Caribbean in this period.")
            return
        tier = None
        for item in items[:FOCUS_LIMIT]:
            if item["region"].get("tier") != tier:
                tier = item["region"].get("tier")
                self.need(130)
                self.y += 4
                self.eyebrow(MARGIN, self.y + 7, TIERS[tier] if isinstance(tier, int) and 0 <= tier < len(TIERS) else "Region", INK_2)
                self.y += 14
            self.development(item)
        if len(items) > FOCUS_LIMIT:
            self.note(f"{len(items) - FOCUS_LIMIT} further developments in the focus region are in the run's JSON results.")

    def development(self, item: dict[str, Any]) -> None:
        title = display_title(item)
        summary = str(item.get("summary") or "").strip()
        if summary.lower().rstrip(".") == title.lower().rstrip("."):
            summary = ""
        actors = [(label, value) for label, value in (("Aggressor", item.get("aggressor")), ("Target", item.get("target"))) if value and value != NOT_SPECIFIED]
        countries = ", ".join(item.get("countries") or []) or "None named"
        chips = [(signal["label"], ACCENT) for signal in item.get("war_signals") or []]
        if item.get("military_exercise"):
            chips.append(("Exercise or training", HAIRLINE))
        chips.extend((row["label"], "#efe9e2") for row in (item.get("cba") or {}).get("channels") or [])
        height = (
            self.measure(title, WIDTH - 12, size=9.5, bold=True, max_lines=2)
            + 16
            + 30
            + (17 if chips else 0)
            + (self.measure(summary, WIDTH - 12, size=8.5, max_lines=3) + 4 if summary else 0)
            + 12
        )
        self.need(height)
        top = self.y
        risk = str(item.get("risk_level") or "Low")
        self.c.rect(MARGIN, top + 3, 6, 6, RISK_COLORS.get(risk, RISK_COLORS["Low"]), radius=3)
        seen_since = f"Continuing since {_date(item.get('first_seen'))}" if item.get("first_seen") else ""
        self.y += self.paragraph(MARGIN + 12, top, WIDTH - 12, title, size=9.5, bold=True, max_lines=2, link=str(item.get("url") or "")) + 3
        relevance = str((item.get("cba") or {}).get("level") or "Low")
        meta = " · ".join(
            part
            for part in (
                _reported_by(item),
                _date(item.get("published")),
                seen_since,
                f"Risk {risk}",
                f"Trend {item.get('trend') or 'Stable'}",
                f"Relevance to {self.bank} {relevance}",
                "keyword analysis" if item.get("analysis_source") == "keywords" else "",
            )
            if part
        )
        self.y += self.paragraph(MARGIN + 12, self.y, WIDTH - 12, meta, size=7.5, color=MUTED, max_lines=1) + 6
        columns = [*actors, ("Countries", countries)]
        column_width = (WIDTH - 12) / 3
        for index, (label, value) in enumerate(columns[:3]):
            x = MARGIN + 12 + index * column_width
            self.eyebrow(x, self.y + 6, label)
            self.paragraph(x, self.y + 10, column_width - 10, value, size=8.5, max_lines=2)
        self.y += 30
        if chips:
            self.y += self.chips(MARGIN + 12, self.y, chips, max_width=WIDTH - 12) + 4
        if summary:
            self.y += self.paragraph(MARGIN + 12, self.y, WIDTH - 12, summary, size=8.5, color=INK_2, max_lines=3) + 4
        self.y += 6
        self.c.line(MARGIN, self.y, MARGIN + WIDTH, self.y, HAIRLINE)
        self.y += 8

    def wider_world(self) -> None:
        items = [item for item in self.items if not item["region"].get("in_focus") and is_relevant(item)]
        items.sort(key=lambda item: -float((item.get("cba") or {}).get("score") or 0))
        if not items:
            return
        self.section(
            "Elsewhere in the world",
            "Developments outside the Caribbean with war signals, or that reach the bank through prices, sanctions, shipping, cyber or dollar funding.",
            keep=80,
        )
        self.table(
            [("Development", 205, "left"), ("Aggressor and target", 128, "left"), ("War signals", 102, "left"), ("Trend", 80.28, "left")],
            [
                [
                    {"text": display_title(item), "bold": True, "link": str(item.get("url") or ""), "max_lines": 3, "dot": RISK_COLORS.get(str(item.get("risk_level")), RISK_COLORS["Low"])},
                    {"text": _actors(item), "max_lines": 3},
                    {"text": ", ".join(signal["label"] for signal in item.get("war_signals") or []) or "–", "max_lines": 3},
                    {"text": str(item.get("trend") or "Stable"), "color": BAD if item.get("trend") == "Escalating" else GOOD if item.get("trend") == "De-escalating" else INK},
                ]
                for item in items[:WORLD_LIMIT]
            ],
        )
        if len(items) > WORLD_LIMIT:
            self.note(f"{len(items) - WORLD_LIMIT} further developments elsewhere are in the run's JSON results.")

    def coverage(self) -> None:
        sources = self.data.get("sources") if isinstance(self.data.get("sources"), dict) else {}
        filtering = sources.get("filtering") if isinstance(sources.get("filtering"), dict) else {}
        health = [row for row in sources.get("feed_health") or [] if isinstance(row, dict)]
        failed = [row for row in health if not row.get("ok")]
        summary = self.data.get("summary") if isinstance(self.data.get("summary"), dict) else {}
        collection = f"Collection: {_plural(len(health), 'feed')} checked" + (f" ({len(failed)} unavailable)" if failed else "") + "; "
        if "in_window" in filtering:
            removed = filtering.get("off_topic", 0) + filtering.get("excluded_terms", 0)
            collection += (
                f"{filtering.get('fetched', 0):,} items fetched, {filtering['in_window']:,} published in the last {self.hours} hours. "
                f"{_plural(filtering.get('duplicates', 0), 'duplicate')} and {removed} items that were not security or geopolitical news were removed, "
                f"and {filtering.get('same_story', 0)} further reports of the same event were merged, leaving {_plural(len(self.items), 'development')}"
            )
        else:
            collection += f"{_plural(len(self.items), 'development')} analysed"
        if "llm_enriched" in summary:
            collection += f", {summary['llm_enriched']} of them analysed by the language model"
        collection += "."
        if (self.data.get("window") or {}).get("caught_up"):
            collection += f" The window was extended to {self.hours} hours to cover the time since the previous run."
        if failed:
            collection += " Unavailable: " + "; ".join(f"{urlparse(str(row.get('url') or '')).hostname or row.get('url')} ({row.get('error') or 'unavailable'})" for row in failed) + "."
        self.section("Sources and method", keep=60)
        self.y += self.paragraph(MARGIN, self.y, WIDTH, collection, size=8.5, color=INK_2) + 8
        notes = (
            "Method: each development is placed by the closest place it names: Aruba; the Dutch Caribbean (Curaçao, Bonaire, Sint Maarten, "
            "Saba, Sint Eustatius); Venezuela and Colombia; the wider Caribbean (the islands, the Caribbean Sea, Guyana, Suriname, French "
            "Guiana, Belize and Panama); or the rest of the world. TIC's local language model proposes the aggressor, target, war signals and "
            "trend. A war signal or trend is kept only when its evidence phrase appears in the report, and an aggressor or target only when "
            "the report names it; keyword rules also check every item, so an attack the model missed is still flagged. Reports of one event from "
            "several outlets count as one development. Relevance to the bank combines proximity, active war signals, the escalation trend and "
            "the channels the development touches. Most items are headlines with a short summary, so open the source before acting on one."
        )
        self.need(self.measure(notes, WIDTH, size=7.5) + 10)
        self.y += 4
        self.y += self.paragraph(MARGIN, self.y, WIDTH, notes, size=7.5, color=MUTED)


def _is_placeholder(item: dict[str, Any]) -> bool:
    return str(item.get("source") or "").endswith("_stub") or "example.invalid" in str(item.get("url") or "")


def _publisher(item: dict[str, Any]) -> str:
    """The outlet: news aggregators name it at the end of the title; direct feeds are named by host."""
    if item.get("publisher"):
        return str(item["publisher"])
    if "publisher" not in item and "news.google." in str(item.get("url") or ""):
        return split_publisher(str(item.get("title") or ""))[2]
    return (urlparse(str(item.get("url") or "")).hostname or "").removeprefix("www.")


def _reported_by(item: dict[str, Any]) -> str:
    """The outlet, and how many others carried the same story."""
    others = int(item.get("report_count") or 1) - 1
    publisher = _publisher(item)
    return f"{publisher} and {_plural(others, 'other outlet')}" if others > 0 else publisher


def _week_row(row: dict[str, Any], risk_colors: dict[str, str], *, latest: bool = False) -> list[Any]:
    try:
        label = day_label(date.fromisoformat(str(row.get("date"))))
    except ValueError:
        label = str(row.get("date") or "")
    posture = str(row.get("posture") or "Low")
    return [
        {"text": f"{label} (this run)" if latest else label, "bold": latest},
        str(row.get("developments", 0)),
        str(row.get("focus", 0)),
        str(row.get("hostile_focus", 0)),
        str(row.get("action_required", 0)),
        {"text": posture, "dot": risk_colors.get(posture, risk_colors["Low"])},
        str(row.get("trend") or "Stable"),
    ]


def _actors(item: dict[str, Any]) -> str:
    aggressor, target = item.get("aggressor") or NOT_SPECIFIED, item.get("target") or NOT_SPECIFIED
    if aggressor != NOT_SPECIFIED and target != NOT_SPECIFIED:
        return f"{aggressor} against {target}"
    if aggressor != NOT_SPECIFIED:
        return aggressor
    return f"Target: {target}" if target != NOT_SPECIFIED else "–"


def _date(value: Any) -> str:
    try:
        return day_label(datetime.fromisoformat(str(value).replace("Z", "+00:00")).date())
    except ValueError:
        return ""


def _plural(count: int, word: str, plural: str | None = None) -> str:
    return f"{count} {word if count == 1 else plural or word + 's'}"


def _join(parts: list[str]) -> str:
    return parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + " and " + parts[-1] if parts else ""

