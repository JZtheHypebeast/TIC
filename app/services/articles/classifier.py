"""Classification and IOC extraction for article records."""

from __future__ import annotations

import ipaddress
import re
from bisect import bisect_left
from functools import lru_cache
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

from app.services.articles.ioc_evidence import SANDBOX_HOSTS, IocScreen


def classify_article(
    text: str,
    weights_by_label: dict[str, dict[str, float]] | None = None,
    *,
    min_score: float = 1.5,
) -> tuple[str, float, list[str]]:
    """Classify an article using configurable weighted keyword scoring."""
    lowered = text.lower()
    if not weights_by_label:
        weights_by_label = {
            "active_exploitation": {"actively exploited": 6.0, "in the wild": 6.0, "exploitation": 4.0},
            "malware_campaign": {"ransomware": 5.0, "malware": 4.0, "botnet": 4.0, "campaign": 3.0},
            "vulnerability": {"cve-": 4.0, "vulnerability": 3.0, "patch": 2.0, "advisory": 2.0},
        }

    best_label = "informational"
    best_score = 0.0
    best_reasons: list[str] = []
    for label, label_weights in weights_by_label.items():
        score = 0.0
        reasons: list[str] = []
        for term, weight in label_weights.items():
            if _contains_term(lowered, term):
                score += float(weight)
                reasons.append(term)
        if score > best_score:
            best_label = label
            best_score = score
            best_reasons = reasons

    if best_score < float(min_score):
        return "informational", 0.0, []
    return best_label, round(best_score, 2), best_reasons[:8]


def compute_priority(score: float, thresholds: dict[str, float] | None = None) -> str:
    """Map numeric article score into low/medium/high priority."""
    if not thresholds:
        thresholds = {"high": 8.0, "medium": 4.0}
    high = float(thresholds.get("high", 8.0))
    medium = float(thresholds.get("medium", 4.0))
    if score >= high:
        return "high"
    if score >= medium:
        return "medium"
    return "low"


_DEFANG_RE = re.compile(
    r"(?P<scheme>\bh(?:xx|XX|xX|Xx)p(?=s?(?::|\[)))"
    r"|(?P<sep>\[:\]//|\[://\]|\[:/{1,2}\]/?)"
    r"|(?P<dot>[ \t]?(?:\[\.\]|\(\.\)|\{\.\}|\[dot\]|\(dot\)|\{dot\})[ \t]?)"
    r"|(?P<at>\[@\]|\(@\)|\[at\]|\(at\))",
    re.IGNORECASE,
)
_DEFANG_REPLACEMENTS = {"scheme": "http", "sep": "://", "dot": ".", "at": "@"}
_URL_RE = re.compile(r"https?://[^\s<>'\"\]\)]+", re.IGNORECASE)
_IPV4_RE = re.compile(r"(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?!\d|\.\d)")
_IPV6_RE = re.compile(r"(?<![\w:.])(?=[0-9A-Fa-f:]*::?[0-9A-Fa-f]*:)[0-9A-Fa-f:]{6,39}(?![\w:])")
_EMAIL_RE = re.compile(r"(?<![\w.+-])[A-Za-z0-9._%+-]{1,64}@([A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+)\b")
# Not inside a longer dotted token, but a leading "." after "/" or a space is a hidden file (/tmp/.cache.log).
_DOMAIN_RE = re.compile(r"(?<![\w@-])(?<!\w\.)([A-Za-z0-9][A-Za-z0-9-]{0,62}(?:\.[A-Za-z0-9-]{1,63})+)(?![\w-])")
_HASH_RE = re.compile(r"\b[a-fA-F0-9]{32,128}\b")
_DOTTED_NUMBER_RE = re.compile(r"(?<![\d.])\d+(?:\.\d+){2,}(?![\d.])")
# Words directly before a dotted number that mark it as a software version rather than an address.
_VERSION_CUE_RE = re.compile(
    r"(?:\bversions?|\bv|\breleases?|\bbuild|\bfirmware|\bkernel|\bpatch(?:ed)?|\bupdated?|\bupgraded?|\bfixed in|\bprior to|\bbefore|\bthrough)\W{0,3}$",
    re.IGNORECASE,
)
# Words near an address that confirm it is network infrastructure.
_IP_CUE_RE = re.compile(r"\b(?:ip|ipv4|c2|c&c|server|address|host|connects?|beacon\w*|callback|port|resolv\w*|infrastructure|scann\w*)\b", re.IGNORECASE)
_COMMIT_CONTEXT_RE = re.compile(r"(?:/commits?/|/tree/|/blob/|\bcommit\s*(?:id|hash|sha)?\s*[:#]?\s*)$", re.IGNORECASE)
HASH_ALGORITHMS = {32: "md5", 40: "sha1", 56: "sha224", 64: "sha256", 96: "sha384", 128: "sha512"}


def refang(text: str) -> tuple[str, list[int]]:
    """Undo common defanging (hxxp, [.], (.), {.}, [dot], [:]//, [@]).

    Returns the refanged text and the sorted output offsets where a replacement happened, so callers
    can tell which values the author defanged on purpose.
    """
    pieces: list[str] = []
    marks: list[int] = []
    size = 0
    last = 0
    for match in _DEFANG_RE.finditer(text):
        chunk = text[last : match.start()]
        pieces.append(chunk)
        size += len(chunk)
        replacement = _DEFANG_REPLACEMENTS[match.lastgroup or "dot"]
        marks.append(size)
        pieces.append(replacement)
        size += len(replacement)
        last = match.end()
    pieces.append(text[last:])
    return "".join(pieces), marks


def _is_commit_id(text: str, start: int) -> bool:
    """Version-control commit IDs share the SHA1 shape but are not file hashes."""
    return bool(_COMMIT_CONTEXT_RE.search(text[max(0, start - 40) : start]))


