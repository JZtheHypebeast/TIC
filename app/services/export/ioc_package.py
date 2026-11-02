"""A run's indicators as files a SOC can import and peer banks can receive by email.

iocs/for_soc/    live values: Sentinel's file import, Kibana's file upload, a full blocklist, hunting queries
iocs/for_peers/  safe to attach to an email: a defanged CSV and a standard STIX 2.1 bundle

Sentinel's file import takes a plain array of indicators and not a STIX bundle, so the two STIX files differ.
"""

from __future__ import annotations

import csv
import hashlib
import io
import json
import uuid
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

from app.services.articles.ioc_memory import (
    DEFAULT_EXPIRY_DAYS,
    DEFAULT_HASH_EXPIRY_DAYS,
    DETECTABLE,
    IOC_LABELS,
    PACKAGE_FOLDER,
    PACKAGE_MARKER,
    ExpiryPolicy,
    NeverBlock,
    active_blocklist,
    defang,
    indicator_key,
    known_indicators,
    run_folder_date,
    run_indicators,
)

_MAX_REFERENCES = 5
_CONFIDENCE_SCORE = {"high": 85, "medium": 60}

# The TLP marking definitions fixed by the STIX 2.1 specification (section 7.2.1.4), which Sentinel also points to.
# TLP 2.0 only renamed WHITE to CLEAR and added AMBER+STRICT, which by definition never leaves the organisation.
_STIX_TLP = {
    "CLEAR": ("white", "marking-definition--613f2e26-407d-48c7-9eca-b8e91df99dc9"),
    "GREEN": ("green", "marking-definition--34098fce-860f-48ae-8e50-ebd3cc5e41da"),
    "AMBER": ("amber", "marking-definition--f88d31f6-486f-44da-b317-01333bde0b82"),
    "AMBER+STRICT": ("amber", "marking-definition--f88d31f6-486f-44da-b317-01333bde0b82"),
    "RED": ("red", "marking-definition--5e57c739-391a-4eb3-b6be-7d15ca92d5ed"),
}
_SHAREABLE_WITH_PEERS = {"CLEAR", "GREEN", "AMBER"}
_STIX_HASH_NAMES = {32: "MD5", 40: "SHA-1", 64: "SHA-256", 128: "SHA-512"}
_ECS_HASH_NAMES = {32: "md5", 40: "sha1", 64: "sha256", 128: "sha512"}

# Each query is (label, kind, sources); `values` is the list of indicators. A missing table is skipped (isfuzzy).
_SENTINEL_HUNTS = (
    ("IP addresses", "ip", ("CommonSecurityLog | where DestinationIP in (values) or SourceIP in (values)", "DeviceNetworkEvents | where RemoteIP in (values)", "SigninLogs | where IPAddress in (values)")),
    ("IP ranges", "cidr", ("CommonSecurityLog | where ipv4_is_in_any_range(DestinationIP, values) or ipv4_is_in_any_range(SourceIP, values)", "DeviceNetworkEvents | where ipv4_is_in_any_range(RemoteIP, values)")),
    ("Domains", "domain", ("DnsEvents | where Name in~ (values)", "DeviceNetworkEvents | where RemoteUrl has_any (values)", "CommonSecurityLog | where DestinationHostName in~ (values)")),
    ("URLs", "url", ("DeviceNetworkEvents | where RemoteUrl in~ (values)", "CommonSecurityLog | where RequestURL in~ (values)")),
    ("File hashes", "hash", ("DeviceFileEvents | where SHA256 in~ (values) or SHA1 in~ (values) or MD5 in~ (values)", "DeviceProcessEvents | where SHA256 in~ (values) or SHA1 in~ (values) or MD5 in~ (values)")),
    ("Email addresses", "email", ("EmailEvents | where SenderFromAddress in~ (values) or SenderMailFromAddress in~ (values)",)),
    ("File names", "filetype", ("DeviceFileEvents | where FileName in~ (values)", "DeviceProcessEvents | where FileName in~ (values)")),
    ("File paths", "path", ("DeviceFileEvents | where FolderPath in~ (values)", "DeviceProcessEvents | where FolderPath in~ (values)")),
    ("Registry keys", "registry_key", ("DeviceRegistryEvents | where RegistryKey in~ (values)",)),
)
_KIBANA_HUNTS = (
    ("IP addresses", "ip", ("source.ip", "destination.ip")),
    ("IP ranges", "cidr", ("source.ip", "destination.ip")),
    ("Domains", "domain", ("dns.question.name", "destination.domain", "url.domain")),
    ("URLs", "url", ("url.full", "url.original")),
    ("File hashes", "hash", ("file.hash.md5", "file.hash.sha1", "file.hash.sha256", "process.hash.sha256")),
    ("Email addresses", "email", ("email.from.address",)),
    ("File names", "filetype", ("file.name", "process.name")),
    ("File paths", "path", ("file.path", "process.executable")),
    ("Registry keys", "registry_key", ("registry.path", "registry.key")),
)


