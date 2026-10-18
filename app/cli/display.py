"""Terminal output helpers for the TIC CLI."""

from __future__ import annotations

import json
from typing import Any

from app.models.results import ReportResult


MENU_BANNER = r"""
>>============================================================<<
|| ______   __  __     ______        ______   __     ______   ||
||/\__  _\ /\ \_\ \   /\  ___\      /\__  _\ /\ \   /\  ___\  ||
||\/_/\ \/ \ \  __ \  \ \  __\      \/_/\ \/ \ \ \  \ \ \____ ||
||   \ \_\  \ \_\ \_\  \ \_____\       \ \_\  \ \_\  \ \_____\||
||    \/_/   \/_/\/_/   \/_____/        \/_/   \/_/   \/_____/||
>>============================================================<<
"""
MENU_WIDTH = 62


def clear_screen() -> None:
    """Clear terminal and move cursor to top-left."""
    print("\033[2J\033[H", end="")


def _show_header() -> None:
    """Render the shared branded header for all menu views."""
    print(MENU_BANNER)
    print("Threat Intelligence Collector - Created by: Marc R. Kock")


def show_main_menu() -> None:
    """Render the main menu."""
    _show_header()
    print("\n" + "=" * MENU_WIDTH)
    print("Main Menu".center(MENU_WIDTH))
    print("=" * MENU_WIDTH)
    _print_menu_row("1. Run Collection", "Collect intel for one/all pipelines")
    _print_menu_row("2. Reports", "Generate category and executive reports")
    _print_menu_row("3. Configuration", "Show config, profile, and source groups")
    _print_menu_row("4. Results", "Show latest output folders")
    _print_menu_row("5. IP Reputation", "Check one IP or scan inbox files")
    _print_menu_row("6. System", "Test connections or exit")
    _print_menu_row("7. Web UI", "Open the local browser interface")
    _print_menu_row("8. Quit Program", "Exit application immediately")
    print("=" * MENU_WIDTH)


def show_ip_reputation_menu() -> None:
    """Render the IP reputation actions."""
    _show_header()
    print("\n" + "=" * MENU_WIDTH)
    print("IP Reputation".center(MENU_WIDTH))
    print("=" * MENU_WIDTH)
    _print_menu_row("1. Check one IP", "Look up one public IPv4 or IPv6 address")
    _print_menu_row("2. Scan inbox files", "Send public IPs to configured providers")
    _print_menu_row("3. Back", "Return to main menu")
    print("Lookups send public IPs only to providers configured with API keys.")
    print("=" * MENU_WIDTH)


def show_ip_reputation_inbox(files: list[Any]) -> None:
    """Show supported input files available for scanning."""
    print("IP reputation inbox (data/ip_reputation/inbox):")
    for index, path in enumerate(files, start=1):
        print(f"{index}. {path.name}")


def show_ip_reputation_outcome(outcome: dict[str, Any]) -> None:
    """Render one saved IP lookup report in a terminal-friendly format."""
    payload = outcome.get("payload", {})
    print(f"Input file: {payload.get('input_file') or 'Manual lookup'}")
    print(f"JSON report: {outcome.get('json_path', 'Unavailable')}")
    print(f"Markdown report: {outcome.get('markdown_path', 'Unavailable')}")
    if outcome.get("error"):
        print(f"Error: {outcome['error']}")
    for item in payload.get("addresses", []):
        print(f"\nIP: {item.get('ip', 'Unknown')}")
        print(f"Risk: {item.get('risk_level', 'Unknown')} - {item.get('risk_explanation', '')}")
        for label, key in (
            ("Country", "country"),
            ("ISP", "isp"),
            ("Network/ASN owner", "network_owner"),
            ("ASN", "network_asn"),
            ("AbuseIPDB score", "abuse_score"),
            ("AbuseIPDB total reports (30d)", "abuse_total_reports"),
            ("Proxy/Tor", "proxy_signal"),
            ("Hosting/cloud", "hosting_origin"),
            ("Relay/bounced", "relay_signal"),
            ("Kubernetes", "kubernetes_signal"),
        ):
            print(f"  {label}: {item.get(key) if item.get(key) is not None else 'Unknown'}")
        for provider in item.get("providers", []):
            detail = provider.get("error") or provider.get("data", {})
            print(f"  {provider.get('provider')}: {provider.get('status')} ({detail})")
    for error in payload.get("input_errors", []):
        location = f"Line {error['line_number']}: " if error.get("line_number") else ""
        print(f"Input issue: {location}{error.get('message', 'Invalid input')}")
    if outcome.get("archived_to"):
        print(f"Input archived: {outcome['archived_to']}")
    if outcome.get("archive_error"):
        print(f"Input retained: {outcome['archive_error']}")


