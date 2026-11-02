"""What TIC already knows about each indicator, read back from the stored results of earlier runs.

Reports keep listing every indicator they name. This adds context (new or seen before, since when, in how
many reports), decides how each one may be used and when it goes stale, and works out what the SOC still
has to load, so the same values are not imported run after run. Nothing is stored outside the run folders.
"""

from __future__ import annotations

import ipaddress
import json
import re
from dataclasses import dataclass, field
from datetime import date, timedelta
from pathlib import Path
from typing import Any, Iterator
from urllib.parse import urlparse

from app.services.articles.ioc_evidence import is_excluded_value

DEFAULT_EXPIRY_DAYS = 90
DEFAULT_HASH_EXPIRY_DAYS = 365
# A value named again this long after it was last loaded goes back in the load files, to extend its expiry there.
RENEW_AFTER_DAYS = 30
PACKAGE_FOLDER = "iocs"
# Written last, so its presence means the load files of that run really exist.
PACKAGE_MARKER = "README.txt"

IOC_LABELS = {
    "ip": "IP address",
    "cidr": "IP range",
    "domain": "Domain",
    "url": "URL",
    "hash": "File hash",
    "email": "Email",
    "filetype": "File name",
    "path": "File path",
    "registry_key": "Registry key",
    "package": "Package",
    "wallet": "Crypto wallet",
    "mutex": "Mutex",
}
BLOCKABLE = frozenset({"ip", "cidr", "domain", "url", "hash"})
DETECTABLE = BLOCKABLE | {"email"}
_CONFIDENCE_RANK = {"": 0, "medium": 1, "high": 2}
_NEVER_BLOCK_FILE = Path(__file__).resolve().parents[3] / "config" / "ioc_never_block.txt"


@dataclass
class KnownIndicator:
    """One indicator across every stored run."""

    kind: str
    value: str
    first_seen: str
    last_seen: str
    reports: set[str] = field(default_factory=set)
    confidence: str = ""  # stays "" when only runs older than the evidence rules named it
    loaded_on: str = ""
    role: str = ""
    source_url: str = ""


@dataclass(frozen=True)
class ExpiryPolicy:
    """Attackers abandon addresses and domains within weeks; a file hash keeps identifying the same file."""

    days: int = DEFAULT_EXPIRY_DAYS
    hash_days: int = DEFAULT_HASH_EXPIRY_DAYS

    def valid_until(self, kind: str, last_seen: date) -> date:
        return last_seen + timedelta(days=self.hash_days if kind == "hash" else self.days)


class NeverBlock:
    """Values that must never be blocked: the bank's own domains and ranges, partners, confirmed false positives.

    A match stays visible to the SOC for review but is left out of everything that could be loaded or shared.
    """

    def __init__(self, lines: list[str] | tuple[str, ...] = ()) -> None:
        self.exact: set[str] = set()
        self.networks: list[Any] = []
        for raw in lines:
            line = raw.split("#", 1)[0].strip().lower()
            if not line:
                continue
            try:
                self.networks.append(ipaddress.ip_network(line, strict=False))
            except ValueError:
                self.exact.add(line)

    @classmethod
    def load(cls, path: Path | None = None) -> "NeverBlock":
        try:
            return cls((path or _NEVER_BLOCK_FILE).read_text(encoding="utf-8").splitlines())
        except OSError:
            return cls()

    def __len__(self) -> int:
        return len(self.exact) + len(self.networks)

    def matches(self, kind: str, value: str) -> bool:
        lowered = value.lower()
        if lowered in self.exact:
            return True
        if kind in {"ip", "cidr"}:
            try:
                network = ipaddress.ip_network(lowered, strict=False)
            except ValueError:
                return False
            return any(network.version == other.version and network.overlaps(other) for other in self.networks)
        host = _host_of(kind, lowered)
        labels = host.rstrip(".").split(".") if host else []
        return any(".".join(labels[index:]) in self.exact for index in range(len(labels)))


def indicator_key(ioc: dict[str, Any]) -> tuple[str, str]:
    return str(ioc["type"]), str(ioc["value"]).lower()


