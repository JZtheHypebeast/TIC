"""Statistics for the executive report: every collection run in a reporting window, de-duplicated.

Runs overlap (each looks back 24 hours and several can run per day), so the same article, news event
or CVE is usually collected more than once. Items are de-duplicated by URL (articles, GeoFeed) or
CVE ID, keeping the newest version and remembering the day each was first seen.
"""

from __future__ import annotations

import html
import json
import re
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta
from pathlib import Path
from typing import Any, Iterable
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

from app.services.geofeed.analysis import assess, backfill, display_title, sort_key
from app.storage.run_logs import run_log_errors

PIPELINES = ("organizational_awareness", "articles", "geofeed")
PIPELINE_LABELS = {"organizational_awareness": "Organizational awareness", "articles": "Threat articles", "geofeed": "GeoFeed"}

# Attack types an article can belong to (several at once), matched on its LLM tags and title.
ATTACK_TYPES: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("Ransomware & extortion", ("ransomware", "extortion", "double extortion", "encryptor", "data leak site")),
    ("Vulnerability exploitation", ("exploitation", "exploited", "exploit", "exploits", "zero-day", "0-day", "remote code execution", "rce", "privilege escalation")),
    ("Phishing & social engineering", ("phishing", "spear-phishing", "spearphishing", "social engineering", "smishing", "vishing", "business email compromise", "bec")),
    ("Malware & infostealers", ("malware", "infostealer", "stealer", "trojan", "backdoor", "rat", "loader", "botnet", "spyware", "rootkit", "worm", "wiper")),
    ("Credential theft & account takeover", ("credential theft", "credential", "credentials", "password", "passwords", "account takeover", "mfa bypass", "session hijacking", "brute force")),
    ("Supply chain compromise", ("supply chain", "supply-chain", "malicious package", "malicious packages", "npm", "pypi", "dependency confusion")),
    ("Espionage & state-sponsored", ("apt", "espionage", "cyber espionage", "state-sponsored", "nation-state", "state actor")),
    ("Data breach & leaks", ("data breach", "data leak", "breach", "exfiltration", "leaked data")),
    ("DDoS", ("ddos", "denial of service", "denial-of-service")),
    ("Fraud & financial crime", ("fraud", "banking trojan", "crypto theft", "cryptocurrency theft", "money laundering", "payment card", "skimming", "atm")),
)
# Article classifications that by themselves place an article in an attack type.
_CLASSIFICATION_ATTACK = {"active_exploitation": "Vulnerability exploitation", "malware_campaign": "Malware & infostealers"}
CLASSIFICATION_LABELS = {
    "active_exploitation": "Active exploitation",
    "malware_campaign": "Malware campaign",
    "tooling_kit": "Attack tooling",
    "vulnerability": "Vulnerability disclosure",
    "patch_advisory": "Patch or advisory",
    "research": "Threat research",
    "product_update": "Product update",
    "opinion_editorial": "Opinion",
    "informational": "Informational",
    "other": "Other",
}
INDICATOR_TYPES = {
    "ip": "IP addresses",
    "cidr": "IP ranges",
    "domain": "Domains",
    "url": "URLs",
    "hash": "File hashes",
    "email": "Email addresses",
    "filetype": "File names",
    "path": "File paths",
    "registry_key": "Registry keys",
    "package": "Malicious packages",
    "wallet": "Crypto wallets",
    "mutex": "Mutexes",
}
SEVERITIES = ("CRITICAL", "HIGH", "MEDIUM", "LOW")
_ATTACK_PATTERNS = [
    (name, re.compile(r"\b(?:" + "|".join(re.escape(term) for term in terms) + r")\b", re.IGNORECASE)) for name, terms in ATTACK_TYPES
]
_TRACKING_PARAMS = re.compile(r"^(utm_|fbclid$|gclid$|mc_)", re.IGNORECASE)


@dataclass(frozen=True)
class Window:
    """Whole calendar days: the last `days` days up to and including `end`."""

    days: int
    end: date

    @property
    def start(self) -> date:
        return self.end - timedelta(days=self.days - 1)

    def previous(self) -> "Window":
        return Window(self.days, self.start - timedelta(days=1))

    def contains(self, moment: datetime) -> bool:
        return datetime.combine(self.start, time.min) <= moment <= datetime.combine(self.end, time.max)