def _touches(marks: list[int], start: int, end: int) -> bool:
    """Return True when any defang replacement offset falls inside [start, end]."""
    index = bisect_left(marks, start)
    return index < len(marks) and marks[index] <= end


def extract_iocs(text: str, source_urls: list[str] | None = None, rejected: list[dict[str, str]] | None = None) -> list[dict[str, str]]:
    """Extract the article's indicators of compromise; only values with evidence behind them are returned.

    Values that look like indicators but were dropped are appended to `rejected` with the reason.
    """
    if not text:
        return []

    text, defang_marks = refang(text)
    source_domains = _collect_source_domains(source_urls or [])

    found: list[dict[str, str]] = []
    url_spans: list[tuple[int, int, bool]] = []
    for match in _URL_RE.finditer(text):
        raw = match.group(0).rstrip(").,;:!?'\"")
        url_value = _normalize_url_ioc(raw)
        if not url_value or not _valid_host(_normalize_domain(url_value)):
            continue
        url_spans.append((match.start(), match.start() + len(raw), _touches(defang_marks, match.start(), match.start() + len(raw))))
        if _url_is_source(url_value, source_domains):
            continue
        found.append({"type": "url", "value": url_value})

    def in_url(start: int, end: int) -> tuple[bool, bool]:
        """(inside a URL, inside a defanged URL)."""
        for url_start, url_end, defanged in url_spans:
            if url_start <= start and end <= url_end:
                return True, defanged
        return False, False

    ip_occurrences: list[tuple[int, int, str]] = []
    for match in _IPV4_RE.finditer(text):
        value = match.group(0)
        try:
            ipaddress.IPv4Address(value)
        except ValueError:
            continue
        cidr = re.match(r"/(\d{1,2})\b", text[match.end() : match.end() + 4])
        if cidr and int(cidr.group(1)) <= 32:
            found.append({"type": "cidr", "value": str(ipaddress.ip_network(f"{value}/{cidr.group(1)}", strict=False))})
            continue
        defanged = _touches(defang_marks, match.start(), match.end()) or in_url(match.start(), match.end())[1]
        if not defanged and _looks_like_version_number(text, match.start(), match.end()):
            continue
        ip_occurrences.append((match.start(), match.end(), value))
    for idx, (start, end, value) in enumerate(ip_occurrences):
        next_start = ip_occurrences[idx + 1][0] if idx + 1 < len(ip_occurrences) else None
        found.append(
            {
                "type": "ip",
                "value": value,
                "ip_scope": _ip_scope(value),
                "details": _extract_ip_details(text, start, end, next_start),
            }
        )
    for match in _IPV6_RE.finditer(text):
        try:
            address = ipaddress.IPv6Address(match.group(0))
        except ValueError:
            continue
        if address.is_unspecified or address.is_loopback:
            continue
        found.append({"type": "ip", "value": str(address), "ip_scope": _ip_scope(str(address))})
    for match in _EMAIL_RE.finditer(text):
        domain = match.group(1).lower()
        if _valid_host(domain) and domain not in source_domains:
            found.append({"type": "email", "value": match.group(0).lower()})
    found.extend(_extract_package_iocs(text))
    found.extend(_extract_registry_iocs(text))
    found.extend(_extract_mutex_iocs(text))
    found.extend(_extract_campaign_id_iocs(text))
    found.extend(_extract_k8s_artifacts(text))
    found.extend(_extract_path_iocs(text))
    found.extend(_extract_wallet_iocs(text))
    hash_matches = list(_HASH_RE.finditer(text))
    for idx, match in enumerate(hash_matches):
        normalized = match.group(0).lower()
        if len(normalized) in HASH_ALGORITHMS:
            if _is_wrapped_hash_fragment(text, match.start(), match.end()):
                continue
            if _is_commit_id(text, match.start()):
                continue
            if _is_identifier_fragment(text, match.start(), match.end()):
                continue
            if in_url(match.start(), match.end())[0] and not _in_sandbox_link(text, match.start()):
                continue  # URL tokens, tracking ids and the like; only a sandbox link names a file by its hash
            next_start = hash_matches[idx + 1].start() if idx + 1 < len(hash_matches) else None
            found.append(
                {
                    "type": "hash",
                    "value": normalized,
                    "algorithm": HASH_ALGORITHMS[len(normalized)],
                    "context": _extract_hash_context(text, match.start(), match.end(), next_start=next_start),
                }
            )
    separated_hashes = _extract_separated_hashes(text)
    for idx, (value, start, end) in enumerate(separated_hashes):
        if _is_commit_id(text, start):
            continue
        next_start = separated_hashes[idx + 1][1] if idx + 1 < len(separated_hashes) else None
        found.append(
            {
                "type": "hash",
                "value": value,
                "algorithm": HASH_ALGORITHMS[len(value)],
                "context": _extract_hash_context(text, start, end, next_start=next_start),
            }
        )
    for match in _DOMAIN_RE.finditer(text):
        token = match.group(1)
        value = _normalize_domain_ioc(token)
        if not value:
            continue
        if value.startswith("www."):
            value = value[4:]
        inside_url, url_defanged = in_url(match.start(1), match.end(1))
        defanged = url_defanged or _touches(defang_marks, match.start(1), match.end(1))
        if value in KNOWN_SOFTWARE_NAMES:
            continue
        if not inside_url and text[max(0, match.start(1) - 1) : match.start(1)] in {"/", "\\"}:
            if _looks_like_filename(value):
                found.append({"type": "filetype", "value": value, "context": _extract_file_context(text, value)})
            continue  # a path component such as /rootfs.rw/ is neither a host nor, on its own, a file
        if text[match.end(1) : match.end(1) + 1] == "(":
            continue  # a call such as express.json() is code, not a file or host
        if _looks_like_filename(value):
            if inside_url or _looks_like_product_filename(token):
                continue  # URL path segments duplicate the URL IOC; "Node.js"-style names are products
            found.append({"type": "filetype", "value": value, "context": _extract_file_context(text, value)})
            continue
        if not _valid_host(value):
            continue
        if _looks_like_code_token(value):
            continue
        if _looks_like_false_domain_token(value, text, match.start(1), match.end(1)):
            continue
        if not defanged and token != token.lower():
            continue  # "ASP.NET", "Z.AI", "X.Org" or a run-together sentence ("attack.Microsoft"), not a written domain
        if value not in source_domains:
            found.append({"type": "domain", "value": value})

    deduped: list[dict[str, str]] = []
    seen: set[tuple[str, str]] = set()
    for item in found:
        key = (item["type"], item["value"])
        if key in seen:
            # Keep first seen record, unless new one has richer deterministic context.
            if item["type"] == "hash":
                for existing in deduped:
                    if existing.get("type") == item["type"] and existing.get("value") == item["value"]:
                        if len(str(item.get("context") or "")) > len(str(existing.get("context") or "")):
                            existing["context"] = str(item.get("context") or "")
                        break
            elif item["type"] == "ip":
                for existing in deduped:
                    if existing.get("type") == item["type"] and existing.get("value") == item["value"]:
                        if len(str(item.get("details") or "")) > len(str(existing.get("details") or "")):
                            existing["details"] = str(item.get("details") or "")
                        break
            continue
        seen.add(key)
        deduped.append(item)
    kept, dropped = IocScreen(text, defang_marks, source_domains).screen(deduped)
    if rejected is not None:
        rejected.extend(dropped)
    return kept


