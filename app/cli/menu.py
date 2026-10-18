"""Interactive terminal menu coordinator for TIC."""

from __future__ import annotations

import logging
from dataclasses import dataclass
from typing import Any

from app.cli.actions import MenuActions
from app.cli import display, prompts
from app.storage.repository import Repository


@dataclass
class MenuApp:
    """Runs the interactive command-line menu loop."""

    repository: Repository
    logger: logging.Logger
    config: dict[str, Any]

    def __post_init__(self) -> None:
        self.actions = MenuActions(repository=self.repository, logger=self.logger, config=self.config)

    def run(self) -> None:
        """Start the main menu loop."""
        while True:
            display.clear_screen()
            display.show_main_menu()
            choice = prompts.ask_choice()

            if choice == "1":
                self._menu_collection()
            elif choice == "2":
                self._menu_reports()
            elif choice == "3":
                self._menu_configuration()
            elif choice == "4":
                display.clear_screen()
                display.show_latest_result_folders(self.actions.latest_result_folders())
                prompts.wait_for_continue()
            elif choice == "5":
                self._menu_ip_reputation()
            elif choice == "6":
                if self._menu_system_exit_selected():
                    break
            elif choice == "7":
                self.actions.open_web_ui()
            elif choice == "8":
                display.show_exit_message()
                break
            else:
                display.show_invalid_selection()
                prompts.wait_for_continue()

    def _menu_ip_reputation(self) -> None:
        """Handle manual lookup and explicit inbox scan actions."""
        display.clear_screen()
        display.show_ip_reputation_menu()
        choice = prompts.ask_choice()
        if choice == "1":
            display.clear_screen()
            try:
                outcome = self.actions.lookup_ip_reputation(prompts.ask_ip_address())
            except ValueError as exc:
                print(f"Lookup not started: {exc}")
            except OSError as exc:
                print(f"Could not save the lookup report: {exc}")
            else:
                display.show_ip_reputation_outcome(outcome)
            prompts.wait_for_continue()
        elif choice == "2":
            display.clear_screen()
            files = self.actions.ip_reputation_inbox_files()
            if not files:
                print("No .txt or .md files found in data/ip_reputation/inbox.")
                prompts.wait_for_continue()
                return
            display.show_ip_reputation_inbox(files)
            print("Each valid public IP will be sent to providers with configured API keys.")
            selection = input("Enter a file number, A to scan all, or press Enter to cancel: ").strip()
            if not selection:
                print("Scan cancelled.")
            elif selection.casefold() == "a":
                if not prompts.ask_confirmation("Scan all listed files now? [y/N]: "):
                    print("Scan cancelled.")
                else:
                    for outcome in self.actions.scan_ip_reputation_inbox():
                        print("\n" + "-" * 62)
                        display.show_ip_reputation_outcome(outcome)
            elif selection.isdecimal() and 1 <= int(selection) <= len(files):
                path = files[int(selection) - 1]
                for outcome in self.actions.scan_ip_reputation_inbox({path.name}):
                    print("\n" + "-" * 62)
                    display.show_ip_reputation_outcome(outcome)
            else:
                print("Invalid file selection.")
            prompts.wait_for_continue()

    def _menu_collection(self) -> None:
        display.clear_screen()
        display.show_collection_menu()
        choice = prompts.ask_choice()

        if choice == "1":
            default_hours = self._default_lookback("organizational_awareness")
            lookback_hours = prompts.ask_lookback_hours(default_hours)
            display.clear_screen()
            result = self.actions.run_organizational_awareness(lookback_hours=lookback_hours)
            display.show_pipeline_output(result["run_dir"])
            prompts.wait_for_continue()
        elif choice == "2":
            default_hours = self._default_lookback("articles")
            lookback_hours = prompts.ask_lookback_hours(default_hours)
            display.clear_screen()
            result = self.actions.run_articles(lookback_hours=lookback_hours)
            display.show_pipeline_output(result["run_dir"])
            prompts.wait_for_continue()
        elif choice == "3":
            default_hours = self._default_lookback("geofeed")
            lookback_hours = prompts.ask_lookback_hours(default_hours)
            display.clear_screen()
            result = self.actions.run_geofeed(lookback_hours=lookback_hours)
            display.show_pipeline_output(result["run_dir"])
            prompts.wait_for_continue()
        elif choice == "4":
            default_hours = self._default_lookback("organizational_awareness")
            lookback_hours = prompts.ask_lookback_hours(default_hours)
            display.clear_screen()
            outputs = self.actions.run_all_collections(lookback_hours=lookback_hours)
            display.show_run_all_outputs(outputs)
            prompts.wait_for_continue()

    def _menu_reports(self) -> None:
        display.clear_screen()
        display.show_reports_menu()
        choice = prompts.ask_choice()

        if choice == "1":
            display.clear_screen()
            report = self.actions.generate_category_report("organizational_awareness")
            display.show_report_output(report)
            prompts.wait_for_continue()
        elif choice == "2":
            display.clear_screen()
            report = self.actions.generate_category_report("articles")
            display.show_report_output(report)
            prompts.wait_for_continue()
        elif choice == "3":
            display.clear_screen()
            report = self.actions.generate_category_report("geofeed")
            display.show_report_output(report)
            prompts.wait_for_continue()
        elif choice == "4":
            display.clear_screen()
            default_days = self._default_exec_summary_days()
            allowed_days = self._allowed_exec_summary_days()
            lookback_days = prompts.ask_executive_summary_days(default_days, allowed_days)
            display.clear_screen()
            report = self.actions.generate_executive_summary(lookback_days=lookback_days)
            display.show_report_output(report)
            prompts.wait_for_continue()

    def _menu_configuration(self) -> None:
        """Render and handle configuration submenu actions."""
        display.clear_screen()
        display.show_configuration_menu()
        choice = prompts.ask_choice()
        if choice == "1":
            display.clear_screen()
            display.show_loaded_config(self.config)
            prompts.wait_for_continue()
        elif choice == "2":
            display.clear_screen()
            display.show_active_source_profile(self.actions.active_source_profile())
            prompts.wait_for_continue()
        elif choice == "3":
            display.clear_screen()
            profiles = self.actions.available_profiles()
            active = self.actions.active_profile_name()
            display.show_available_profiles(profiles, active)
            prompts.wait_for_continue()
        elif choice == "4":
            self._menu_switch_profile()

    def _menu_switch_profile(self) -> None:
        """Show profile switch menu and apply selected profile immediately."""
        display.clear_screen()
        profiles = self.actions.available_profiles()
        active = self.actions.active_profile_name()
        display.show_profile_selection_menu(profiles, active)
        if not profiles:
            prompts.wait_for_continue()
            return

        choice = prompts.ask_choice()
        try:
            idx = int(choice)
        except ValueError:
            display.show_invalid_selection()
            prompts.wait_for_continue()
            return

        back_option = len(profiles) + 1
        if idx == back_option:
            return
        if idx < 1 or idx > len(profiles):
            display.show_invalid_selection()
            prompts.wait_for_continue()
            return

        selected = profiles[idx - 1]
        ok, message = self.actions.switch_profile(selected)
        display.clear_screen()
        print(message)
        if ok:
            self.config = self.actions.config
        prompts.wait_for_continue()

    def _menu_system_exit_selected(self) -> bool:
        display.clear_screen()
        display.show_system_menu()
        choice = prompts.ask_choice()
        if choice == "1":
            display.clear_screen()
            preview = self.actions.test_connections()
            display.show_connection_results(preview)
            prompts.wait_for_continue()
            return False
        if choice == "2":
            display.show_exit_message()
            return True
        return False

    def _default_lookback(self, category: str) -> int:
        """Return configured default lookback hours for a pipeline category."""
        block = self.config.get(category, {})
        if isinstance(block, dict):
            try:
                value = int(block.get("lookback_hours", 24))
                if value > 0:
                    return value
            except (TypeError, ValueError):
                pass
        return 24

    def _default_exec_summary_days(self) -> int:
        """Return configured default lookback days for executive summaries."""
        reports_cfg = self.config.get("reports", {})
        if isinstance(reports_cfg, dict):
            try:
                value = int(reports_cfg.get("executive_summary_default_days", 7))
                if value > 0:
                    return value
            except (TypeError, ValueError):
                pass
        return 7

    def _allowed_exec_summary_days(self) -> tuple[int, ...]:
        """Return allowed lookback day options for executive summaries."""
        reports_cfg = self.config.get("reports", {})
        if isinstance(reports_cfg, dict):
            raw = reports_cfg.get("executive_summary_allowed_days", [2, 7, 30])
            if isinstance(raw, list):
                values: list[int] = []
                for item in raw:
                    try:
                        value = int(item)
                    except (TypeError, ValueError):
                        continue
                    if value > 0:
                        values.append(value)
                unique = tuple(sorted(set(values)))
                if unique:
                    return unique
        return (2, 7, 30)