@dataclass
class _Run:
    category: str
    started: datetime
    payload: dict[str, Any] | None
    complete: bool
    failed: bool = False


def compute_executive_stats(results_root: Path, logs_root: Path, days: int, *, today: date | None = None, profile: str = "") -> dict[str, Any]:
    """Everything the executive report shows for the last `days` days, plus the same totals for the days before."""
    window = Window(max(1, int(days)), today or date.today())
    previous = window.previous()
    runs = _load_runs(results_root, previous.start)
    # A run failed when its own log (same pipeline, day and time) recorded errors.
    failed = {(row["category"], row["date"], row["time"]) for row in run_log_errors(logs_root, days=(date.today() - previous.start).days + 1)}
    for run in runs:
        run.failed = (run.category, f"{run.started:%Y%m%d}", f"{run.started:%H%M%S}") in failed
    current_runs = [run for run in runs if window.contains(run.started)]
    previous_runs = [run for run in runs if previous.contains(run.started)]

    articles = _unique(current_runs, "articles", _article_key)
    geo = _unique(current_runs, "geofeed", _article_key)
    cves = _unique(current_runs, "organizational_awareness", _cve_key)

    stats: dict[str, Any] = {
        "window": {"days": window.days, "start": window.start.isoformat(), "end": window.end.isoformat()},
        "previous_window": {"start": previous.start.isoformat(), "end": previous.end.isoformat()},
        "profile": profile,
        "coverage": _coverage(current_runs, {"articles": articles, "geofeed": geo, "organizational_awareness": cves}),
        "totals": _totals(current_runs, articles, geo, cves),
        "previous_totals": None,
        "daily_articles": _daily(articles, window),
        "classifications": _classifications(articles),
    }
    if previous_runs:
        stats["previous_totals"] = _totals(
            previous_runs,
            _unique(previous_runs, "articles", _article_key),
            _unique(previous_runs, "geofeed", _article_key),
            _unique(previous_runs, "organizational_awareness", _cve_key),
        )
    stats["attack_types"] = _attack_types(articles)
    stats["threat_actors"] = _threat_actors(articles)
    stats["techniques"] = top_techniques(articles.values(), limit=10)
    stats["notable_reports"] = _notable_reports(articles)
    stats["vulnerabilities"] = _vulnerabilities(cves, articles)
    stats["indicators"] = _indicators(articles)
    stats["geopolitical"] = _geopolitical(geo)
    stats["key_findings"] = _key_findings(stats)
    return stats


# -- loading -----------------------------------------------------------------------------------


def _load_runs(results_root: Path, oldest: date) -> list[_Run]:
    """Collection runs since `oldest`, oldest first.

    A run that stopped early has no final payload; the partial snapshot it wrote while processing
    still holds the items it finished, so those count, and the run is marked incomplete.
    """
    runs: list[_Run] = []
    for category in PIPELINES:
        base = results_root / category
        if not base.is_dir():
            continue
        for day in base.iterdir():
            if not (day.is_dir() and re.fullmatch(r"\d{8}", day.name)) or day.name < oldest.strftime("%Y%m%d"):
                continue
            for run_dir in day.iterdir():
                if not (run_dir.is_dir() and re.fullmatch(r"\d{6}", run_dir.name)):
                    continue
                try:
                    started = datetime.strptime(day.name + run_dir.name, "%Y%m%d%H%M%S")
                except ValueError:
                    continue
                final = _read_payload(run_dir / f"{category}.json")
                payload = final or _read_payload(run_dir / f"{category}.partial.json")
                runs.append(_Run(category, started, payload, final is not None))
    runs.sort(key=lambda run: run.started)
    return runs


def _read_payload(path: Path) -> dict[str, Any] | None:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    return payload if isinstance(payload, dict) else None


def _items(run: _Run) -> list[dict[str, Any]]:
    items = (run.payload or {}).get("items")
    return [item for item in items if isinstance(item, dict)] if isinstance(items, list) else []


def _unique(runs: Iterable[_Run], category: str, key) -> dict[str, dict[str, Any]]:
    """Newest version of each item across runs, with `_first_seen` set to the day it first appeared."""
    unique: dict[str, dict[str, Any]] = {}
    for run in runs:
        if run.category != category:
            continue
        for item in _items(run):
            item_key = key(item)
            if not item_key or _is_placeholder(item):
                continue
            first_seen = unique[item_key]["_first_seen"] if item_key in unique else run.started.date().isoformat()
            unique[item_key] = {**item, "_first_seen": first_seen}
    return unique