def show_collection_menu() -> None:
    """Render the collection submenu."""
    _show_header()
    print("\n" + "=" * MENU_WIDTH)
    print("Run Collection".center(MENU_WIDTH))
    print("=" * MENU_WIDTH)
    _print_menu_row("1. Organizational Awareness", "CVE/KEV/vendor matching intel")
    _print_menu_row("2. Articles", "Fetch + enrich article feed entries")
    _print_menu_row("3. GeoFeed", "Geopolitics feed scoring + comparison")
    _print_menu_row("4. Run All", "Execute all three collection pipelines")
    _print_menu_row("5. Back", "Return to main menu")
    print("=" * MENU_WIDTH)


def show_reports_menu() -> None:
    """Render the reports submenu."""
    _show_header()
    print("\n" + "=" * MENU_WIDTH)
    print("Reports".center(MENU_WIDTH))
    print("=" * MENU_WIDTH)
    _print_menu_row("1. Organizational Awareness", "Generate latest org-awareness report")
    _print_menu_row("2. Articles", "Generate latest articles report")
    _print_menu_row("3. GeoFeed", "Generate latest geofeed report")
    _print_menu_row("4. Executive Summary", "Summarize results over 2/7/30 day window")
    _print_menu_row("5. Back", "Return to main menu")
    print("=" * MENU_WIDTH)


def show_system_menu() -> None:
    """Render the system submenu."""
    _show_header()
    print("\n" + "=" * MENU_WIDTH)
    print("System".center(MENU_WIDTH))
    print("=" * MENU_WIDTH)
    _print_menu_row("1. Test connections", "Validate LLM and local runtime connectivity")
    _print_menu_row("2. Exit", "Close the application")
    _print_menu_row("3. Back", "Return to main menu")
    print("=" * MENU_WIDTH)


def show_configuration_menu() -> None:
    """Render the configuration submenu."""
    _show_header()
    print("\n" + "=" * MENU_WIDTH)
    print("Configuration".center(MENU_WIDTH))
    print("=" * MENU_WIDTH)
    _print_menu_row("1. Show loaded config", "Dump full runtime config JSON")
    _print_menu_row("2. Show active source profile", "Show profile and enabled source details")
    _print_menu_row("3. List available profiles", "Show selectable profile names")
    _print_menu_row("4. Switch active profile", "Change active source profile now")
    _print_menu_row("5. Back", "Return to main menu")
    print("=" * MENU_WIDTH)


def show_loaded_config(config: dict[str, Any]) -> None:
    """Render loaded configuration as formatted JSON."""
    _show_header()
    print("\n--- Configuration: Show loaded config ---")
    runtime = config.get("runtime", {}) if isinstance(config.get("runtime"), dict) else {}
    sources_runtime = config.get("sources_runtime", {}) if isinstance(config.get("sources_runtime"), dict) else {}
    print(f"Active profile: {runtime.get('active_profile', 'standard')}")
    print(f"Enabled sources: {sources_runtime.get('enabled_sources_count', 0)}")
    groups = sources_runtime.get("source_groups", {})
    if isinstance(groups, dict) and groups:
        print("Source groups:")
        for group, ids in groups.items():
            if isinstance(ids, list):
                print(f"- {group}: {len(ids)}")
    print("")
    print(json.dumps(config, indent=2, sort_keys=True))