def ioc_boost_score(iocs: list[dict[str, Any]], boosts: dict[str, float] | None = None) -> float:
    """Compute configurable score boost from extracted IOC types."""
    if not iocs:
        return 0.0
    if not boosts:
        boosts = {"hash": 0.8, "ip": 0.6, "url": 0.3, "domain": 0.2, "email": 0.2}
    total = 0.0
    for item in iocs:
        if not isinstance(item, dict):
            continue
        ioc_type = str(item.get("type") or "").lower()
        if ioc_type in boosts:
            total += float(boosts[ioc_type])
    return round(total, 2)


def _contains_term(lowered_text: str, term: str) -> bool:
    """Check term match with lightweight word boundary handling."""
    normalized = term.strip().lower()
    if not normalized:
        return False
    if re.search(r"[A-Za-z0-9]", normalized):
        pattern = r"(?<![a-z0-9])" + re.escape(normalized) + r"(?![a-z0-9])"
        return re.search(pattern, lowered_text) is not None
    return normalized in lowered_text


def _collect_source_domains(source_urls: list[str]) -> set[str]:
    """Collect normalized source domains used for IOC suppression."""
    out: set[str] = set()
    for raw in source_urls:
        if not raw:
            continue
        domain = _normalize_domain(raw)
        if domain:
            out.add(domain)
    return out


def _normalize_domain(value: str) -> str:
    """Normalize raw URL/domain string into bare lowercased host."""
    text = value.strip()
    if not text:
        return ""
    if "://" not in text:
        text = f"https://{text}"
    try:
        host = (urlparse(text).netloc or "").lower().strip()
    except ValueError:
        return ""
    if ":" in host:
        host = host.split(":", 1)[0]
    if host.startswith("www."):
        host = host[4:]
    return host


def _url_is_source(url: str, source_domains: set[str]) -> bool:
    """Return True when URL points to article source host."""
    host = _normalize_domain(url)
    return bool(host and host in source_domains)


def _normalize_url_ioc(value: str) -> str:
    """Normalize URL IOC value and discard malformed fragments."""
    candidate = value.strip()
    if not candidate:
        return ""
    candidate = candidate.replace("[.]", ".")
    candidate = candidate.rstrip("[")
    if not candidate.startswith(("http://", "https://")):
        return ""
    try:
        parsed = urlparse(candidate)
    except ValueError:
        return ""
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        return ""
    host = parsed.netloc.split(":", 1)[0].lower()
    if "." not in host:
        return ""
    return candidate


def _normalize_domain_ioc(value: str) -> str:
    """Normalize domain-like IOC values including defanged notation."""
    candidate = value.strip().lower().replace("[.]", ".")
    candidate = candidate.strip(").,;:!?'\"[]{}<>")
    if candidate.startswith("www."):
        candidate = candidate[4:]
    if "://" in candidate:
        candidate = _normalize_domain(candidate)
    if not candidate or "." not in candidate:
        return ""
    labels = candidate.split(".")
    if any(not label for label in labels):
        return ""
    tld = labels[-1]
    if not tld.isalpha() or len(tld) < 2:
        return ""
    return candidate