def _is_placeholder(item: dict[str, Any]) -> bool:
    """Offline runs write a stand-in record; it is not intelligence."""
    source = item.get("source")
    stub_source = (isinstance(source, str) and source.endswith("_stub")) or (isinstance(source, dict) and source.get("type") == "stub")
    return stub_source or "example.invalid" in str(item.get("url") or "")


def _article_key(item: dict[str, Any]) -> str:
    url = str(item.get("url") or "").strip()
    if not url:
        return str(item.get("title") or "").strip().lower()
    parts = urlsplit(url)
    query = urlencode([(name, value) for name, value in parse_qsl(parts.query) if not _TRACKING_PARAMS.match(name)])
    return urlunsplit((parts.scheme.lower(), parts.netloc.lower(), parts.path.rstrip("/"), query, ""))


def _cve_key(item: dict[str, Any]) -> str:
    vulnerability = item.get("vulnerability") if isinstance(item.get("vulnerability"), dict) else {}
    cve_id = str(vulnerability.get("id") or "").upper()
    return "" if not cve_id or "PLACEHOLDER" in cve_id else cve_id


# -- sections ----------------------------------------------------------------------------------


def _coverage(runs: list[_Run], unique: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    rows = []
    for category in PIPELINES:
        own = [run for run in runs if run.category == category]
        rows.append(
            {
                "pipeline": category,
                "label": PIPELINE_LABELS[category],
                "runs": len(own),
                "failed_runs": sum(1 for run in own if run.failed),
                "incomplete_runs": sum(1 for run in own if not run.complete),
                "unique_items": len(unique[category]),
                "last_run": own[-1].started.isoformat(timespec="minutes") if own else None,
            }
        )
    return rows


def _totals(runs: list[_Run], articles, geo, cves) -> dict[str, int]:
    vulnerabilities = [_vuln(item) for item in cves.values()]
    return {
        "runs": len(runs),
        "failed_runs": sum(1 for run in runs if run.failed),
        "articles": len(articles),
        "high_priority_articles": sum(1 for item in articles.values() if str(item.get("priority", "")).lower() in {"critical", "high"}),
        "cves": len(cves),
        "new_cves": sum(1 for item in cves.values() if not item.get("modified_only")),
        "critical_cves": sum(1 for vuln in vulnerabilities if str(vuln.get("severity") or "").upper() == "CRITICAL"),
        "kev_cves": sum(1 for vuln in vulnerabilities if vuln.get("known_exploited")),
        "indicators": sum(row["count"] for row in _indicators(articles)["by_type"]),
        "geo_events": len(geo),
        "geo_action_required": sum(1 for item in geo.values() if str(item.get("decision", "")).lower() == "action required"),
    }


def _daily(articles: dict[str, dict[str, Any]], window: Window) -> list[dict[str, Any]]:
    counts = Counter(item["_first_seen"] for item in articles.values())
    return [
        {"date": (window.start + timedelta(days=offset)).isoformat(), "articles": counts.get((window.start + timedelta(days=offset)).isoformat(), 0)}
        for offset in range(window.days)
    ]


def _classifications(articles: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    counts = Counter(str(item.get("classification") or "other") for item in articles.values())
    return [{"key": key, "label": CLASSIFICATION_LABELS.get(key, key.replace("_", " ").capitalize()), "articles": count} for key, count in counts.most_common()]


def article_attack_types(item: dict[str, Any]) -> list[str]:
    """Attack types an article covers, in ATTACK_TYPES order."""
    llm = item.get("llm") if isinstance(item.get("llm"), dict) else {}
    tags = [str(tag) for tag in llm.get("tags") or [] if isinstance(tag, str)]
    text = " | ".join([*tags, str(item.get("title") or "")])
    found = {name for name, pattern in _ATTACK_PATTERNS if pattern.search(text)}
    classified = _CLASSIFICATION_ATTACK.get(str(item.get("classification") or ""))
    if classified:
        found.add(classified)
    return [name for name, _terms in ATTACK_TYPES if name in found]


def _attack_types(articles: dict[str, dict[str, Any]]) -> dict[str, Any]:
    by_type: dict[str, list[dict[str, Any]]] = defaultdict(list)
    unmatched = 0
    for item in articles.values():
        types = article_attack_types(item)
        unmatched += not types
        for name in types:
            by_type[name].append(item)
    rows = [
        {
            "name": name,
            "articles": len(items),
            "share": round(len(items) / len(articles), 3) if articles else 0,
            "techniques": top_techniques(items, limit=3),
            "high_priority": sum(1 for item in items if str(item.get("priority", "")).lower() in {"critical", "high"}),
        }
        for name, items in by_type.items()
    ]
    rows.sort(key=lambda row: (-row["articles"], [name for name, _ in ATTACK_TYPES].index(row["name"])))
    return {"types": rows, "articles_without_type": unmatched}


def actor_names(item: dict[str, Any]) -> list[str]:
    names = []
    for actor in item.get("threat_actors") or []:
        name = actor.get("name") if isinstance(actor, dict) else actor
        if isinstance(name, str) and name.strip() and name.strip().lower() not in {"unknown", "n/a", "none"}:
            names.append(name.strip())
    return names


def _threat_actors(articles: dict[str, dict[str, Any]], limit: int = 8) -> list[dict[str, Any]]:
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    display: dict[str, str] = {}
    for item in articles.values():
        for name in dict.fromkeys(actor_names(item)):
            grouped[name.lower()].append(item)
            display.setdefault(name.lower(), name)
    rows = []
    for key, items in grouped.items():
        latest = max(items, key=lambda item: (str(item.get("published") or ""), item["_first_seen"]))
        rows.append(
            {
                "name": display[key],
                "articles": len(items),
                "attack_types": [name for name, _ in Counter(name for item in items for name in article_attack_types(item)).most_common(3)],
                "techniques": top_techniques(items, limit=3),
                "first_seen": min(item["_first_seen"] for item in items),
                "last_seen": max(item["_first_seen"] for item in items),
                "latest_report": {"title": str(latest.get("title") or ""), "url": str(latest.get("url") or "")},
            }
        )
    rows.sort(key=lambda row: (-row["articles"], row["name"].lower()))
    return rows[:limit]


def top_techniques(items: Iterable[dict[str, Any]], *, limit: int) -> list[dict[str, Any]]:
    counts: Counter[str] = Counter()
    names: dict[str, str] = {}
    for item in items:
        seen = set()
        for technique in item.get("mitre_techniques") or []:
            if not isinstance(technique, dict):
                continue
            technique_id = str(technique.get("id") or "").strip().upper()
            if not re.fullmatch(r"T\d{4}(?:\.\d{3})?", technique_id) or technique_id in seen:
                continue
            seen.add(technique_id)
            counts[technique_id] += 1
            names.setdefault(technique_id, str(technique.get("name") or "").strip())
    return [{"id": technique_id, "name": names[technique_id], "articles": count} for technique_id, count in sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))[:limit]]


