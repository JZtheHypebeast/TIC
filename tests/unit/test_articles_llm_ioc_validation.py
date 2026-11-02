"""Unit tests for LLM IOC normalization/validation guardrails."""

from __future__ import annotations

import unittest

from app.services.llm.prompts.articles import build_prompt_from_raw
from app.services.articles.orchestrator import (
    _ioc_value_present_in_text,
    _merge_validated_llm_iocs,
    _normalize_ioc_type,
    _normalize_ioc_value,
)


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

    def test_llm_hash_type_aliases_merge_with_extracted_hashes(self) -> None:
        sha1 = "007137599bc4d69ee952a5228b5fcb2c3b9a95a7"
        raw_text = f"Aokigahara SHA1\n{sha1}"
        merged = _merge_validated_llm_iocs(
            base_iocs=[{"type": "hash", "value": sha1, "algorithm": "sha1"}],
            llm_iocs=[{"type": "SHA-1", "value": sha1.upper()}, {"type": "sha256", "value": "not-a-hash"}],
            raw_text=raw_text,
        )
        self.assertEqual(merged, [{"type": "hash", "value": sha1, "algorithm": "sha1"}])

    def test_type_aliases(self) -> None:
        self.assertEqual(_normalize_ioc_type("IPv4 address"), "ip")
        self.assertEqual(_normalize_ioc_type("FQDN"), "domain")
        self.assertEqual(_normalize_ioc_type("e-mail"), "email")
        self.assertEqual(_normalize_ioc_type("file_hash"), "hash")

    def test_any_defang_style_counts_as_present(self) -> None:
        raw_text = "C2 at evil-cdn(.)com and 45.12.9{.}8, lures from billing[@]secure-pay[.]top via hxxps://evil-cdn(.)com/a"
        self.assertTrue(_ioc_value_present_in_text("domain", "evil-cdn.com", raw_text))
        self.assertTrue(_ioc_value_present_in_text("ip", "45.12.9.8", raw_text))
        self.assertTrue(_ioc_value_present_in_text("email", "billing@secure-pay.top", raw_text))
        self.assertTrue(_ioc_value_present_in_text("url", "https://evil-cdn.com/a", raw_text))
        self.assertFalse(_ioc_value_present_in_text("ip", "45.12.9.80", raw_text))

    def test_the_model_is_not_asked_for_techniques(self) -> None:
        prompt = build_prompt_from_raw({"title": "t", "url": "https://x.example/a", "raw_text": "text"})
        self.assertNotIn("mitre", prompt.lower())

    def test_rejects_domain_with_unknown_tld(self) -> None:
        self.assertEqual(_normalize_ioc_value("domain", "CL.TE"), "")
        self.assertEqual(_normalize_ioc_value("domain", "stage2-panel[.]icu"), "stage2-panel.icu")


if __name__ == "__main__":
    unittest.main()