def write_ioc_package(
    payload: dict[str, Any],
    run_dir: Path,
    results_root: Path | None,
    *,
    organization: str,
    marking: str,
    never_block: NeverBlock | None = None,
    now: datetime | None = None,
) -> Path:
    """Write the package of a finished run; the run's JSON must already be saved. Returns its folder."""
    now = now or datetime.now(timezone.utc)
    never_block = never_block if never_block is not None else NeverBlock.load()
    memory = payload.get("ioc_memory") if isinstance(payload.get("ioc_memory"), dict) else {}
    policy = ExpiryPolicy(int(memory.get("expiry_days", DEFAULT_EXPIRY_DAYS)), int(memory.get("hash_expiry_days", DEFAULT_HASH_EXPIRY_DAYS)))
    today = run_folder_date(run_dir) or now.date()
    rows = run_rows(payload.get("items"))
    to_load = [row for row in rows if row["load"]]
    blocklist = active_blocklist(known_indicators(results_root), today=today, policy=policy, never_block=never_block)
    folder = run_dir / PACKAGE_FOLDER
    soc, peers = folder / "for_soc", folder / "for_peers"
    soc.mkdir(parents=True, exist_ok=True)

    _write(soc / "iocs.csv", _csv_text(_FULL_COLUMNS, [_full_row(row) for row in rows]), encoding="utf-8-sig")
    _write(soc / "blocklist.csv", _csv_text(_BLOCKLIST_COLUMNS, [[row[column] for column in _BLOCKLIST_COLUMNS] for row in blocklist]))
    _write(soc / "sentinel_import.json", json.dumps(sentinel_import(to_load, marking=marking, now=now), indent=2, ensure_ascii=False))
    _write(soc / "elastic_import.ndjson", "".join(json.dumps(line, ensure_ascii=False) + "\n" for line in elastic_import(to_load, organization=organization, marking=marking, now=now)))
    _write(soc / "hunt_queries.txt", hunt_queries(rows))

    shared = marking in _SHAREABLE_WITH_PEERS
    if shared:
        peers.mkdir(parents=True, exist_ok=True)
        outgoing = [row for row in rows if row["use"] != "review"]
        _write(peers / "iocs_defanged.csv", _csv_text(_PEER_COLUMNS, [_peer_row(row, marking) for row in outgoing]), encoding="utf-8-sig")
        _write(peers / "iocs.stix.json", json.dumps(stix_bundle(outgoing, organization=organization, marking=marking, now=now), indent=2, ensure_ascii=False))
    _write(folder / PACKAGE_MARKER, _readme(today, marking, memory, rows, to_load, blocklist, never_block, policy, shared))
    return folder


def run_rows(items: Any) -> list[dict[str, Any]]:
    """One row per indicator of the run, with every report that names it."""
    rows: dict[tuple[str, str], dict[str, Any]] = {}
    for item, ioc in run_indicators(items):
        row = rows.setdefault(
            indicator_key(ioc),
            {
                "type": str(ioc["type"]),
                "value": str(ioc["value"]),
                "status": str(ioc.get("status") or "new"),
                "first_seen": str(ioc.get("first_seen") or ""),
                "report_count": int(ioc.get("report_count") or 0),
                "use": str(ioc.get("use") or ""),
                "valid_until": str(ioc.get("valid_until") or ""),
                "load": bool(ioc.get("load")),
                "confidence": "",
                "evidence": "",
                "role": "",
                "reports": [],
                "cited": [],
            },
        )
        if ioc.get("confidence") == "high" or not row["confidence"]:
            row["confidence"] = str(ioc.get("confidence") or row["confidence"])
            row["evidence"] = str(ioc.get("evidence") or row["evidence"])
        row["role"] = row["role"] or str(ioc.get("role") or "")
        report = (str(item.get("title") or "Untitled"), str(item.get("url") or ""))
        if report not in row["reports"]:
            row["reports"].append(report)
        if ioc.get("source") and ioc["source"] not in row["cited"]:
            row["cited"].append(str(ioc["source"]))
    return sorted(rows.values(), key=lambda row: (row["status"] != "new", row["type"], row["value"].lower()))