PRIORITY_RANK = {"critical": 0, "high": 1, "medium": 2, "low": 3}


def _notable_reports(articles: dict[str, dict[str, Any]], limit: int = 5) -> list[dict[str, Any]]:
    candidates = [item for item in articles.values() if str(item.get("priority", "")).lower() in {"critical", "high"}]
    candidates.sort(
        key=lambda item: (
            PRIORITY_RANK.get(str(item.get("priority", "")).lower(), 9),
            str(item.get("classification")) != "active_exploitation",
            -len(item.get("iocs") or []),
            str(item.get("published") or ""),
        )
    )
    out = []
    for item in candidates[:limit]:
        llm = item.get("llm") if isinstance(item.get("llm"), dict) else {}
        out.append(
            {
                "title": str(item.get("title") or "Untitled"),
                "url": str(item.get("url") or ""),
                "source": urlsplit(str(item.get("url") or "")).netloc.removeprefix("www."),
                "priority": str(item.get("priority") or "").capitalize(),
                "date": str(item.get("published") or item["_first_seen"])[:10],
                "summary": _clean(llm.get("summary") or item.get("text_preview")),
                "attack_types": article_attack_types(item),
                "actors": actor_names(item),
            }
        )
    return out


def _vuln(item: dict[str, Any]) -> dict[str, Any]:
    return item.get("vulnerability") if isinstance(item.get("vulnerability"), dict) else {}