def _extract_separated_hashes(text: str) -> list[tuple[str, int, int]]:
    """Extract hashes written as byte pairs (ab:cd:ef) or wrapped over two lines, preserving offsets.

    Hyphens and line breaks are not separators: "8-4-4-4-12" is a UUID, and two complete hashes on
    consecutive lines are two hashes, not one longer hash.
    """
    pattern = re.compile(r"\b[A-Fa-f0-9]{2}(?P<sep>[: ])[A-Fa-f0-9]{2}(?:(?P=sep)[A-Fa-f0-9]{2}){14,62}\b")
    out: list[tuple[str, int, int]] = []
    seen: set[tuple[str, int]] = set()
    for match in pattern.finditer(text):
        raw = match.group(0)
        compact = re.sub(r"[^A-Fa-f0-9]", "", raw).lower()
        if len(compact) in HASH_ALGORITHMS:
            key = (compact, match.start())
            if key not in seen:
                out.append((compact, match.start(), match.end()))
                seen.add(key)

    # Narrow table columns break one hash with a space ("32D0C3300825B0BB991C 4A8F1E6244F0AD2DA989").
    for match in re.finditer(r"(?<![A-Fa-f0-9])([A-Fa-f0-9]{8,64}) ([A-Fa-f0-9]{8,64})(?![A-Fa-f0-9])", text):
        left, right = match.group(1), match.group(2)
        combined = (left + right).lower()
        if len(combined) in HASH_ALGORITHMS and len(left) not in HASH_ALGORITHMS and len(right) not in HASH_ALGORITHMS:
            key = (combined, match.start())
            if key not in seen:
                out.append((combined, match.start(), match.end()))
                seen.add(key)

    # Fallback for table rows where one hash is split across two wrapped lines.
    lines = text.splitlines(keepends=True)
    offsets: list[int] = []
    cursor = 0
    for line in lines:
        offsets.append(cursor)
        cursor += len(line)

    chunk_re = re.compile(r"[A-Fa-f0-9]{16,128}")
    for idx, line in enumerate(lines):
        for match in chunk_re.finditer(line):
            part1 = match.group(0)
            if len(part1) >= 64:
                continue
            # First half must consume rest of line (except whitespace).
            if line[match.end() :].strip():
                continue
            # If previous line already ended with hex and this line starts with hex,
            # this line is likely a continuation half, not a new first half.
            if idx > 0 and match.start() == 0:
                prev_tail = re.search(r"([A-Fa-f0-9]{8,})\s*$", lines[idx - 1])
                if prev_tail:
                    continue
            if idx + 1 >= len(lines):
                continue
            next_line = lines[idx + 1]
            next_match = re.match(r"\s*([A-Fa-f0-9]{8,128})", next_line)
            if not next_match:
                continue
            part2 = next_match.group(1)
            combined = (part1 + part2).lower()
            if len(combined) not in HASH_ALGORITHMS:
                continue
            if len(part1) in HASH_ALGORITHMS and len(part2) in HASH_ALGORITHMS:
                continue  # two complete hashes in consecutive rows
            start = offsets[idx] + match.start()
            end = offsets[idx + 1] + next_match.end(1)
            key = (combined, start)
            if key in seen:
                continue
            out.append((combined, start, end))
            seen.add(key)
    return out


def _is_wrapped_hash_fragment(text: str, start: int, end: int) -> bool:
    """Detect partial hash chunks split across line-wrap in IOC tables."""
    value = text[start:end]
    if not value or not re.fullmatch(r"[A-Fa-f0-9]+", value):
        return False
    if len(value) >= 64:
        return False
    if end >= len(text):
        return False
    if text[end] not in {"\n", "\r"}:
        return False
    tail = text[end + 1 : end + 130]
    m = re.match(r"[A-Fa-f0-9]{8,}", tail)
    if not m:
        return False
    if len(value) in HASH_ALGORITHMS and len(m.group(0)) in HASH_ALGORITHMS:
        return False  # two complete hashes in consecutive rows
    combined_len = len(value) + len(m.group(0))
    return combined_len in HASH_ALGORITHMS


def _is_identifier_fragment(text: str, start: int, end: int) -> bool:
    """Part of a longer identifier: "anonymous-30b17a...", "5d41...-foo" or a token joined by "_"."""
    return text[start - 1 : start] in {"-", "_"} or text[end : end + 1] in {"-", "_"}


def _in_sandbox_link(text: str, start: int) -> bool:
    """True when the hash at `start` is part of a link to a malware analysis service."""
    url_start = text.rfind("http", max(0, start - 200), start)
    if url_start < 0:
        return False
    host = _normalize_domain(text[url_start:start])
    return any(host == name or host.endswith("." + name) for name in SANDBOX_HOSTS)


FILE_EXTENSIONS = {
    "c",
    "h",
    "cpp",
    "hpp",
    "go",
    "rs",
    "java",
    "class",
    "cs",
    "php",
    "asp",
    "aspx",
    "jsp",
    "jspx",
    "cfm",
    "py",
    "js",
    "ts",
    "yaml",
    "yml",
    "json",
    "txt",
    "toml",
    "lock",
    "md",
    "dll",
    "exe",
    "bin",
    "sh",
    "ps1",
    "bat",
    "vbs",
    "jar",
    "apk",
    "ipa",
    "zip",
    "rar",
    "7z",
    "tar",
    "gz",
    "bz2",
    "xz",
    "cfg",
    "conf",
    "ini",
    "log",
    "pdf",
    "mp3",
    "lnk",
    "msi",
    "iso",
    "img",
    "vhd",
    "vhdx",
    "hta",
    "jse",
    "vbe",
    "wsf",
    "scr",
    "cpl",
    "docm",
    "xlsm",
    "pptm",
    "chm",
    "dmg",
    "pkg",
    "deb",
    "rpm",
    "cmd",
    "psm1",
    "xll",
    "dylib",
    "sys",
    "plist",
    "so",
    "xpi",
    "crx",
    "vsix",
    "csproj",
    "html",
    "htm",
    "xml",
    "properties",
    "config",
    "ico",
    "jsx",
    "tsx",
}
# Well-known software whose names look like files or domains.
KNOWN_SOFTWARE_NAMES = {
    "node.js", "next.js", "nuxt.js", "vue.js", "react.js", "express.js", "angular.js", "three.js", "chart.js", "d3.js",
    "socket.io", "asp.net", "ado.net", "vb.net", "llama.cpp", "whisper.cpp",
}

