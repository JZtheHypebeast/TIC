"""Coordinate input validation, provider lookups, and local report persistence."""

from __future__ import annotations

from datetime import datetime, timezone
import ipaddress
import os
from pathlib import Path
import re
from typing import Any, Mapping

from app.core.http import map_concurrently
from app.services.ip_reputation.input_files import list_ip_files, parse_ip_file
from app.services.ip_reputation.input_parser import InputError, ParseResult, ParsedAddress, parse_manual_ip
from app.services.ip_reputation.models import ProviderResult
from app.services.ip_reputation.providers import AbuseIPDBProvider, VirusTotalProvider
from app.services.ip_reputation.reporting import build_payload, write_report
from app.storage.repository import Repository


_HOSTING_TERMS = (
    "amazon", "aws", "azure", "google cloud", "google", "gcp", "cloudflare",
    "oracle", "digitalocean", "ovh", "hetzner", "linode", "vultr",
)


class IPReputationService:
    """Run user-triggered single and batch IP reputation lookups."""

    def __init__(
        self,
        repository: Repository,
        inbox_dir: Path,
        processed_dir: Path,
        *,
        environment: Mapping[str, str] | None = None,
        abuseipdb: AbuseIPDBProvider | None = None,
        virustotal: VirusTotalProvider | None = None,
    ) -> None:
        self.repository = repository
        self.inbox_dir = Path(inbox_dir)
        self.processed_dir = Path(processed_dir)
        self.environment = environment
        self.abuseipdb = abuseipdb or AbuseIPDBProvider()
        self.virustotal = virustotal or VirusTotalProvider()

    def list_inbox_files(self) -> list[Path]:
        """Return supported regular input files from the inbox."""
        return list_ip_files(self.inbox_dir)

    def lookup_manual(self, raw_ip: str) -> dict[str, Any]:
        """Look up one manually entered public IP and save its report."""
        parsed = parse_manual_ip(raw_ip)
        if not parsed.addresses:
            raise ValueError(parsed.errors[0].message if parsed.errors else "Enter one valid public IP address.")
        return self._lookup_and_save(parsed, input_file=None)

    def scan_inbox(self, file_names: set[str] | None = None) -> list[dict[str, Any]]:
        """Process selected supported inbox files, archiving only after report save."""
        outcomes: list[dict[str, Any]] = []
        for path in self.list_inbox_files():
            if file_names is not None and path.name not in file_names:
                continue
            parsed = parse_ip_file(path)
            try:
                outcome = self._lookup_and_save(parsed, input_file=path.name)
            except OSError as exc:
                outcomes.append(
                    {
                        "payload": {"input_file": path.name, "addresses": [], "input_errors": []},
                        "json_path": None,
                        "markdown_path": None,
                        "error": f"Could not save the report ({exc.strerror or 'I/O error'}).",
                        "archive_error": "The source remains in the inbox because its report was not saved.",
                    }
                )
                continue
            file_errors = {error.code for error in parsed.errors}
            if file_errors.intersection({"read_error", "invalid_encoding", "invalid_path", "not_regular_file"}):
                outcome["archive_error"] = "Input could not be read safely; the source remains in the inbox."
                outcomes.append(outcome)
                continue
            if not _all_addresses_have_a_provider_result(outcome["payload"]):
                outcome["archive_error"] = "No valid public IPs or no provider result for every valid IP; the source remains for correction or retry."
                outcomes.append(outcome)
                continue
            try:
                self.processed_dir.mkdir(parents=True, exist_ok=True)
                destination = self._archive_destination(path.name)
                path.rename(destination)
                outcome["archived_to"] = str(destination)
            except OSError as exc:
                outcome["archive_error"] = f"Report saved, but the input could not be archived ({exc.strerror or 'I/O error'})."
            outcomes.append(outcome)
        return outcomes

    def _lookup_and_save(self, parsed: ParseResult, input_file: str | None) -> dict[str, Any]:
        records = [self._lookup_address(address) for address in parsed.addresses]
        errors = [self._input_error_to_dict(error) for error in parsed.errors]
        payload = build_payload(records, errors, input_file)
        json_path, markdown_path = write_report(self.repository, payload)
        return {
            "payload": payload,
            "json_path": str(json_path),
            "markdown_path": str(markdown_path),
        }

    def _lookup_address(self, address: ParsedAddress) -> dict[str, Any]:
        # Enforce the public-address boundary again at the final network edge.
        parsed_ip = ipaddress.ip_address(address.address)
        if not parsed_ip.is_global:
            raise ValueError("Only globally routable public IP addresses can be looked up.")

        env = self.environment if self.environment is not None else os.environ
        # The two providers are independent services: ask both at once.
        abuse_result, vt_result = map_concurrently(
            lambda lookup: _safe_provider_lookup(*lookup),
            [
                (self.abuseipdb, address.address, env.get("ABUSEIPDB_API_KEY"), "AbuseIPDB"),
                (self.virustotal, address.address, env.get("VIRUSTOTAL_API_KEY"), "VirusTotal"),
            ],
        )
        provider_results = [abuse_result, vt_result]
        risk_level, risk_explanation = _assess_risk(abuse_result, vt_result)
        abuse = abuse_result.data if abuse_result.status == "success" else {}
        vt = vt_result.data if vt_result.status == "success" else {}
        vt_stats = vt.get("last_analysis_stats", {})
        if not isinstance(vt_stats, Mapping):
            vt_stats = {}

        country = (
            abuse.get("countryName")
            or abuse.get("country")
            or abuse.get("countryCode")
            or vt.get("country")
        )
        isp = abuse.get("isp")
        is_tor = abuse.get("isTor") if isinstance(abuse.get("isTor"), bool) else None
        proxy_signal = "Tor reported by AbuseIPDB" if is_tor is True else (
            "Not reported as Tor by AbuseIPDB" if is_tor is False else "Unknown"
        )
        hosting_origin = _hosting_hints(abuse, vt)
        provider_text = " ".join(
            str(value) for value in (abuse.get("usageType"), abuse.get("isp"), vt.get("as_owner")) if value
        )
        kubernetes_signal = "Provider text mentions Kubernetes; unverified" if re.search(
            r"kubernetes", provider_text, flags=re.IGNORECASE
        ) else "Unknown"

        return {
            "ip": address.address,
            "line_numbers": list(address.line_numbers),
            "risk_level": risk_level,
            "risk_explanation": risk_explanation,
            "country": country,
            "isp": isp,
            "network_owner": vt.get("as_owner"),
            "network_asn": vt.get("asn"),
            "abuse_score": abuse.get("abuseConfidenceScore"),
            "abuse_total_reports": abuse.get("totalReports"),
            "abuse_total_reports_window_days": abuse.get("totalReportsWindowDays"),
            "usage_type": abuse.get("usageType"),
            "is_tor": is_tor,
            "proxy_signal": proxy_signal,
            "virustotal_reputation": vt.get("reputation"),
            "virustotal_analysis_stats": dict(vt_stats),
            "hosting_origin": hosting_origin or "Unknown",
            "relay_signal": "Unknown (provider data does not establish whether traffic was relayed)",
            "kubernetes_signal": kubernetes_signal,
            "providers": [result.to_dict() for result in provider_results],
        }

    def _archive_destination(self, filename: str) -> Path:
        """Avoid replacing an earlier processed input with the same name."""
        destination = self.processed_dir / filename
        if not destination.exists():
            return destination
        source = Path(filename)
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
        candidate = self.processed_dir / f"{source.stem}_{stamp}{source.suffix}"
        index = 1
        while candidate.exists():
            candidate = self.processed_dir / f"{source.stem}_{stamp}_{index}{source.suffix}"
            index += 1
        return candidate

    @staticmethod
    def _input_error_to_dict(error: InputError) -> dict[str, Any]:
        return {
            "code": error.code,
            "message": error.message,
            "line_number": error.line_number,
            "value": error.value,
        }