def _number(value: Any) -> float | None:
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _vulnerabilities(cves: dict[str, dict[str, Any]], articles: dict[str, dict[str, Any]]) -> dict[str, Any]:
    severity = Counter()
    vendors: Counter[str] = Counter()
    vendor_critical: Counter[str] = Counter()
    rows = []
    for item in cves.values():
        vuln = _vuln(item)
        level = str(vuln.get("severity") or "").upper()
        severity[level if level in SEVERITIES else "UNKNOWN"] += 1
        vendor = str((item.get("vendor") or {}).get("name") or "Unknown") if isinstance(item.get("vendor"), dict) else "Unknown"
        vendors[vendor] += 1
        vendor_critical[vendor] += level == "CRITICAL"
        score = vuln.get("score")
        epss = vuln.get("epss") if isinstance(vuln.get("epss"), dict) else {}
        kev = vuln.get("kev") if isinstance(vuln.get("kev"), dict) else {}
        rows.append(
            {
                "id": str(vuln.get("id") or ""),
                "vendor": vendor,
                "severity": level.capitalize() if level else "Unknown",
                "cvss": _number(score.get("base") if isinstance(score, dict) else score),
                "epss": _number(epss.get("score")),
                "kev": bool(vuln.get("known_exploited")),
                "kev_newly_added": bool(kev.get("newly_added")),
                "new": not item.get("modified_only"),
                "description": _clean(vuln.get("description_llm") or vuln.get("description")),
            }
        )
    rows.sort(key=lambda row: (not row["kev"], not row["kev_newly_added"], -(row["cvss"] or 0), -(row["epss"] or 0), row["id"]))
    news = Counter(
        str(entry.get("id") or "").upper()
        for item in articles.values()
        for entry in {str(v.get("id")).upper(): v for v in item.get("vulnerabilities") or [] if isinstance(v, dict) and v.get("id")}.values()
    )
    known = {row["id"]: row for row in rows}
    return {
        "total": len(cves),
        "severity": {level: severity.get(level, 0) for level in (*SEVERITIES, "UNKNOWN")},
        "kev": sum(1 for row in rows if row["kev"]),
        "kev_newly_added": sum(1 for row in rows if row["kev_newly_added"]),
        "new": sum(1 for row in rows if row["new"]),
        "vendors": [{"name": name, "cves": count, "critical": vendor_critical[name]} for name, count in vendors.most_common(8)],
        "priority": rows[:8],
        "in_the_news": [
            {"id": cve_id, "articles": count, "vendor": known.get(cve_id, {}).get("vendor"), "severity": known.get(cve_id, {}).get("severity")}
            for cve_id, count in sorted(news.items(), key=lambda pair: (-pair[1], pair[0]))[:5]
            if cve_id
        ],
    }


def _indicators(articles: dict[str, dict[str, Any]]) -> dict[str, Any]:
    values: dict[str, set[str]] = defaultdict(set)
    for item in articles.values():
        for ioc in item.get("iocs") or []:
            if isinstance(ioc, dict) and ioc.get("type") in INDICATOR_TYPES and ioc.get("value"):
                values[ioc["type"]].add(str(ioc["value"]).lower())
    by_type = [{"type": kind, "label": INDICATOR_TYPES[kind], "count": len(found)} for kind, found in values.items()]
    by_type.sort(key=lambda row: (-row["count"], row["label"]))
    return {"by_type": by_type, "articles_with_indicators": sum(1 for item in articles.values() if any(isinstance(i, dict) and i.get("type") in INDICATOR_TYPES for i in item.get("iocs") or []))}