def sentinel_import(rows: list[dict[str, Any]], *, marking: str, now: datetime) -> list[dict[str, Any]]:
    """A plain array of indicators, the shape Sentinel's 'Import using a file' expects for JSON."""
    return [indicator for row in rows if (indicator := _stix_indicator(row, marking=marking, now=now))]


def stix_bundle(rows: list[dict[str, Any]], *, organization: str, marking: str, now: datetime) -> dict[str, Any]:
    """A standard STIX 2.1 bundle: the indicators, who produced them, and the marking definition they cite."""
    identity = {
        "type": "identity",
        "spec_version": "2.1",
        "id": f"identity--{_stable_uuid(organization)}",
        "created": "2026-01-01T00:00:00.000Z",
        "modified": "2026-01-01T00:00:00.000Z",
        "name": organization,
        "identity_class": "organization",
        "sectors": ["financial-services"],
    }
    name, marking_id = _STIX_TLP[marking]
    definition = {
        "type": "marking-definition",
        "spec_version": "2.1",
        "id": marking_id,
        "created": "2017-01-20T00:00:00.000Z",
        "definition_type": "tlp",
        "name": f"TLP:{name.upper()}",
        "definition": {"tlp": name},
    }
    indicators = [indicator for row in rows if row["type"] in DETECTABLE and (indicator := _stix_indicator(row, marking=marking, now=now, created_by=identity["id"]))]
    return {"type": "bundle", "id": f"bundle--{uuid.uuid4()}", "objects": [identity, definition, *indicators]}


def elastic_import(rows: list[dict[str, Any]], *, organization: str, marking: str, now: datetime) -> list[dict[str, Any]]:
    """One flat ECS threat indicator per line, the shape Kibana's file upload reads best.

    An address range is left out: ECS keeps one address per indicator, and the hunting queries cover ranges.
    """
    lines = []
    for row in rows:
        fields = _ecs_value_fields(row)
        if not fields:
            continue
        lines.append(
            {
                "@timestamp": _stamp_time(now),
                "event.kind": "enrichment",
                "event.category": "threat",
                "event.type": "indicator",
                **fields,
                "threat.indicator.confidence": row["confidence"].capitalize() or "Not Specified",
                "threat.indicator.first_seen": _stamp_day(row["first_seen"]),
                "threat.indicator.last_seen": _stamp_time(now),
                "threat.indicator.sightings": row["report_count"],
                "threat.indicator.provider": organization,
                "threat.indicator.marking.tlp": marking or "AMBER+STRICT",
                "threat.indicator.description": _description(row),
                "threat.indicator.reference": row["reports"][0][1],
                "tic.use": row["use"],
                "tic.valid_until": _stamp_day(row["valid_until"]),
            }
        )
    return lines


def hunt_queries(rows: list[dict[str, Any]]) -> str:
    """Ready-to-paste searches for 'were we already hit by this?', covering what this run adds."""
    fresh = [row for row in rows if row["load"] or (row["use"] == "hunt" and row["status"] == "new")]
    by_kind: dict[str, list[str]] = {}
    for row in fresh:
        by_kind.setdefault(row["type"], []).append(row["value"])
    parts = [
        "Hunting queries for the indicators this run adds. They use live values: treat this file as internal.",
        "The table and field names assume Defender and CEF data in Sentinel and ECS data in Elastic; adjust them to your sources.",
        "",
        "=== MICROSOFT SENTINEL (Kusto Query Language, last 30 days) ===",
        "",
    ]
    for label, kind, sources in _SENTINEL_HUNTS:
        values = by_kind.get(kind)
        if values:
            parts += [f"// {label} ({len(values)})", f"let values = dynamic({json.dumps(values, ensure_ascii=False)});", "union isfuzzy=true"]
            parts += [f"    ({source})," for source in sources[:-1]] + [f"    ({sources[-1]})", "| where TimeGenerated > ago(30d)", ""]
    parts += ["=== KIBANA (Kibana Query Language, which is not Sentinel's KQL; set the time range in the picker) ===", ""]
    for label, kind, names in _KIBANA_HUNTS:
        values = by_kind.get(kind)
        if values:
            group = "(" + " or ".join(json.dumps(value, ensure_ascii=False) for value in values) + ")"
            parts += [f"# {label} ({len(values)})", " or ".join(f"{name} : {group}" for name in names), ""]
    if not fresh:
        parts += ["This run adds no indicators to search for.", ""]
    return "\n".join(parts)


