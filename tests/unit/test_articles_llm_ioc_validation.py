"""Unit tests for LLM IOC normalization/validation guardrails."""

from __future__ import annotations

import unittest

from app.services.articles.orchestrator import _ioc_value_present_in_text, _normalize_ioc_value


class ArticlesLlmIocValidationTest(unittest.TestCase):
    """Covers IOC post-processing edge cases that caused noisy outputs."""

    def test_rejects_noise_package_token(self) -> None:
        self.assertEqual(_normalize_ioc_value("package", "and==2026.4.0"), "")
        self.assertEqual(_normalize_ioc_value("package", "to==2026.4.0"), "")

    def test_accepts_scoped_package_token(self) -> None:
        self.assertEqual(
            _normalize_ioc_value("package", "@bitwarden/cli==2026.4.0"),
            "@bitwarden/cli==2026.4.0",
        )

    def test_rejects_truncated_url_match(self) -> None:
        raw_text = "Data was sent to audit.checkmarx[.]cx over HTTPS."
        value = "https://audit.checkmarx"
        self.assertFalse(_ioc_value_present_in_text("url", value, raw_text))

    def test_accepts_defanged_url_host_match(self) -> None:
        raw_text = "Data was sent to audit.checkmarx[.]cx over HTTPS."
        value = "https://audit.checkmarx.cx"
        self.assertTrue(_ioc_value_present_in_text("url", value, raw_text))


if __name__ == "__main__":
    unittest.main()

