"""Normalization helpers for organizational awareness CVE records."""

from __future__ import annotations

from datetime import datetime, timezone
import re
from typing import Any
from urllib.parse import urlparse


POC_KEYWORDS = ("poc", "proof-of-concept", "exploit", "weaponized")
POC_HOST_HINTS = (
    "github.com",
    "gitlab.com",
    "exploit-db.com",
    "packetstormsecurity.com",
    "cxsecurity.com",
    "0day.today",
    "seclists.org",
    "metasploit",
)


def normalize_cve(
    cve: dict[str, Any],
    vendor: str,
    kev_ids: set[str] | dict[str, dict[str, Any]],
    *,
    source_url: str | None,
    source_type: str,
    modified_only: bool,
) -> dict[str, Any]:
    """Normalize raw CVE data into the app's output schema."""
    cve_id = str(cve.get("id", ""))
    published_iso = _to_iso(cve.get("published") or cve.get("publishedDate"))
    modified_iso = _to_iso(cve.get("lastModified") or cve.get("lastModifiedDate"))
    score, severity = extract_cvss(cve)
    references = extract_references(cve)
    poc_references = detect_poc_references(references)

    nvd_detail_url = f"https://nvd.nist.gov/vuln/detail/{cve_id}" if cve_id else None
    primary_source_url = source_url or nvd_detail_url
    kev_details = kev_ids.get(cve_id.upper()) if isinstance(kev_ids, dict) else None

    normalized = {
        "@timestamp": published_iso or datetime.now(timezone.utc).isoformat(),
        "vulnerability": {
            "id": cve_id,
            "description": extract_description(cve),
            "score": {"base": score},
            "severity": severity,
            "known_exploited": cve_id.upper() in kev_ids,
            "published": published_iso,
            "last_modified": modified_iso,
            "poc_available": bool(poc_references),
            "poc_references": poc_references,
            "references_count": len(references),
        },
        "vendor": {"name": vendor},
        "source": {
            "url": primary_source_url,
            "type": source_type,
            "verified": source_type in {"nvd_published", "nvd_modified", "org_rss", "kev_added"},
            "discovery_url": source_url,
        },
        "references": references,
        "modified_only": modified_only,
    }
    if kev_details:
        normalized["vulnerability"]["kev"] = {
            key: kev_details[key] for key in ("date_added", "due_date", "ransomware_use", "required_action") if kev_details.get(key)
        }
    return normalized


def extract_description(cve: dict[str, Any]) -> str:
    """Return English CVE description when present."""
    descriptions = cve.get("descriptions", [])
    if not isinstance(descriptions, list):
        return ""

    for item in descriptions:
        if isinstance(item, dict) and item.get("lang") == "en":
            return str(item.get("value", ""))

    for item in descriptions:
        if isinstance(item, dict):
            return str(item.get("value", ""))

    return ""


def extract_cvss(cve: dict[str, Any]) -> tuple[float | None, str | None]:
    """Extract CVSS base score and severity from available metric versions."""
    metrics = cve.get("metrics", {})
    if not isinstance(metrics, dict):
        return None, None

    # CVSS 4.0 sits after 3.1: many fresh CNA records carry only a 4.0 score.
    for metric_key in ["cvssMetricV31", "cvssMetricV40", "cvssMetricV30", "cvssMetricV2"]:
        metric_value = metrics.get(metric_key)
        if not metric_value:
            continue

        if isinstance(metric_value, list) and metric_value:
            first = metric_value[0]
            if isinstance(first, dict):
                cvss_data = first.get("cvssData", {})
                if isinstance(cvss_data, dict):
                    # NVD 2.0 keeps the CVSS v2 severity on the metric, not inside cvssData.
                    severity = cvss_data.get("baseSeverity") or first.get("baseSeverity")
                    return _to_float(cvss_data.get("baseScore")), _to_optional_str(severity)

        if isinstance(metric_value, dict):
            cvss_data = metric_value.get("cvssData", {})
            if isinstance(cvss_data, dict):
                return _to_float(cvss_data.get("baseScore")), _to_optional_str(cvss_data.get("baseSeverity"))

    return None, None


def extract_references(cve: dict[str, Any]) -> list[dict[str, Any]]:
    """Extract normalized reference URLs and tags from raw CVE payload."""
    raw = cve.get("references")
    ref_items: list[Any]
    if isinstance(raw, dict):
        maybe_list = raw.get("reference_data") or raw.get("referenceData") or raw.get("references")
        ref_items = maybe_list if isinstance(maybe_list, list) else []
    elif isinstance(raw, list):
        ref_items = raw
    else:
        ref_items = []

    output: list[dict[str, Any]] = []
    for item in ref_items:
        if not isinstance(item, dict):
            continue
        url = str(item.get("url", "")).strip()
        if not _is_http_url(url):
            continue
        tags_raw = item.get("tags", [])
        tags = [str(tag).strip() for tag in tags_raw] if isinstance(tags_raw, list) else []
        output.append({"url": url, "tags": tags})
    return output


def detect_poc_references(references: list[dict[str, Any]]) -> list[str]:
    """Detect likely proof-of-concept references from CVE references."""
    hits: list[str] = []
    for ref in references:
        url = str(ref.get("url", "")).strip()
        if not url:
            continue
        tags = [str(tag).lower() for tag in ref.get("tags", []) if isinstance(tag, str)]
        url_lower = url.lower()
        host = (urlparse(url).hostname or "").lower()

        keyword_hit = any(keyword in url_lower for keyword in POC_KEYWORDS) or any(
            keyword in " ".join(tags) for keyword in POC_KEYWORDS
        )
        host_hint_hit = any(hint in host or hint in url_lower for hint in POC_HOST_HINTS)
        if keyword_hit or host_hint_hit:
            hits.append(url)

    seen: set[str] = set()
    deduped: list[str] = []
    for url in hits:
        key = re.sub(r"/+$", "", url.strip().lower())
        if key in seen:
            continue
        seen.add(key)
        deduped.append(url)
    return deduped


def _to_iso(value: Any) -> str | None:
    """Convert an NVD date string to UTC ISO format where possible."""
    if not value:
        return None

    text = str(value).strip()
    if not text:
        return None

    try:
        if text.endswith("Z"):
            dt = datetime.fromisoformat(text.replace("Z", "+00:00"))
        else:
            dt = datetime.fromisoformat(text)
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(timezone.utc).isoformat()
    except ValueError:
        return None


def _to_float(value: Any) -> float | None:
    """Convert numeric-like values to float safely."""
    if value is None:
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _to_optional_str(value: Any) -> str | None:
    """Convert value to string if non-empty."""
    if value is None:
        return None
    text = str(value).strip()
    return text or None


def _is_http_url(url: str) -> bool:
    """Return True when URL has a valid HTTP(S) scheme and host."""
    try:
        parsed = urlparse(url)
    except ValueError:
        return False
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)