def run_indicators(items: Any) -> Iterator[tuple[dict[str, Any], dict[str, Any]]]:
    """(article, indicator) for every indicator of a run's real articles."""
    for item in items if isinstance(items, list) else []:
        if not isinstance(item, dict) or str(item.get("source") or "").endswith("_stub"):
            continue
        for ioc in item.get("iocs") or []:
            if isinstance(ioc, dict) and ioc.get("type") in IOC_LABELS and ioc.get("value"):
                yield item, ioc


def intended_use(kind: str, confidence: str) -> str:
    """block: strong evidence, suitable for blocking. detect: alert only. hunt: search for it; too weak to match automatically."""
    if kind not in DETECTABLE:
        return "hunt"
    return "block" if kind in BLOCKABLE and confidence == "high" else "detect"


def run_folder_date(run_dir: Path | None) -> date | None:
    """A run's date as its results folder shows it (<YYYYMMDD>/<HHMMSS>)."""
    return _folder_date(run_dir.parent.name) if run_dir is not None else None


def known_indicators(results_root: Path | None, *, exclude_dir: Path | None = None) -> dict[tuple[str, str], KnownIndicator]:
    """Every indicator in the finished article runs, oldest run first."""
    known: dict[tuple[str, str], KnownIndicator] = {}
    if results_root is None:
        return known
    for path in sorted((results_root / "articles").glob("*/*/articles.json")):
        day = _folder_date(path.parent.parent.name)
        if day is None or (exclude_dir is not None and path.parent == exclude_dir):
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        packaged = (path.parent / PACKAGE_FOLDER / PACKAGE_MARKER).exists()
        for item, ioc in run_indicators(data.get("items")):
            _add_sighting(known, item, ioc, day.isoformat(), loaded=packaged and bool(ioc.get("load")))
    return known


def remember_iocs(
    items: Any,
    results_root: Path | None,
    *,
    today: date,
    exclude_dir: Path | None = None,
    policy: ExpiryPolicy | None = None,
    never_block: NeverBlock | None = None,
) -> dict[str, Any]:
    """Annotate each indicator in `items` in place with what is known about it; returns the run's counts."""
    policy = policy or ExpiryPolicy()
    never_block = never_block if never_block is not None else NeverBlock.load()
    earlier = known_indicators(results_root, exclude_dir=exclude_dir)
    current: dict[tuple[str, str], KnownIndicator] = {}
    for item, ioc in run_indicators(items):
        _add_sighting(current, item, ioc, today.isoformat(), loaded=False)
    for _item, ioc in run_indicators(items):
        key = indicator_key(ioc)
        before = earlier.get(key)
        kind, value = key[0], str(ioc["value"])
        withheld = never_block.matches(kind, value)
        use = "review" if withheld else intended_use(kind, _better(before.confidence if before else "", current[key].confidence))
        ioc["status"] = "seen_before" if before else "new"
        ioc["first_seen"] = before.first_seen if before else today.isoformat()
        ioc["report_count"] = len((before.reports if before else set()) | current[key].reports)
        ioc["use"] = use
        ioc["valid_until"] = policy.valid_until(kind, today).isoformat()
        ioc["load"] = use in {"block", "detect"} and _still_to_load(before, today)
    rows = {indicator_key(ioc): ioc for _item, ioc in run_indicators(items)}
    return {
        "new": sum(1 for ioc in rows.values() if ioc["status"] == "new"),
        "seen_before": sum(1 for ioc in rows.values() if ioc["status"] == "seen_before"),
        "to_load": sum(1 for ioc in rows.values() if ioc["load"]),
        "withheld": sum(1 for ioc in rows.values() if ioc["use"] == "review"),
        "expired_since_last_run": _expired_since_last_run(earlier, current, today, policy),
        "expiry_days": policy.days,
        "hash_expiry_days": policy.hash_days,
        "never_block_entries": len(never_block),
    }