def _assess_risk(abuse: ProviderResult, vt: ProviderResult) -> tuple[str, str]:
    """Derive a transparent tier from provider-reported reputation values."""
    reasons: list[str] = []
    risk_values: list[tuple[int, str]] = []
    score = abuse.data.get("abuseConfidenceScore") if abuse.status == "success" else None
    if isinstance(score, int) and not isinstance(score, bool) and 0 <= score <= 100:
        if score >= 90:
            risk_values.append((4, f"AbuseIPDB score {score}/100"))
        elif score >= 70:
            risk_values.append((3, f"AbuseIPDB score {score}/100"))
        elif score >= 25:
            risk_values.append((2, f"AbuseIPDB score {score}/100"))
        else:
            reasons.append(f"AbuseIPDB score {score}/100 is below the Medium threshold")

    stats = vt.data.get("last_analysis_stats", {}) if vt.status == "success" else {}
    malicious = stats.get("malicious") if isinstance(stats, Mapping) else None
    if isinstance(malicious, int) and not isinstance(malicious, bool) and malicious >= 0:
        if malicious >= 5:
            risk_values.append((4, f"VirusTotal malicious detections: {malicious}"))
        elif malicious >= 2:
            risk_values.append((3, f"VirusTotal malicious detections: {malicious}"))
        elif malicious >= 1:
            risk_values.append((2, f"VirusTotal malicious detections: {malicious}"))
        else:
            reasons.append("VirusTotal reported zero malicious detections")

    if risk_values:
        tier, explanation = max(risk_values, key=lambda item: item[0])
        return {4: "Critical", 3: "High", 2: "Medium"}[tier], explanation
    if reasons:
        return "Low", "; ".join(reasons)
    return "Unknown", "No usable AbuseIPDB score or VirusTotal malicious count was returned."


def _all_addresses_have_a_provider_result(payload: Mapping[str, Any]) -> bool:
    """Keep retryable input unless each address has at least one completed lookup."""
    addresses = payload.get("addresses", [])
    if not addresses:
        return False
    for address in addresses:
        providers = address.get("providers", []) if isinstance(address, Mapping) else []
        if not any(
            isinstance(provider, Mapping) and provider.get("status") in {"success", "not_found"}
            for provider in providers
        ):
            return False
    return True


def _safe_provider_lookup(provider: Any, address: str, api_key: str | None, name: str) -> ProviderResult:
    """Keep one adapter's unexpected failure from suppressing the other provider."""
    try:
        return provider.lookup(address, api_key)
    except Exception:
        return ProviderResult(
            provider=name.casefold().replace(" ", ""),
            status="network_error",
            checked_at=datetime.now(timezone.utc),
            data={},
            error=f"{name} lookup failed unexpectedly.",
        )


def _hosting_hints(abuse: Mapping[str, Any], vt: Mapping[str, Any]) -> list[dict[str, str]]:
    """Return source-attributed hosting/cloud hints from provider fields only."""
    hints: list[dict[str, str]] = []
    usage_type = abuse.get("usageType")
    if isinstance(usage_type, str) and re.search(r"data center|web hosting|transit|cloud", usage_type, re.I):
        hints.append({"source": "AbuseIPDB usageType", "value": usage_type})

    owner = vt.get("as_owner")
    if isinstance(owner, str) and any(term in owner.casefold() for term in _HOSTING_TERMS):
        hints.append({"source": "VirusTotal as_owner", "value": owner})
    return hints
