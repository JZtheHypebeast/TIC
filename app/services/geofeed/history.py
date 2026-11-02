"""How this GeoFeed run compares with the previous week's runs.

Earlier runs are re-analysed from their stored text and LLM answers with today's rules and grouped by
story, so the numbers are comparable even when a run was made before a rule changed. Everything here
is counted from stored data; nothing is asked of the LLM.
"""

from __future__ import annotations

import json
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any

from app.services.geofeed.analysis import assess, analyze, decision, display_title, split_publisher
from app.services.geofeed.stories import group_stories, headline_words, places_of, same_event

HISTORY_DAYS = 7
# How far the latest run must differ from the earlier average to count as a real change.
_DIRECTION_MARGIN = 1.0


def compare_with_history(items: list[dict[str, Any]], assessment: dict[str, Any], results_root: Path | None, *, now: datetime, exclude_dir: Path | None = None) -> dict[str, Any]:
    """Mark each item new or continuing and summarise the week; `items` are updated in place."""
    runs = previous_runs(results_root, now=now, exclude_dir=exclude_dir)
    known: list[tuple[frozenset[str], frozenset[str], str]] = []
    rows: list[dict[str, Any]] = []
    for path in runs:
        summary = summarize_run(path)
        if summary:
            rows.append(summary["row"])
            known.extend(summary["stories"])
    new = continuing = 0
    for item in items:
        words = headline_words(display_title(item))
        places = places_of(display_title(item))
        seen = sorted(date for other_words, other_places, date in known if same_event(words, other_words, places, other_places))
        if seen:
            item["status"], item["first_seen"] = "continuing", seen[0]
            continuing += 1
        else:
            item["status"] = "new"
            new += 1
    current = _row(items, assessment, now.astimezone().date().isoformat())
    return {
        "days": HISTORY_DAYS,
        "runs": rows,
        "current": current,
        "new": new,
        "continuing": continuing,
        "direction": _direction(current, rows),
    }


def previous_runs(results_root: Path | None, *, now: datetime, exclude_dir: Path | None = None) -> list[Path]:
    """Finished GeoFeed runs from the last week, oldest first, with one run per day (the day's last)."""
    if results_root is None:
        return []
    root = results_root / "geofeed"
    if not root.exists():
        return []
    cutoff = (now - timedelta(days=HISTORY_DAYS)).strftime("%Y%m%d")
    by_day: dict[str, Path] = {}
    for path in sorted(root.glob("*/*/geofeed.json")):
        day = path.parent.parent.name
        if day < cutoff or (exclude_dir is not None and path.parent == exclude_dir):
            continue
        by_day[day] = path
    return [by_day[day] for day in sorted(by_day)]


def summarize_run(path: Path) -> dict[str, Any] | None:
    """One stored run, re-analysed and grouped by story."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    raw = [item for item in data.get("items") or [] if isinstance(item, dict) and not str(item.get("source") or "").endswith("_stub")]
    day = _run_date(path)
    stories = []
    signatures = []
    for group in group_stories(raw, display_title):
        lead = group[0]
        title = display_title(lead)
        text = "\n".join(dict.fromkeys(part for member in group for part in (_stored_summary(member), display_title(member)) if part and part != title))
        llm = next((member.get("llm") for member in group if isinstance(member.get("llm"), dict)), None)
        analysis = analyze(title, text, llm, headlines=[display_title(member) for member in group])
        stories.append({"title": title, "url": lead.get("url"), "published": lead.get("published"), **analysis, "decision": decision(analysis["cba"]["level"], analysis["risk_level"])})
        signatures.append((headline_words(title), places_of(title), day))
    return {"row": _row(stories, assess(stories), day), "stories": signatures}


def _row(items: list[dict[str, Any]], assessment: dict[str, Any], day: str) -> dict[str, Any]:
    focus = [item for item in items if isinstance(item.get("region"), dict) and item["region"].get("in_focus")]
    return {
        "date": day,
        "developments": len(items),
        "focus": len(focus),
        "hostile_focus": sum(1 for item in focus if item.get("risk_level") == "High"),
        "action_required": sum(1 for item in items if item.get("decision") == "Action Required"),
        "war_signal_focus": sum(1 for item in focus if item.get("war_signals")),
        "trend": assessment["trend"]["overall"],
        "posture": assessment["posture"],
    }


def _direction(current: dict[str, Any], rows: list[dict[str, Any]]) -> str:
    """Armed activity in the focus region compared with the earlier runs of the week."""
    if not rows:
        return ""
    average = sum(row["hostile_focus"] for row in rows) / len(rows)
    if current["hostile_focus"] > average + _DIRECTION_MARGIN:
        return "Rising"
    if current["hostile_focus"] < average - _DIRECTION_MARGIN:
        return "Falling"
    return "Steady"


def _stored_summary(item: dict[str, Any]) -> str:
    """The feed's own text for a stored item: never the LLM's summary, which is what gets checked against it."""
    if "feed_summary" in item:
        return str(item.get("feed_summary") or "")
    summary = str(item.get("summary") or "")
    return split_publisher(str(item.get("title") or ""), summary)[1] if "news.google." in str(item.get("url") or "") else summary


def _run_date(path: Path) -> str:
    """The run's date as its results folder shows it (local time, like the folder name)."""
    name = path.parent.parent.name
    return f"{name[:4]}-{name[4:6]}-{name[6:8]}"