_FULL_COLUMNS = ["type", "value", "status", "first_seen", "reports", "use", "confidence", "evidence", "role", "valid_until", "in_load_files", "source_report", "source_url", "cited_report"]
_BLOCKLIST_COLUMNS = ["type", "value", "first_seen", "last_seen", "valid_until", "report_count", "role", "source_url"]
_PEER_COLUMNS = ["tlp", "type", "value_defanged", "first_seen", "reports", "use", "confidence", "role", "valid_until", "source_url", "cited_report"]


def _full_row(row: dict[str, Any]) -> list[Any]:
    title, url = row["reports"][0]
    return [
        row["type"], row["value"], row["status"], row["first_seen"], row["report_count"], row["use"], row["confidence"], row["evidence"], row["role"],
        row["valid_until"], "yes" if row["load"] else "no", title, url, row["cited"][0] if row["cited"] else "",
    ]  # fmt: skip


def _peer_row(row: dict[str, Any], marking: str) -> list[Any]:
    return [
        f"TLP:{marking}", row["type"], defang(row["type"], row["value"]), row["first_seen"], row["report_count"], row["use"], row["confidence"], row["role"],
        row["valid_until"], row["reports"][0][1], row["cited"][0] if row["cited"] else "",
    ]  # fmt: skip


def _stix_indicator(row: dict[str, Any], *, marking: str, now: datetime, created_by: str = "") -> dict[str, Any] | None:
    pattern = _stix_pattern(row["type"], row["value"])
    if not pattern:
        return None
    created = _stamp_day(row["first_seen"])
    labels = ["tic", f"use-{row['use']}"] + ([row["role"].lower().replace(" ", "-")] if row["role"] else [])
    indicator = {
        "type": "indicator",
        "spec_version": "2.1",
        "id": f"indicator--{_stable_uuid(':'.join(indicator_key(row)))}",
        "created": created,
        "modified": max(created, _stamp_time(now)),
        "name": f"{IOC_LABELS[row['type']]} {defang(row['type'], row['value'])}",
        "description": _description(row),
        "indicator_types": ["malicious-activity"],
        "pattern": pattern,
        "pattern_type": "stix",
        "pattern_version": "2.1",
        "valid_from": created,
        "valid_until": _stamp_day(row["valid_until"]),
        "confidence": _CONFIDENCE_SCORE.get(row["confidence"], 50),
        "labels": labels,
        "external_references": [{"source_name": urlparse(url).hostname or "report", "description": title[:200], "url": url} for title, url in row["reports"][:_MAX_REFERENCES] if url],
    }
    if created_by:
        indicator["created_by_ref"] = created_by
    if marking in _STIX_TLP:
        indicator["object_marking_refs"] = [_STIX_TLP[marking][1]]
    return indicator


def _stable_uuid(seed: str) -> uuid.UUID:
    """The same value always gets the same ID, so importing it again updates it instead of adding a copy.

    STIX asks for the UUIDv4 form on these objects, and a strict importer may refuse another version.
    """
    return uuid.UUID(bytes=hashlib.sha256(f"tic-indicator:{seed}".encode("utf-8")).digest()[:16], version=4)


def _stix_pattern(kind: str, value: str) -> str:
    escaped = value.replace("\\", "\\\\").replace("'", "\\'")
    if kind in {"ip", "cidr"}:
        return f"[{'ipv6-addr' if ':' in value else 'ipv4-addr'}:value = '{escaped}']"
    if kind == "domain":
        return f"[domain-name:value = '{escaped}']"
    if kind == "url":
        return f"[url:value = '{escaped}']"
    if kind == "email":
        return f"[email-addr:value = '{escaped}']"
    if kind == "hash" and len(value) in _STIX_HASH_NAMES:
        return f"[file:hashes.'{_STIX_HASH_NAMES[len(value)]}' = '{escaped}']"
    return ""


def _ecs_value_fields(row: dict[str, Any]) -> dict[str, str]:
    kind, value = row["type"], row["value"]
    if kind == "ip":
        return {"threat.indicator.type": "ipv6-addr" if ":" in value else "ipv4-addr", "threat.indicator.ip": value}
    if kind == "domain":
        return {"threat.indicator.type": "domain-name", "threat.indicator.url.domain": value}
    if kind == "url":
        return {"threat.indicator.type": "url", "threat.indicator.url.full": value}
    if kind == "email":
        return {"threat.indicator.type": "email-addr", "threat.indicator.email.address": value}
    if kind == "hash" and len(value) in _ECS_HASH_NAMES:
        return {"threat.indicator.type": "file", f"threat.indicator.file.hash.{_ECS_HASH_NAMES[len(value)]}": value}
    return {}