def _geopolitical(geo: dict[str, dict[str, Any]]) -> dict[str, Any]:
    risk = Counter(str(item.get("risk_level") or "Unknown").title() for item in geo.values())
    countries: Counter[str] = Counter()
    for item in geo.values():
        for country in str(item.get("countries_involved") or "").split(","):
            country = country.strip()
            if country and country.lower() not in {"not specified", "unknown", "n/a"}:
                countries[country] += 1
    actionable = [backfill(item) for item in geo.values() if str(item.get("decision", "")).lower() == "action required"]
    actionable.sort(key=sort_key)
    regional = assess([backfill(item) for item in geo.values()])
    return {
        "events": len(geo),
        "risk": {level: risk.get(level, 0) for level in ("High", "Elevated", "Moderate", "Low")},
        "action_required": [
            {
                "title": display_title(item),
                "url": str(item.get("url") or ""),
                "risk": str(item.get("risk_level") or ""),
                "countries": str(item.get("countries_involved") or ""),
                "date": str(item.get("published") or item["_first_seen"])[:10],
            }
            for item in actionable[:5]
        ],
        "action_required_total": len(actionable),
        "countries": [{"name": name, "events": count} for name, count in countries.most_common(6)],
        # The region around Aruba, which is what GeoFeed is for.
        "focus_events": regional["focus_items"],
        "war_signal_focus_events": regional["war_signal_focus_items"],
        "trend": regional["trend"]["overall"],
        "posture": regional["posture"],
    }


def _key_findings(stats: dict[str, Any]) -> list[dict[str, str]]:
    """Headline facts for the first page, each as a label and a sentence."""
    findings: list[dict[str, str]] = []
    actors = stats["threat_actors"]
    if actors:
        top = actors[0]
        findings.append({"label": "Most referenced threat actor", "value": top["name"], "detail": f"{_plural(top['articles'], 'report')}" + (f"; {', '.join(top['attack_types'][:2]).lower()}" if top["attack_types"] else "")})
    else:
        findings.append({"label": "Most referenced threat actor", "value": "None attributed", "detail": "No report named a known threat actor"})
    attacks = stats["attack_types"]["types"]
    if attacks:
        top = attacks[0]
        technique = top["techniques"][0] if top["techniques"] else None
        findings.append({"label": "Most common attack type", "value": top["name"], "detail": f"{_plural(top['articles'], 'report')} ({round(top['share'] * 100)}% of threat reporting)" + (f"; top technique {technique['id']} {technique['name']}" if technique else "")})
    if stats["techniques"]:
        top = stats["techniques"][0]
        findings.append({"label": "Most observed ATT&CK technique", "value": f"{top['id']} {top['name']}", "detail": _plural(top["articles"], "report")})
    vulns = stats["vulnerabilities"]
    if vulns["vendors"]:
        top = vulns["vendors"][0]
        findings.append({"label": "Most affected vendor", "value": top["name"], "detail": f"{_plural(top['cves'], 'CVE')}, {top['critical']} critical"})
    if vulns["total"]:
        findings.append({"label": "Known exploited vulnerabilities", "value": f"{vulns['kev']} KEV-listed", "detail": f"{vulns['kev_newly_added']} newly added to CISA KEV in this period"})
    geo = stats["geopolitical"]
    if geo["events"]:
        findings.append({"label": "Geopolitical developments", "value": f"{geo['action_required_total']} need action", "detail": f"of {_plural(geo['events'], 'tracked event')}"})
    return findings


def risk_level(stats: dict[str, Any]) -> str:
    """Overall level from hard signals: Low, Moderate, Elevated or High."""
    totals = stats["totals"]
    vulns = stats["vulnerabilities"]
    if vulns["kev_newly_added"] or totals["geo_action_required"]:
        return "High"
    if totals["kev_cves"] or totals["critical_cves"]:
        return "Elevated"
    if totals["articles"] or totals["cves"] or totals["geo_events"]:
        return "Moderate"
    return "Low"