CODE_TOKEN_SUFFIXES = {"on", "off", "in", "out", "ref", "map"}
KNOWN_FALSE_DOMAINS = {"fd.onlyonceplease"}
COMMON_TLDS = {
    "com",
    "org",
    "net",
    "io",
    "co",
    "edu",
    "gov",
    "mil",
    "info",
    "biz",
    "dev",
    "app",
    "ai",
    "cloud",
    "online",
    "site",
    "tech",
    "pro",
    "news",
    "live",
    "tv",
    "cc",
    "xyz",
    "top",
    "shop",
    "monster",
    "zip",
    "website",
    "onion",
    "us",
    "uk",
    "de",
    "fr",
    "nl",
    "be",
    "ch",
    "it",
    "es",
    "pl",
    "se",
    "no",
    "fi",
    "dk",
    "pt",
    "ie",
    "ru",
    "ua",
    "il",
    "ir",
    "tr",
    "in",
    "jp",
    "kr",
    "cn",
    "hk",
    "sg",
    "au",
    "nz",
    "ca",
    "br",
    "mx",
}
CONTEXT_NOISE_MARKERS = (
    "follow us",
    "linkedin",
    "facebook",
    "twitter",
    "pinterest",
    "home",
    "top 10",
    "search",
    "share",
    "rss",
    "read",
)


def _ip_scope(value: str) -> str:
    """Classify IPv4 value into operational scope."""
    try:
        ip = ipaddress.ip_address(value)
    except ValueError:
        return "invalid"
    if ip.is_loopback:
        return "loopback"
    if ip.is_link_local:
        return "link_local"
    if ip.is_private:
        return "private"
    if ip.is_multicast:
        return "multicast"
    if ip.is_reserved:
        return "reserved"
    if ip.is_unspecified:
        return "unspecified"
    return "public"


def _looks_like_filename(token: str) -> bool:
    """Return True for file-like tokens where suffix is a known file extension."""
    if "." not in token:
        return False
    ext = token.rsplit(".", 1)[-1].lower()
    if ext in FILE_EXTENSIONS:
        return True
    # Handle obfuscated extensions like file[.]py
    normalized = token.replace("[.]", ".")
    if "." in normalized:
        ext2 = normalized.rsplit(".", 1)[-1].lower()
        if ext2 in FILE_EXTENSIONS:
            return True
    return False


def _looks_like_code_token(token: str) -> bool:
    """Filter obvious code/runtime tokens that are not real domains."""
    if "." not in token:
        return False
    suffix = token.rsplit(".", 1)[-1].lower()
    if suffix in CODE_TOKEN_SUFFIXES:
        return True
    labels = token.split(".")
    if len(labels) == 2 and labels[0] in {"client", "server", "process", "subprocess", "module", "window", "document"}:
        return True
    if token.lower().startswith(("process.", "config.", "module.", "window.", "document.")):
        return True
    return False


@lru_cache(maxsize=1)
def _known_tlds() -> frozenset[str]:
    """IANA top-level domains (config/iana_tlds.txt), falling back to a common subset."""
    path = Path(__file__).resolve().parents[3] / "config" / "iana_tlds.txt"
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError:
        return frozenset(COMMON_TLDS | {"onion"})
    return frozenset(line.strip().lower() for line in lines if line.strip() and not line.startswith("#")) | {"onion"}


def _valid_host(host: str) -> bool:
    """Return True for an IP address or a domain with well-formed labels and a real TLD."""
    if not host:
        return False
    try:
        ipaddress.ip_address(host.strip("[]"))
        return True
    except ValueError:
        pass
    labels = host.lower().split(".")
    if len(labels) < 2 or any(not label or len(label) > 63 or label.startswith("-") or label.endswith("-") for label in labels):
        return False
    return labels[-1] in _known_tlds()


def _looks_like_product_filename(token: str) -> bool:
    """'Node.js'/'Three.js' style product names: capitalized name with a script extension."""
    return token.rsplit(".", 1)[-1].lower() in {"js", "ts"} and token[:1].isupper()


def _looks_like_version_number(text: str, start: int, end: int) -> bool:
    """Return True when a fanged dotted quad reads as a software version rather than an address."""
    value = text[start:end]
    line_begin = text.rfind("\n", 0, start) + 1
    line_stop = text.find("\n", end)
    line_stop = len(text) if line_stop < 0 else line_stop
    if re.fullmatch(rf"\s*{re.escape(value)}(?::\d{{1,5}})?\s*", text[line_begin:line_stop]):
        return False  # an address on its own line is an indicator table row
    if re.match(r":\d{2,5}\b", text[end : end + 6]):
        return False  # address:port
    left = text[max(line_begin, start - 80) : start]
    if _IP_CUE_RE.search(left[-40:]) or re.search(r"\b(?:indicators?|iocs?)\b", left, re.IGNORECASE):
        return False
    if _VERSION_CUE_RE.search(left[-24:]):
        return True
    for match in _DOTTED_NUMBER_RE.finditer(text[max(line_begin, start - 80) : min(line_stop, end + 80)]):
        token = match.group(0)
        if token == value:
            continue
        if token.count(".") != 3:
            return True  # neighbouring 3-part or 5+-part numbers make this a version list
        try:
            ipaddress.IPv4Address(token)
        except ValueError:
            return True
    return False


def _looks_like_false_domain_token(token: str, text: str, start: int, end: int) -> bool:
    """Filter non-domain tokens that look like guard/code identifiers."""
    if token in KNOWN_FALSE_DOMAINS:
        return True
    if token.startswith(("fd.", "var.", "let.", "const.", "this.")):
        return True

    left = text[max(0, start - 28) : start].lower()
    right = text[end : min(len(text), end + 28)].lower()
    context = f"{left} {right}"
    if any(marker in context for marker in (" guard", " if ", " return ", " function ", " const ", " let ", " var ")):
        return True
    return False


def _extract_registry_iocs(text: str) -> list[dict[str, str]]:
    """Extract Windows registry key artifacts as IOC entries."""
    out: list[dict[str, str]] = []
    seen: set[str] = set()
    # Spaces belong to a key only when another backslash follows, so the sentence after it is not swallowed.
    pattern = re.compile(r"\b(?:HKEY_[A-Z_]+|HKLM|HKCU|HKCR|HKU|HKCC)(?:\\{1,2}[A-Za-z0-9_.{}\-]+(?: [A-Za-z0-9_.{}\-]+){0,3}(?=\\))*\\{1,2}[A-Za-z0-9_.{}\-]+")
    for match in pattern.finditer(text):
        value = re.sub(r"\\{2,}", lambda _match: "\\", match.group(0)).strip(" .,:;()[]\"'")
        key = value.casefold()
        if key in seen:
            continue
        seen.add(key)
        out.append({"type": "registry_key", "value": value})
    return out