def _description(row: dict[str, Any]) -> str:
    title = row["reports"][0][0]
    purpose = f"{row['role']}. " if row["role"] else ""
    count = row["report_count"]
    return f"{purpose}Named in {count} report{'' if count == 1 else 's'} since {row['first_seen']}, including: {title}"


def _readme(today: date, marking: str, memory: dict[str, Any], rows: list[dict[str, Any]], to_load: list[dict[str, Any]], blocklist: list[dict[str, Any]], never_block: NeverBlock, policy: ExpiryPolicy, shared: bool) -> str:
    label = f"TLP:{marking}" if marking else "not set (treat as internal)"
    lines = [
        f"TIC indicator package: articles run of {today.isoformat()}",
        f"Marking: {label}",
        "",
        f"This run names {len(rows)} indicators: {memory.get('new', 0)} new and {memory.get('seen_before', 0)} seen in earlier runs.",
        f"{len(to_load)} still need loading. {memory.get('expired_since_last_run', 0)} went stale since the last run. {memory.get('withheld', 0)} are withheld by the never-block list.",
        f"IP addresses, domains and URLs expire {policy.days} days after a report last named them, file hashes after {policy.hash_days} days.",
        "",
    ]
    if not len(never_block):
        lines += [
            "WARNING: the never-block list (config/ioc_never_block.txt) is empty. Add the bank's own domains and address",
            "ranges and key partners before anyone loads blocklist.csv.",
            "",
        ]
    lines += [
        "FOR THE SOC: for_soc/ (live values, internal only)",
        f"  sentinel_import.json   {len(to_load)} new or renewed indicators. Sentinel: Threat intelligence > Import > Import using a file",
        "                         > JSON. Each one expires by itself through its valid_until date.",
        "  elastic_import.ndjson  The same indicators, except IP ranges. Kibana: Upload a file, into an index such as tic-iocs-<date>,",
        "                         then point an indicator match rule at tic-iocs-*. Filter on tic.valid_until to honour expiry.",
        f"  blocklist.csv          The complete current list ({len(blocklist)}): high-confidence IPs, domains, URLs and hashes across all runs,",
        "                         with stale ones removed. Replace the previous list; do not append.",
        "  hunt_queries.txt       Searches for 'were we already hit by this?', for Sentinel and Kibana.",
        "  iocs.csv               Every indicator of this run with its status, reports and suggested use:",
        "                         block = strong evidence, suitable for blocking; detect = alert only; hunt = search for it;",
        "                         review = on the never-block list, so a person should look at why a report names it.",
        "",
        "If a run's files were not imported, import that run's folder too. Importing a file twice is safe in Sentinel, which",
        "updates the indicator; in Elastic it adds copies. blocklist.csv is always complete.",
        "",
    ]
    if shared:
        lines += [
            "FOR PEER BANKS: for_peers/ (attach to the email together with articles.pdf)",
            "  iocs_defanged.csv      Every indicator except withheld ones, defanged so it is safe in an email. No internal context.",
            "  iocs.stix.json         Standard STIX 2.1 bundle of the IPs, domains, URLs, hashes and emails. STIX patterns need live",
            "                         values, so a mail filter may hold it back; if so, send the CSV and PDF alone.",
            "",
        ]
    else:
        lines += [f"Nothing is prepared for peer banks: {label} does not allow sharing outside the organisation.", ""]
    return "\n".join(lines)


def _csv_text(header: list[str], rows: list[list[Any]]) -> str:
    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerow(header)
    writer.writerows([_safe_cell(cell) for cell in row] for row in rows)
    return buffer.getvalue()


def _safe_cell(value: Any) -> str:
    """Values come from web pages, and a spreadsheet runs a cell starting with one of these as a formula."""
    text = str(value)
    return "'" + text if text[:1] in {"=", "+", "-", "@", "\t", "\r"} else text


def _stamp_time(moment: datetime) -> str:
    return moment.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")


def _stamp_day(day: str) -> str:
    return f"{date.fromisoformat(day).isoformat()}T00:00:00.000Z"


def _write(path: Path, content: str, *, encoding: str = "utf-8") -> None:
    path.write_text(content, encoding=encoding, newline="")