def deterministic_brief(stats: dict[str, Any]) -> dict[str, Any]:
    """Narrative, risk posture and recommended actions built only from the numbers, for when the LLM is off."""
    totals = stats["totals"]
    vulns = stats["vulnerabilities"]
    window = stats["window"]
    attacks = stats["attack_types"]["types"]
    actors = stats["threat_actors"]
    techniques = stats["techniques"]
    period = "today" if window["days"] == 1 else f"over the last {window['days']} days"

    opening = (
        f"TIC completed {_plural(totals['runs'], 'collection run')} {period}"
        + (f" ({totals['failed_runs']} failed)" if totals["failed_runs"] else "")
        + f" and analysed {_plural(totals['articles'], 'threat report')}, {_plural(totals['cves'], 'CVE')} affecting monitored vendors"
        + f" and {_plural(totals['geo_events'], 'geopolitical event')}."
    )
    if attacks:
        top = attacks[0]
        opening += f" {top['name']} was the most common attack type ({_plural(top['articles'], 'report')}, {round(top['share'] * 100)}% of threat reporting)"
        opening += f", and {techniques[0]['id']} {techniques[0]['name']} the most frequently named technique." if techniques else "."
    if actors:
        opening += f" {actors[0]['name']} was the most referenced threat actor ({_plural(actors[0]['articles'], 'report')})."
    else:
        opening += " No report named a known threat actor."
    if not totals["runs"]:
        opening = f"No collection runs completed {period}, so this report has no new intelligence to assess."
    exposure = ""
    if vulns["total"]:
        exposure = (
            f"{_plural(vulns['kev'], 'vulnerability', 'vulnerabilities')} affecting monitored vendors "
            f"{'is' if vulns['kev'] == 1 else 'are'} listed in CISA's Known Exploited Vulnerabilities catalogue"
            + (f", {vulns['kev_newly_added']} newly added this period" if vulns["kev_newly_added"] else "")
            + f", and {vulns['severity']['CRITICAL']} of the tracked CVEs are rated critical."
        )
        if vulns["vendors"]:
            top_vendor = vulns["vendors"][0]
            exposure += f" {top_vendor['name']} is the most affected vendor with {_plural(top_vendor['cves'], 'CVE')}."

    level = risk_level(stats)
    reasons = []
    if vulns["kev"]:
        reasons.append(f"{_plural(vulns['kev'], 'known exploited vulnerability', 'known exploited vulnerabilities')} {'affects' if vulns['kev'] == 1 else 'affect'} monitored vendors")
    if totals["high_priority_articles"]:
        reasons.append(f"{_plural(totals['high_priority_articles'], 'high-priority threat report')} were collected" if totals["high_priority_articles"] != 1 else "1 high-priority threat report was collected")
    if totals["geo_action_required"]:
        reasons.append(f"{_plural(totals['geo_action_required'], 'geopolitical development')} need action")
    posture = f"{level}: " + ("; ".join(reasons) if reasons else "no significant threat signal was collected") + "."
    missing = [row["label"] for row in stats["coverage"] if not row["runs"]]
    if missing:
        posture += f" Confidence is reduced because {_join(missing)} did not run in this period."

    return {
        "executive_summary": "\n\n".join(part for part in (opening, exposure) if part),
        "risk_posture": posture,
        "recommended_actions": deterministic_actions(stats),
    }


def report_facts(stats: dict[str, Any]) -> list[str]:
    """The report's findings as short self-contained sentences, so an LLM can restate them without doing arithmetic."""
    totals = stats["totals"]
    vulns = stats["vulnerabilities"]
    window = stats["window"]
    facts = [f"The report covers {window['start']} to {window['end']} ({_plural(window['days'], 'day')})."]
    facts.append(f"TIC completed {_plural(totals['runs'], 'collection run')}; {totals['failed_runs']} failed.")
    missing = [row["label"] for row in stats["coverage"] if not row["runs"]]
    if missing:
        facts.append(f"{_join(missing)} did not run in this period, so that coverage is missing.")
    facts.append(f"{_plural(totals['articles'], 'threat report')} were analysed; {totals['high_priority_articles']} were rated high or critical priority.")
    attacks = stats["attack_types"]["types"][:3]
    if attacks:
        facts.append("The most common attack types were: " + "; ".join(f"{row['name']} ({_plural(row['articles'], 'report')}, {round(row['share'] * 100)}% of threat reports)" for row in attacks) + ".")
    if stats["techniques"]:
        facts.append("The most frequently named MITRE ATT&CK techniques were: " + "; ".join(f"{row['id']} {row['name']} ({_plural(row['articles'], 'report')})" for row in stats["techniques"][:3]) + ".")
    actors = stats["threat_actors"]
    facts.append(f"The most referenced threat actor was {actors[0]['name']} ({_plural(actors[0]['articles'], 'report')})." if actors else "No report named a known threat actor.")
    if vulns["total"]:
        facts.append(f"{_plural(vulns['total'], 'CVE')} affecting monitored vendors were tracked; {vulns['severity']['CRITICAL']} of them are rated critical.")
        kev_new = [row for row in vulns["priority"] if row["kev_newly_added"]]
        facts.append(
            f"Across all {_plural(vulns['total'], 'tracked CVE')} (any severity), {vulns['kev']} are in CISA's Known Exploited Vulnerabilities catalogue; "
            f"{vulns['kev_newly_added']} were newly added this period"
            + (": " + ", ".join(f"{row['id']} ({row['vendor']})" for row in kev_new[:3]) if kev_new else "")
            + "."
        )
        if vulns["vendors"]:
            top = vulns["vendors"][0]
            facts.append(f"The most affected vendor is {top['name']} with {_plural(top['cves'], 'CVE')}, {top['critical']} of them critical.")
    facts.append(f"{totals['indicators']:,} indicators of compromise were extracted from {_plural(stats['indicators']['articles_with_indicators'], 'report')}.")
    geo = stats["geopolitical"]
    if geo["events"]:
        facts.append(
            f"{_plural(geo['events'], 'geopolitical event')} were tracked; {geo['action_required_total']} need action. "
            f"{geo['focus_events']} concern Aruba and the wider Caribbean, {geo['war_signal_focus_events']} of them with war signals; "
            f"the regional conflict trend is {geo['trend'].lower()}."
        )
    notable = stats["notable_reports"][:3]
    if notable:
        facts.append("Notable reports: " + "; ".join(f"\"{row['title']}\"" for row in notable) + ".")
    facts.append(f"The overall risk level is {risk_level(stats)}.")
    return facts