def active_blocklist(known: dict[tuple[str, str], KnownIndicator], *, today: date, policy: ExpiryPolicy, never_block: NeverBlock) -> list[dict[str, Any]]:
    """Everything that may be blocked today, across all runs.

    Stored runs are re-checked against today's hard exclusions and never-block list, which grow over time.
    Values only named in runs older than the evidence rules were never screened, so they do not qualify.
    """
    rows = []
    for entry in known.values():
        until = policy.valid_until(entry.kind, date.fromisoformat(entry.last_seen))
        if intended_use(entry.kind, entry.confidence) != "block" or until < today:
            continue
        if is_excluded_value(entry.kind, entry.value) or never_block.matches(entry.kind, entry.value):
            continue
        rows.append(
            {
                "type": entry.kind,
                "value": entry.value,
                "first_seen": entry.first_seen,
                "last_seen": entry.last_seen,
                "valid_until": until.isoformat(),
                "report_count": len(entry.reports),
                "role": entry.role,
                "source_url": entry.source_url,
            }
        )
    return sorted(rows, key=lambda row: (row["type"], row["value"].lower()))


def defang(kind: str, value: str) -> str:
    """The form used wherever an indicator is shown or emailed: it cannot be clicked or trip a mail filter."""
    if kind == "url":
        scheme, separator, rest = value.partition("://")
        if not separator:
            return value.replace(".", "[.]")
        return f"{re.sub('^http', 'hxxp', scheme, flags=re.IGNORECASE)}://{rest.replace('://', '[://]').replace('.', '[.]')}"
    if kind == "domain":
        return value.replace(".", "[.]")
    if kind in {"ip", "cidr"}:
        return value.replace(":", "[:]") if ":" in value else value.replace(".", "[.]")
    if kind == "email":
        local, _at, domain = value.partition("@")
        return f"{local}[@]{domain.replace('.', '[.]')}"
    return value


def _add_sighting(known: dict[tuple[str, str], KnownIndicator], item: dict[str, Any], ioc: dict[str, Any], day: str, *, loaded: bool) -> None:
    key = indicator_key(ioc)
    entry = known.get(key)
    if entry is None:
        entry = known[key] = KnownIndicator(kind=key[0], value=str(ioc["value"]), first_seen=day, last_seen=day)
    entry.last_seen = day
    entry.confidence = _better(entry.confidence, str(ioc.get("confidence") or ""))
    entry.role = entry.role or str(ioc.get("role") or "")
    url = str(item.get("url") or "")
    entry.source_url = entry.source_url or url
    if url:
        entry.reports.add(url)
    if loaded:
        entry.loaded_on = day


def _still_to_load(before: KnownIndicator | None, today: date) -> bool:
    """Never in a load file yet, or last loaded long enough ago that its expiry there needs extending."""
    if before is None or not before.loaded_on:
        return True
    return (today - date.fromisoformat(before.loaded_on)).days >= RENEW_AFTER_DAYS


def _expired_since_last_run(earlier: dict[tuple[str, str], KnownIndicator], current: dict[tuple[str, str], KnownIndicator], today: date, policy: ExpiryPolicy) -> int:
    """Indicators still valid at the previous run that have since gone stale and were not named again."""
    if not earlier:
        return 0
    previous_run = max(date.fromisoformat(entry.last_seen) for entry in earlier.values())
    count = 0
    for key, entry in earlier.items():
        if key in current or not entry.confidence or entry.kind not in DETECTABLE:
            continue
        if previous_run <= policy.valid_until(entry.kind, date.fromisoformat(entry.last_seen)) < today:
            count += 1
    return count


def _better(left: str, right: str) -> str:
    return left if _CONFIDENCE_RANK.get(left, 0) >= _CONFIDENCE_RANK.get(right, 0) else right


def _host_of(kind: str, lowered: str) -> str:
    if kind == "domain":
        return lowered
    if kind == "email":
        return lowered.partition("@")[2]
    if kind == "url":
        try:
            return urlparse(lowered).hostname or ""
        except ValueError:
            return ""
    return ""


def _folder_date(name: str) -> date | None:
    if len(name) != 8 or not name.isdigit():
        return None
    try:
        return date(int(name[:4]), int(name[4:6]), int(name[6:8]))
    except ValueError:
        return None
