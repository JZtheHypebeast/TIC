"""Prompt/input helpers for the TIC CLI."""

from __future__ import annotations


def ask_choice(prompt: str = "Select option: ") -> str:
    """Read and normalize a menu selection from stdin."""
    return input(prompt).strip()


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