def show_active_source_profile(runtime: dict[str, Any]) -> None:
    """Render active source profile details and enabled source overview."""
    _show_header()
    print("\n--- Configuration: Active source profile ---")
    print(f"Active profile: {runtime.get('active_profile', 'unknown')}")
    print(f"Description: {runtime.get('profile_description', '')}")
    print(f"Enabled sources: {runtime.get('enabled_sources_count', 0)}")
    grouped = runtime.get("source_groups", {})
    if isinstance(grouped, dict) and grouped:
        print("Groupings:")
        for group, ids in grouped.items():
            count = len(ids) if isinstance(ids, list) else 0
            print(f"- {group}: {count}")

    by_category = runtime.get("category_sources", {})
    if isinstance(by_category, dict):
        print("Category mapping:")
        for category, ids in by_category.items():
            count = len(ids) if isinstance(ids, list) else 0
            print(f"- {category}: {count}")

    enabled_sources = runtime.get("enabled_sources", [])
    if isinstance(enabled_sources, list) and enabled_sources:
        print("Enabled source IDs:")
        for source in enabled_sources:
            if not isinstance(source, dict):
                continue
            source_id = str(source.get("id", ""))
            stubbed = bool(source.get("stubbed", False))
            suffix = " (stub)" if stubbed else ""
            print(f"- {source_id}{suffix}")


def show_available_profiles(profiles: list[str], active_profile: str) -> None:
    """Render available source profile names."""
    _show_header()
    print("\n--- Configuration: Available profiles ---")
    if not profiles:
        print("No profiles found under config/profiles.")
        return
    for name in profiles:
        suffix = " (active)" if name == active_profile else ""
        print(f"- {name}{suffix}")


def show_profile_selection_menu(profiles: list[str], active_profile: str) -> None:
    """Render numbered profile selection menu."""
    _show_header()
    print("\n--- Configuration: Switch active profile ---")
    if not profiles:
        print("No profiles available.")
        return
    for index, name in enumerate(profiles, start=1):
        suffix = " (active)" if name == active_profile else ""
        print(f"{index}. {name}{suffix}")
    print(f"{len(profiles) + 1}. Back")


def show_latest_result_folders(latest_by_category: dict[str, str]) -> None:
    """Render latest result folder path for each category."""
    _show_header()
    print("\n--- Results: Show latest result folders ---")
    for category, folder in latest_by_category.items():
        print(f"- {category}: {folder}")


def show_pipeline_output(run_dir: str) -> None:
    """Render a single pipeline run output path."""
    print(f"Output: {run_dir}")


def show_run_all_outputs(outputs: list[dict[str, str]]) -> None:
    """Render run output paths for all categories."""
    for item in outputs:
        print(f"- {item['category']}: {item['run_dir']}")


def show_report_output(report: ReportResult) -> None:
    """Render report output artifact paths."""
    print(f"Markdown: {report.artifacts['markdown']}")
    print(f"PDF: {report.artifacts['pdf']}")


def show_connection_results(preview: str) -> None:
    """Render system connection test output."""
    print("Connection test results:")
    print("- Filesystem: OK")
    print(f"- LLM Stub: OK ({preview})")
    print("- Network collectors: SKIPPED (offline stub mode)")


def show_invalid_selection() -> None:
    """Render invalid menu selection message."""
    print("Invalid selection.")


def show_exit_message() -> None:
    """Render exit message."""
    print("Exiting.")


def _print_menu_row(option_text: str, description: str) -> None:
    """Render one fixed-width menu row with right-side description."""
    left_width = 20
    left = option_text.ljust(left_width)
    right = description[: MENU_WIDTH - left_width - 3]
    print(f"{left} | {right}")
