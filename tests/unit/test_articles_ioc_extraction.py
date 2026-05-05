"""Unit tests for article IOC extraction quality."""

from __future__ import annotations

import unittest

from app.services.articles.classifier import extract_iocs


class ArticlesIocExtractionTest(unittest.TestCase):
    """Validates deterministic IOC extraction behavior for known edge cases."""

    def test_ip_details_use_domain_mapping_context(self) -> None:
        text = (
            "Users are recommended to block access to "
            "'checkmarx.cx => 91[.]195[.]240[.]123' and "
            "'audit.checkmarx.cx => 94[.]154[.]172[.]43'."
        )
        iocs = extract_iocs(text)
        ip_map = {item.get("value"): item for item in iocs if item.get("type") == "ip"}

        self.assertIn("91.195.240.123", ip_map)
        self.assertIn("94.154.172.43", ip_map)
        self.assertEqual(ip_map["91.195.240.123"].get("details"), "mapped domain checkmarx.cx")
        self.assertEqual(ip_map["94.154.172.43"].get("details"), "mapped domain audit.checkmarx.cx")

    def test_scoped_npm_package_version_is_extracted(self) -> None:
        text = "Impacted package was @bitwarden/cli@2026.4.0 during the exposure window."
        iocs = extract_iocs(text)
        packages = {item.get("value") for item in iocs if item.get("type") == "package"}
        self.assertIn("@bitwarden/cli==2026.4.0", packages)


if __name__ == "__main__":
    unittest.main()
