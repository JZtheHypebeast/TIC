"""Source health for the web UI: feed status from the latest runs, and an on-demand live check."""

from __future__ import annotations

import json
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any
from xml.etree import ElementTree

from app.core.http import fetch_feed, fetch_text
from app.services.articles.config import ArticlesConfig
from app.services.geofeed.config import GeoFeedConfig
from app.services.organizational_awareness.config import OrgAwarenessConfig

PIPELINES = ("organizational_awareness", "articles", "geofeed")


def latest_feed_health(results_root: Path) -> list[dict[str, Any]]:
    """Per pipeline: the feed health recorded by its most recent run."""
    out: list[dict[str, Any]] = []
    for category in PIPELINES:
        base = results_root / category
        runs = sorted(
            (run for day in base.glob("[0-9]" * 8) if day.is_dir() and not day.is_symlink() for run in day.iterdir()
             if run.is_dir() and not run.is_symlink() and re.fullmatch(r"\d{6}", run.name)),
            key=lambda run: (run.parent.name, run.name),
            reverse=True,
        ) if base.is_dir() else []
        entry: dict[str, Any] = {"category": category, "run": None, "generated_at": None, "feeds": None}
        for run in runs:
            payload_path = run / f"{category}.json"
            if not payload_path.is_file():
                continue
            try:
                payload = json.loads(payload_path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                continue
            health = (payload.get("sources") or {}).get("feed_health") if isinstance(payload, dict) else None
            entry.update(run=f"{category}/{run.parent.name}/{run.name}", generated_at=payload.get("generated_at"),
                         feeds=health if isinstance(health, list) else None)
            break
        out.append(entry)
    return out


def configured_sources(config: dict[str, Any]) -> list[dict[str, Any]]:
    """Every feed and structured API the pipelines use, with the pipelines that depend on it."""
    sources: dict[str, dict[str, Any]] = {}

    def add(url: str, pipeline: str, kind: str) -> None:
        entry = sources.setdefault(url, {"url": url, "kind": kind, "pipelines": []})
        if pipeline not in entry["pipelines"]:
            entry["pipelines"].append(pipeline)

    org = OrgAwarenessConfig.from_app_config(config)
    for url in ArticlesConfig.from_app_config(config).rss_feeds:
        add(url, "articles", "feed")
    for url in org.rss_feeds:
        add(url, "organizational_awareness", "feed")
    for url in GeoFeedConfig.from_app_config(config).rss_feeds:
        add(url, "geofeed", "feed")
    add(f"{org.nvd_api_base}?resultsPerPage=1", "organizational_awareness", "api")
    add(org.cisa_kev_url, "organizational_awareness", "api")
    add(f"{org.cve_org_api_base.rstrip('/')}/CVE-2024-3400", "organizational_awareness", "api")
    if org.epss_enabled:
        add("https://api.first.org/data/v1/epss?cve=CVE-2024-3400", "organizational_awareness", "api")
    return list(sources.values())


def check_sources(config: dict[str, Any], max_workers: int = 8) -> list[dict[str, Any]]:
    """Fetch every configured source now; failures first."""
    def check(source: dict[str, Any]) -> dict[str, Any]:
        if source["kind"] == "feed":
            body, health = fetch_feed(source["url"], user_agent="TIC-SourceCheck/1.0", timeout=20)
            health["entries"] = _count_entries(body)
            if health["ok"] and body and not health["entries"] and "<item" not in body and "<entry" not in body:
                health.update(ok=False, error="not a valid RSS/Atom feed")
        else:
            body, error = fetch_text(source["url"], user_agent="TIC-SourceCheck/1.0", timeout=30)
            health = {"url": source["url"], "ok": error is None, "error": error, "entries": None}
        return {**health, "kind": source["kind"], "pipelines": source["pipelines"]}

    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        results = list(pool.map(check, configured_sources(config)))
    return sorted(results, key=lambda item: (item["ok"], item["url"]))


def _count_entries(body: str) -> int:
    if not body:
        return 0
    try:
        root = ElementTree.fromstring(body)
    except ElementTree.ParseError:
        return 0
    return sum(1 for node in root.iter() if node.tag.split("}")[-1] in ("item", "entry"))
