"""Prompt/input helpers for the TIC CLI."""

from __future__ import annotations


def ask_choice(prompt: str = "Select option: ") -> str:
    """Read and normalize a menu selection from stdin."""
    return input(prompt).strip()


def ask_ip_address() -> str:
    """Prompt for one IP address without altering the entered value."""
    return input("Enter one public IPv4 or IPv6 address: ").strip()


def ask_confirmation(prompt: str) -> bool:
    """Return true only for an explicit yes response."""
    return input(prompt).strip().casefold() in {"y", "yes"}


def wait_for_continue(prompt: str = "\nPress Enter to continue...") -> None:
    """Pause until user confirms to return to menu."""
    input(prompt)


def ask_lookback_hours(default_hours: int) -> int:
    """Prompt user for lookback window in hours and validate positive integer input."""
    while True:
        raw = input("Specify how many hours to look back, press enter for default 24 hours! ").strip()
        if not raw:
            return default_hours
        try:
            value = int(raw)
        except ValueError:
            print("Invalid input. Enter a whole number of hours (e.g. 49).")
            continue
        if value <= 0:
            print("Hours must be greater than 0.")
            continue
        return value


def ask_executive_summary_days(default_days: int = 7, allowed_days: tuple[int, ...] = (2, 7, 30)) -> int:
    """Prompt for executive summary lookback days with fixed, validated options."""
    allowed = tuple(sorted({int(day) for day in allowed_days if int(day) > 0}))
    if not allowed:
        allowed = (2, 7, 30)
    if default_days not in allowed:
        default_days = allowed[0]

    options = "/".join(str(day) for day in allowed)
    while True:
        raw = input(
            f"Select executive summary window in days ({options}), press enter for default {default_days}: "
        ).strip()
        if not raw:
            return default_days
        try:
            value = int(raw)
        except ValueError:
            print(f"Invalid input. Choose one of: {options}.")
            continue
        if value not in allowed:
            print(f"Invalid option. Choose one of: {options}.")
            continue
        return value
