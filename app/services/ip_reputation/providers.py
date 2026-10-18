"""Authenticated, read-only clients for IP reputation providers."""

from __future__ import annotations

import ipaddress
import json
import socket
from datetime import datetime, timezone
from typing import Any, Callable
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

from app.services.ip_reputation.models import ProviderResult

Opener = Callable[..., Any]


class _JSONProvider:
    provider = ""
    timeout = 15.0

    def __init__(self, opener: Opener | None = None, timeout: float = 15.0) -> None:
        self._opener = opener or urlopen
        self.timeout = timeout

    def _result(
        self,
        status: str,
        *,
        data: dict[str, Any] | None = None,
        error: str | None = None,
    ) -> ProviderResult:
        return ProviderResult(
            provider=self.provider,
            status=status,
            checked_at=datetime.now(timezone.utc),
            data=data or {},
            error=error,
        )

    def _get_json(self, url: str, api_key: str | None, header_name: str) -> tuple[str, Any]:
        """Return (status, payload), keeping credentials and exception text private."""
        if not isinstance(api_key, str) or not api_key.strip():
            return "missing_key", None

        request = Request(url, headers={header_name: api_key.strip(), "Accept": "application/json"})
        try:
            with self._opener(request, timeout=self.timeout) as response:
                raw = response.read()
        except HTTPError as exc:
            if exc.code == 429:
                return "rate_limited", None
            if exc.code == 404:
                return "not_found", None
            return "http_error", None
        except (URLError, TimeoutError, socket.timeout, OSError):
            return "network_error", None

        try:
            return "success", json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError, AttributeError, TypeError):
            return "invalid_response", None

    @staticmethod
    def _valid_ip(ip_address_value: str) -> bool:
        try:
            ipaddress.ip_address(ip_address_value)
            return True
        except (ValueError, TypeError):
            return False


class AbuseIPDBProvider(_JSONProvider):
    """Lookup an IP with AbuseIPDB API v2; the key is supplied per request."""

    provider = "abuseipdb"
    endpoint = "https://api.abuseipdb.com/api/v2/check"
    fields = (
        "abuseConfidenceScore",
        "country",
        "countryCode",
        "countryName",
        "isp",
        "totalReports",
        "usageType",
        "isTor",
        "domain",
        "lastReportedAt",
    )

    def lookup(self, ip: str, api_key: str | None) -> ProviderResult:
        if not self._valid_ip(ip):
            return self._result("invalid_response", error="Invalid IP address.")

        url = f"{self.endpoint}?ipAddress={quote(ip, safe='')}&maxAgeInDays=30"
        status, payload = self._get_json(url, api_key, "Key")
        if status != "success":
            errors = {
                "missing_key": "AbuseIPDB API key is not configured.",
                "rate_limited": "AbuseIPDB rate limit reached.",
                "not_found": "AbuseIPDB has no record for this IP.",
                "http_error": "AbuseIPDB returned an HTTP error.",
                "network_error": "Could not reach AbuseIPDB.",
                "invalid_response": "AbuseIPDB returned invalid JSON.",
            }
            return self._result(status, error=errors[status])

        response = payload.get("data") if isinstance(payload, dict) else None
        if not isinstance(response, dict):
            return self._result("invalid_response", error="AbuseIPDB response has an invalid schema.")
        data = {field: response[field] for field in self.fields if field in response}
        if "totalReports" in data:
            data["totalReportsWindowDays"] = 30
        if not data:
            return self._result("invalid_response", error="AbuseIPDB response has no recognized fields.")
        return self._result("success", data=data)


class VirusTotalProvider(_JSONProvider):
    """Lookup an IP with VirusTotal API v3; the key is supplied per request."""

    provider = "virustotal"
    endpoint = "https://www.virustotal.com/api/v3/ip_addresses/"
    fields = (
        "country",
        "as_owner",
        "asn",
        "reputation",
        "last_analysis_stats",
        "network",
        "last_analysis_date",
    )

    def lookup(self, ip: str, api_key: str | None) -> ProviderResult:
        if not self._valid_ip(ip):
            return self._result("invalid_response", error="Invalid IP address.")

        url = f"{self.endpoint}{quote(ip, safe='')}"
        status, payload = self._get_json(url, api_key, "x-apikey")
        if status != "success":
            errors = {
                "missing_key": "VirusTotal API key is not configured.",
                "rate_limited": "VirusTotal rate limit reached.",
                "not_found": "VirusTotal has no record for this IP.",
                "http_error": "VirusTotal returned an HTTP error.",
                "network_error": "Could not reach VirusTotal.",
                "invalid_response": "VirusTotal returned invalid JSON.",
            }
            return self._result(status, error=errors[status])

        attributes = None
        if isinstance(payload, dict):
            resource = payload.get("data")
            if isinstance(resource, dict):
                attributes = resource.get("attributes")
        if not isinstance(attributes, dict):
            return self._result("invalid_response", error="VirusTotal response has an invalid schema.")
        data = {field: attributes[field] for field in self.fields if field in attributes}
        if not data:
            return self._result("invalid_response", error="VirusTotal response has no recognized fields.")
        return self._result("success", data=data)
