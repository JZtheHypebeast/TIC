"""Unit tests for menu behavior."""

from __future__ import annotations

import logging
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from app.cli.menu import MenuApp
from app.storage.repository import Repository


class MenuTest(unittest.TestCase):
    """Validates menu system exit branch."""

    def test_system_exit_selection_returns_true(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            app = MenuApp(
                repository=Repository(results_root=Path(tmp)),
                logger=logging.getLogger("test"),
                config={},
            )
            with patch("app.cli.prompts.ask_choice", return_value="2"):
                self.assertTrue(app._menu_system_exit_selected())


if __name__ == "__main__":
    unittest.main()