def deterministic_actions(stats: dict[str, Any]) -> list[str]:
    """Concrete actions with a timeframe, an owner and a measurable target."""
    totals = stats["totals"]
    vulns = stats["vulnerabilities"]
    days = stats["window"]["days"]
    actions: list[str] = []
    kev_ids = [row["id"] for row in vulns["priority"] if row["kev"]][:3]
    if vulns["kev"]:
        actions.append(
            f"Within 48 hours, Vulnerability Management Team: patch or mitigate the {_plural(vulns['kev'], 'known exploited CVE')} affecting monitored vendors"
            + (f", starting with {', '.join(kev_ids)}," if kev_ids else "")
            + " and report closure status at the next risk review."
        )
    if vulns["severity"]["CRITICAL"]:
        vendor = vulns["vendors"][0]["name"] if vulns["vendors"] else "the most affected vendor"
        actions.append(f"Within 7 days, Vulnerability Management Team: assess all {vulns['severity']['CRITICAL']} critical CVEs, beginning with {vendor}, and record a remediation decision for each.")
    indicators = totals["indicators"]
    if indicators:
        actions.append(f"Within 24 hours, SOC Team: load the {indicators:,} extracted indicators into blocking and detection controls and hunt for matches in the last {days} days of logs.")
    attacks = stats["attack_types"]["types"]
    if attacks and attacks[0]["techniques"]:
        ids = ", ".join(item["id"] for item in attacks[0]["techniques"])
        actions.append(f"Within 7 days, SOC Team: confirm detection coverage for {attacks[0]['name'].lower()} techniques {ids} and close any gaps found.")
    if stats["threat_actors"]:
        actor = stats["threat_actors"][0]["name"]
        actions.append(f"Within 7 days, Threat Intelligence Team: brief IT and risk owners on {actor} tradecraft and confirm whether any related indicators were seen.")
    gaps = [row["label"] for row in stats["coverage"] if not row["runs"]]
    if totals["failed_runs"] or gaps:
        steps = ([f"fix the cause of the {_plural(totals['failed_runs'], 'failed collection run')}"] if totals["failed_runs"] else []) + ([f"schedule {_join(gaps)} collection"] if gaps else [])
        actions.append(f"Within 7 days, Intelligence Lead: {' and '.join(steps)} so the next report has full coverage.")
    return actions[:6] or ["Within 7 days, Intelligence Lead: schedule daily collection runs so the next report has data to assess."]


def _clean(value: Any) -> str:
    """Single-line plain text (feeds and CNA records carry HTML entities and line breaks)."""
    return " ".join(html.unescape(str(value or "")).split())


def _join(names: list[str]) -> str:
    """'A', 'A and B' or 'A, B and C'."""
    return names[0] if len(names) == 1 else f"{', '.join(names[:-1])} and {names[-1]}"


def _plural(count: int, word: str, plural: str | None = None) -> str:
    return f"{count:,} {word if count == 1 else plural or word + 's'}"