def _extract_mutex_iocs(text: str) -> list[dict[str, str]]:
    """Extract explicit mutex names from malware analysis text."""
    out: list[dict[str, str]] = []
    seen: set[str] = set()
    # A mutex value must be quoted or explicitly labelled; "a mutex that ..." is prose.
    patterns = [
        re.compile(r"\bmutex(?:\s+(?:name|named|called))?\s*[:=]?\s*[\"'`“”]([^\"'`“”\s]{3,64})[\"'`“”]", re.IGNORECASE),
        re.compile(r"\bmutex\s+(?:name|named|called)\s*[:=]?\s*([A-Za-z0-9_.:\\\-]{3,64})", re.IGNORECASE),
    ]
    for pattern in patterns:
        for match in pattern.finditer(text):
            value = str(match.group(1) or "").strip()
            if not value:
                continue
            low = value.casefold()
            if low in {"name", "value", "default", "unknown"}:
                continue
            if low in seen:
                continue
            seen.add(low)
            out.append({"type": "mutex", "value": value})
    return out


def _extract_campaign_id_iocs(text: str) -> list[dict[str, str]]:
    """Extract explicit campaign identifiers from malware analysis text."""
    out: list[dict[str, str]] = []
    seen: set[str] = set()
    # The value must be set off by ":" or "=" or quotes; "campaign identifiers" and "campaign name or" are prose.
    pattern = re.compile(
        r"\bcampaign[\s_-]*(?:id|identifier|name)\b(?:\s*[:=]\s*[\"'`]?|\s+[\"'`])([A-Za-z0-9_.:\-]{2,64})",
        re.IGNORECASE,
    )
    for match in pattern.finditer(text):
        value = str(match.group(1) or "").strip()
        if not value:
            continue
        low = value.casefold()
        if low in {"id", "identifier", "unknown"}:
            continue
        if low in seen:
            continue
        seen.add(low)
        out.append({"type": "campaign_id", "value": value})
    return out


def _extract_k8s_artifacts(text: str) -> list[dict[str, str]]:
    """Extract Kubernetes malware operation artifacts (DaemonSets/containers/namespaces)."""
    out: list[dict[str, str]] = []
    seen: set[tuple[str, str]] = set()
    patterns: list[tuple[str, re.Pattern[str]]] = [
        ("k8s_daemonset", re.compile(r"\bDaemonSet\s+named\s+[\"'`]?([A-Za-z0-9_.:-]{3,80})[\"'`]?", re.IGNORECASE)),
        ("container_name", re.compile(r"\bcontainer\s+named\s+[\"'`]?([A-Za-z0-9_.:-]{3,80})[\"'`]?", re.IGNORECASE)),
    ]
    for ioc_type, pattern in patterns:
        for match in pattern.finditer(text):
            value = str(match.group(1) or "").strip(" .,:;()[]{}\"'")
            if not value:
                continue
            key = (ioc_type, value.casefold())
            if key in seen:
                continue
            seen.add(key)
            out.append({"type": ioc_type, "value": value})
    return out


# Windows paths may hold spaces inside a folder name, never in the last segment (it would swallow the sentence).
_WINDOWS_PATH_RE = re.compile(r"(?<![\w%])(?:[A-Za-z]:|%[A-Za-z_]+%)\\(?:[\w.$@()~-]+(?: [\w.$@()~-]+){0,3}\\)*[\w.$@()~-]+")
# Unix paths only in the places malware writes to; other paths are usually product documentation.
_UNIX_PATH_RE = re.compile(
    r"(?<![\w.-])(?:/tmp|/var/tmp|/dev/shm|/etc/cron\.[a-z]+|/etc/systemd/system|/Library/Launch(?:Agents|Daemons)|~/Library/Launch(?:Agents|Daemons)|~/\.[A-Za-z0-9_-]+)(?:/[\w.@~-]+)+"
)


def _extract_path_iocs(text: str) -> list[dict[str, str]]:
    """Extract full paths of files on disk (the location is what distinguishes a masquerading copy)."""
    out: list[dict[str, str]] = []
    seen: set[str] = set()
    for pattern in (_WINDOWS_PATH_RE, _UNIX_PATH_RE):
        for match in pattern.finditer(text):
            value = match.group(0).rstrip(".,;:)")
            if "." not in value.replace("\\", "/").rsplit("/", 1)[-1]:
                continue  # a folder, not a file
            key = value.casefold()
            if key in seen:
                continue
            seen.add(key)
            out.append({"type": "path", "value": value})
    return out


def _extract_wallet_iocs(text: str) -> list[dict[str, str]]:
    """Extract cryptocurrency addresses in the formats that cannot be mistaken for ordinary words."""
    out: list[dict[str, str]] = []
    seen: set[str] = set()
    for match in re.finditer(r"(?<![\w])(?:0x[a-fA-F0-9]{40}|bc1[a-z0-9]{25,62})(?![\w])", text):
        value = match.group(0)
        if value not in seen:
            seen.add(value)
            out.append({"type": "wallet", "value": value})
    return out


