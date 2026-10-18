"""Configuration persistence and profile selection regression tests."""

from __future__ import annotations

import logging
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from app.cli.actions import MenuActions
from app.core.settings import load_settings
from app.storage.repository import Repository


class WebConfigurationTest(unittest.TestCase):
    def test_profile_and_user_settings_persist_across_settings_reload(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            config_dir = root / "config"
            profiles = config_dir / "profiles"
            profiles.mkdir(parents=True)
            (config_dir / "default.yaml").write_text(
                "profiles:\n  default: alpha\nllm:\n  provider: ollama\n  enabled: true\n  timeout_seconds: 120\n",
                encoding="utf-8",
            )
            (profiles / "alpha.yaml").write_text("source_profile:\n  name: alpha\n", encoding="utf-8")
            (profiles / "beta.yaml").write_text("source_profile:\n  name: beta\n", encoding="utf-8")
            with patch.dict(os.environ, {"TIC_PROFILE": ""}):
                settings = load_settings(config_dir).data
                self.assertEqual(settings["llm"]["provider"], "ollama")
                self.assertTrue(settings["llm"]["enabled"])
                actions = MenuActions(
                    repository=Repository(results_root=root / "results"),
                    logger=logging.getLogger("test-profile-persistence"),
                    config=settings,
                )
                ok, message = actions.switch_profile("beta")
                self.assertTrue(ok, message)
                self.assertEqual(actions.active_profile_name(), "beta")
                reloaded = load_settings(config_dir).data
                self.assertEqual(reloaded["runtime"]["active_profile"], "beta")
                self.assertEqual(reloaded["source_profile"]["name"], "beta")
                self.assertEqual(os.environ["TIC_PROFILE"], "beta")


if __name__ == "__main__":
    unittest.main()
