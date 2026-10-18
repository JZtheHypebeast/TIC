"""Local JSON and Markdown reports for IP reputation lookups."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from app.storage.repository import Repository


def _markdown_value(value: Any) -> str:
    if value is None or value == "":
        return "Unknown"
    return str(value).replace("|", "\\|").replace("\r", " ").replace("\n", " ")


def render_markdown(payload: dict[str, Any]) -> str:
    """Render a provider-attributed Markdown report without raw provider comments."""
    lines = [
        "# IP Reputation Lookup",
        "",
        f"- Generated: {_markdown_value(payload.get('generated_at'))}",
        f"- Input file: {_markdown_value(payload.get('input_file'))}",
        f"- Risk tiers are triage guidance, not verdicts.",
        "",
    ]
    addresses = payload.get("addresses", [])
    for item in addresses if isinstance(addresses, list) else []:
        if not isinstance(item, dict):
            continue
        lines.extend(
            [
                f"## {_markdown_value(item.get('ip'))}",
                "",
                f"- Source line(s): {_markdown_value(', '.join(map(str, item.get('line_numbers', []))))}",
                f"- TIC risk: **{_markdown_value(item.get('risk_level'))}** - {_markdown_value(item.get('risk_explanation'))}",
                f"- Country: {_markdown_value(item.get('country'))}",
                f"- ISP: {_markdown_value(item.get('isp'))}",
                f"- Network/ASN owner: {_markdown_value(item.get('network_owner'))}",
                f"- ASN: {_markdown_value(item.get('network_asn'))}",
                f"- AbuseIPDB abuse score: {_markdown_value(item.get('abuse_score'))}",
                f"- AbuseIPDB total reports (last {item.get('abuse_total_reports_window_days') or 30} days): {_markdown_value(item.get('abuse_total_reports'))}",
                f"- AbuseIPDB usage type: {_markdown_value(item.get('usage_type'))}",
                f"- AbuseIPDB Tor: {_markdown_value(item.get('is_tor'))}",
                f"- VirusTotal reputation: {_markdown_value(item.get('virustotal_reputation'))}",
                f"- VirusTotal analysis: {_markdown_value(item.get('virustotal_analysis_stats'))}",
                f"- Proxy/anonymizer: {_markdown_value(item.get('proxy_signal'))}",
                f"- Hosting/cloud origin: {_markdown_value(item.get('hosting_origin'))}",
                f"- Relay/bounced: {_markdown_value(item.get('relay_signal'))}",
                f"- Kubernetes: {_markdown_value(item.get('kubernetes_signal'))}",
                "",
                "### Providers",
                "",
                "| Provider | Status | Checked at | Details |",
                "|---|---|---|---|",
            ]
        )
        providers = item.get("providers", [])
        for provider in providers if isinstance(providers, list) else []:
            if not isinstance(provider, dict):
                continue
            details = provider.get("data", {})
            if isinstance(details, dict):
                detail_text = "; ".join(f"{key}: {value}" for key, value in details.items())
            else:
                detail_text = ""
            lines.append(
                "| {provider} | {status} | {checked} | {details} |".format(
                    provider=_markdown_value(provider.get("provider")),
                    status=_markdown_value(provider.get("status")),
                    checked=_markdown_value(provider.get("checked_at")),
                    details=_markdown_value(detail_text or provider.get("error")),
                )
            )
        lines.append("")

    errors = payload.get("input_errors", [])
    if errors:
        lines.extend(["## Input issues", ""])
        for error in errors:
            if isinstance(error, dict):
                line = error.get("line_number")
                location = f"Line {line}: " if line is not None else ""
                lines.append(f"- {location}{_markdown_value(error.get('message'))}")
        lines.append("")
    return "\n".join(lines)


def write_report(repository: Repository, payload: dict[str, Any]) -> tuple[Path, Path]:
    """Persist JSON and Markdown in a unique timestamped results directory."""
    run_dir, reservation = _unique_run_dir(repository)
    try:
        json_path = repository.write_json(run_dir / "ip_reputation.json", payload)
        markdown_path = repository.write_markdown(run_dir / "ip_reputation.md", render_markdown(payload))
        return json_path, markdown_path
    finally:
        reservation.unlink(missing_ok=True)


def _unique_run_dir(repository: Repository) -> tuple[Path, Path]:
    """Reserve a unique timestamped category directory, including under concurrency."""
    base = repository.create_run_dir("ip_reputation").run_dir
    suffix = 0
    while True:
        candidate = base if suffix == 0 else base.with_name(f"{base.name}_{suffix:02d}")
        try:
            candidate.mkdir(exist_ok=True)
            reservation = candidate / ".ip_reputation_writing"
            if any(entry != reservation for entry in candidate.iterdir()):
                suffix += 1
                continue
            with reservation.open("x", encoding="utf-8"):
                pass
            return candidate, reservation
        except FileExistsError:
            suffix += 1


def build_payload(addresses: list[dict[str, Any]], input_errors: list[dict[str, Any]], input_file: str | None) -> dict[str, Any]:
    """Add report metadata while keeping the payload JSON-serializable."""
    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "input_file": input_file,
        "addresses": addresses,
        "input_errors": input_errors,
    }