def _extract_package_iocs(text: str) -> list[dict[str, str]]:
    """Extract package IOC indicators from dependency statements."""
    out: list[dict[str, str]] = []
    seen: set[str] = set()

    scoped_at_re = re.compile(
        r"\B(@[a-z0-9][a-z0-9_.-]*/[a-z0-9][a-z0-9_.-]{1,63})@([0-9]+(?:\.[0-9A-Za-z_-]+){1,4})\b",
        re.IGNORECASE,
    )
    for match in scoped_at_re.finditer(text):
        name = match.group(1).lower()
        version = match.group(2)
        if _is_package_stopword(name):
            continue
        value = f"{name}=={version}"
        if value in seen:
            continue
        seen.add(value)
        out.append({"type": "package", "value": value})

    scoped_pinned_re = re.compile(
        r"\B(@[a-z0-9][a-z0-9_.-]*/[a-z0-9][a-z0-9_.-]{1,63})\s*(?:==|=)\s*v?([0-9]+(?:\.[0-9A-Za-z_-]+){1,4})\b",
        re.IGNORECASE,
    )
    for match in scoped_pinned_re.finditer(text):
        name = match.group(1).lower()
        version = match.group(2)
        if _is_package_stopword(name):
            continue
        value = f"{name}=={version}"
        if value in seen:
            continue
        seen.add(value)
        out.append({"type": "package", "value": value})

    # Only pip-style "==" pins; a single "=" in prose is usually a score or setting ("CVSS = 9.8").
    pinned_re = re.compile(r"\b([a-z][a-z0-9_.-]{1,63})\s*==\s*v?([0-9]+(?:\.[0-9A-Za-z_-]+){1,4})\b")
    for match in pinned_re.finditer(text):
        name = match.group(1).lower()
        version = match.group(2)
        if _is_package_stopword(name):
            continue
        value = f"{name}=={version}"
        if value in seen:
            continue
        seen.add(value)
        out.append({"type": "package", "value": value})

    pip_re = re.compile(r"\bpip(?:3)?\s+install\s+([a-z][a-z0-9_.-]{1,63})(?:==([0-9][0-9A-Za-z._-]*))?\b", re.IGNORECASE)
    for match in pip_re.finditer(text):
        name = match.group(1).lower()
        if _is_package_stopword(name):
            continue
        version = match.group(2)
        value = f"{name}=={version}" if version else name
        if value in seen:
            continue
        seen.add(value)
        out.append({"type": "package", "value": value})

    npm_re = re.compile(
        r"\bnpm\s+(?:install|i)\s+((?:@[a-z0-9][a-z0-9_.-]*/)?[a-z0-9][a-z0-9_.-]{1,63})(?:@([0-9][0-9A-Za-z._-]*))?\b",
        re.IGNORECASE,
    )
    for match in npm_re.finditer(text):
        name = match.group(1).lower()
        if _is_package_stopword(name):
            continue
        version = match.group(2)
        value = f"{name}=={version}" if version else name
        if value in seen:
            continue
        seen.add(value)
        out.append({"type": "package", "value": value})

    # The name must be introduced ("called"/"named") or quoted; "126 package updates" is prose.
    name_re = re.compile(
        r"\b(?:python\s+package|package)\s+(?:(?:called|named)\s+[`'\"“”]?([a-z][a-z0-9_.-]{1,63})[`'\"“”]?|[`'\"“”]([a-z][a-z0-9_.-]{1,63})[`'\"“”])",
        re.IGNORECASE,
    )
    package_names = {
        name
        for match in name_re.finditer(text)
        if not _is_package_stopword(name := (match.group(1) or match.group(2)).lower())
    }
    for name in package_names:
        list_re = re.compile(
            rf"\b{name}\b[\s\S]{{0,220}}?(?:versions?|releases?)\b[\s\S]{{0,220}}?((?:\d+\.\d+\.\d+(?:\s*(?:,|and)\s*)?)+)",
            re.IGNORECASE,
        )
        for block in list_re.finditer(text):
            versions = re.findall(r"\b\d+\.\d+\.\d+\b", block.group(1))
            for ver in versions:
                value = f"{name}=={ver}"
                if value in seen:
                    continue
                seen.add(value)
                out.append({"type": "package", "value": value})
    return out


def _is_package_stopword(name: str) -> bool:
    """Return True when package candidate is too generic to be useful."""
    return name in {
        "package",
        "library",
        "module",
        "python",
        "requirements",
        "dependency",
        "dependencies",
        "version",
        "versions",
        "was",
        "metadata",
        "and",
        "to",
        "from",
        "with",
        "for",
        "the",
        "a",
        "an",
        "of",
    }


def _extract_context(text: str, start: int, end: int, window: int = 48) -> str:
    """Extract compact nearby context around IOC position."""
    left = max(0, start - window)
    right = min(len(text), end + window)
    snippet = text[left:right].replace("\n", " ").strip()
    snippet = re.sub(r"\s+", " ", snippet)
    if left > 0:
        snippet = "..." + snippet
    if right < len(text):
        snippet = snippet + "..."
    return snippet


def _extract_file_context(text: str, token: str) -> str:
    """Extract deterministic nearby context for file IOC tokens."""
    index = text.lower().find(token.lower())
    if index < 0:
        return ""
    return _extract_context(text, index, index + len(token), window=56)


def _extract_ip_details(text: str, start: int, end: int, next_start: int | None) -> str:
    """Extract deterministic per-IP details from nearby text/table segment."""
    mapped_domain = _extract_mapped_domain_for_ip(text, start, end)
    if mapped_domain:
        return f"mapped domain {mapped_domain}"

    after = text[end : min(len(text), end + 48)]
    port_match = re.match(r"^\s*[:]\s*(\d{2,5})\b", after)
    port_label = f"port {port_match.group(1)}" if port_match else ""

    seg_end = next_start if next_start is not None else min(len(text), end + 180)
    if seg_end <= end:
        return port_label
    segment = _clean_context_line(text[end:seg_end]).strip(" -:\t|,")
    if not segment:
        return port_label
    if _is_noise_context_text(segment):
        return port_label
    lowered = segment.lower()
    if "open directory" in lowered and "attackcapture" in lowered:
        if port_label:
            return f"Open directory in AttackCapture ({port_label})"
        return "Open directory in AttackCapture"
    if "open directory" in lowered:
        if port_label:
            return f"Open directory ({port_label})"
        return "Open directory"
    if "shared tls certificate" in lowered:
        return "Shared TLS certificate"
    # Fallback: first compact phrase only.
    phrase = re.split(r"[.;\n]", segment, maxsplit=1)[0].strip()
    phrase = phrase.strip("'\"`")
    phrase = re.sub(r"\s+", " ", phrase)
    words = phrase.split()
    if phrase.casefold() in {"and", "or", "to"}:
        phrase = ""
    if len(words) > 10:
        phrase = " ".join(words[:10])
    phrase = phrase[:120]
    if port_label and port_label not in phrase.lower():
        return f"{port_label}; {phrase}" if phrase else port_label
    return phrase


def _extract_mapped_domain_for_ip(text: str, start: int, end: int) -> str:
    """Return mapped domain when text contains '<domain> => <ip>' pattern."""
    ip_value = text[start:end].replace("[.]", ".")
    ip_octets = ip_value.split(".")
    if len(ip_octets) != 4:
        return ""
    ip_pat = r"(?:\[\.\]|\.)".join(re.escape(part) for part in ip_octets)
    line_start = text.rfind("\n", 0, start) + 1
    line_end = text.find("\n", end)
    if line_end < 0:
        line_end = len(text)
    line = text[line_start:line_end]
    if not line:
        return ""
    mapping_re = re.compile(
        rf"([A-Za-z0-9.-]+\.[A-Za-z]{{2,}})\s*(?:=>|->)\s*({ip_pat})",
        re.IGNORECASE,
    )
    for match in mapping_re.finditer(line):
        domain = _normalize_domain_ioc(match.group(1))
        mapped_ip = match.group(2).replace("[.]", ".")
        if mapped_ip == ip_value and domain:
            return domain
    return ""


def _extract_hash_context(text: str, start: int, end: int, *, next_start: int | None = None) -> str:
    """Extract deterministic hash context from same/adjacent lines."""
    # First prefer table-like contiguous segment directly after the hash,
    # stopping before the next hash token if one exists.
    seg_end = next_start if next_start is not None else min(len(text), end + 220)
    if seg_end > end:
        segment = _clean_context_line(text[end:seg_end]).strip(" -:\t|")
        if segment and not _looks_like_header(segment) and not _is_noise_context_text(segment):
            # Remove generic table header fragments if present in collapsed text.
            segment = re.sub(r"\bsha(?:1|256|512)?\b", "", segment, flags=re.IGNORECASE)
            segment = re.sub(r"\bdescription\b", "", segment, flags=re.IGNORECASE)
            segment = re.sub(r"\s+", " ", segment).strip(" -:\t|")
            if segment:
                # If many words remain, keep a short deterministic tail.
                words = segment.split()
                if len(words) > 12:
                    segment = " ".join(words[:12])
                return segment[:180]

    line_start = text.rfind("\n", 0, start) + 1
    line_end = text.find("\n", end)
    if line_end < 0:
        line_end = len(text)
    same_line = _clean_context_line(text[line_start:line_end])
    if same_line:
        same_line_wo_hash = re.sub(r"\b[a-fA-F0-9]{32,128}\b", "", same_line).strip(" -:\t")
        if same_line_wo_hash and not _looks_like_header(same_line_wo_hash):
            return same_line_wo_hash[:180]

    lines = text.splitlines()
    char_cursor = 0
    line_index = 0
    for idx, line in enumerate(lines):
        next_cursor = char_cursor + len(line) + 1
        if start < next_cursor:
            line_index = idx
            break
        char_cursor = next_cursor

    candidates: list[str] = []

    # Prefer nearest meaningful lines above the hash (common IOC list/table pattern).
    for idx in range(line_index - 1, max(-1, line_index - 5), -1):
        if idx < 0 or idx >= len(lines):
            continue
        line = _clean_context_line(lines[idx])
        if not line or _looks_like_header(line) or _is_noise_context_text(line):
            continue
        if re.fullmatch(r"[A-Fa-f0-9]{32,128}", line):
            continue
        line_wo_hash = re.sub(r"\b[a-fA-F0-9]{32,128}\b", "", line).strip(" -:\t")
        if line_wo_hash:
            candidates.append(line_wo_hash)
            break

    # Fallback to nearest meaningful line below.
    if not candidates:
        for idx in range(line_index + 1, min(len(lines), line_index + 5)):
            line = _clean_context_line(lines[idx])
            if not line or _looks_like_header(line) or _is_noise_context_text(line):
                continue
            if re.fullmatch(r"[A-Fa-f0-9]{32,128}", line):
                continue
            line_wo_hash = re.sub(r"\b[a-fA-F0-9]{32,128}\b", "", line).strip(" -:\t")
            if line_wo_hash:
                candidates.append(line_wo_hash)
                break

    if candidates:
        return candidates[0][:180]
    return _extract_context(text, start, end, window=64)


def _clean_context_line(line: str) -> str:
    """Normalize one raw line for deterministic IOC context output."""
    cleaned = re.sub(r"\s+", " ", line).strip()
    cleaned = cleaned.strip("|").strip()
    return cleaned


def _looks_like_header(text: str) -> bool:
    """Detect table/header-like lines that are not IOC descriptors."""
    lowered = text.lower().strip()
    return lowered in {"sha256", "md5", "sha1", "sha512", "description", "sha256 description"}


def _is_noise_context_text(value: str) -> bool:
    """Return True for site-navigation/boilerplate context snippets."""
    lowered = value.casefold()
    hits = sum(1 for marker in CONTEXT_NOISE_MARKERS if marker in lowered)
    if hits >= 2:
        return True
    if len(value.split()) > 18 and hits >= 1:
        return True
    return False
