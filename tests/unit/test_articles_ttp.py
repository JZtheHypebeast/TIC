"""MITRE ATT&CK techniques per article: what counts as evidence and what does not."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from app.services.articles.cleaner import clean_article_text
from app.services.articles.classifier import extract_iocs
from app.services.articles.orchestrator import _merge_validated_llm_iocs, _reclassify_ioc_type
from app.services.articles.sections import ADVICE, INDICATORS, STORY, map_sections, section_at
from app.services.articles.ttp import _RULES, current_technique, extract_techniques, load_catalog, merge_techniques, repeated_lines


def ids(text: str, **kwargs) -> list[str]:
    return [row["id"] for row in extract_techniques(text, **kwargs)]


class TechniqueEvidenceTest(unittest.TestCase):
    def test_behaviour_in_the_story_gives_a_technique_with_its_sentence(self) -> None:
        rows = extract_techniques("To persist, the agent created a scheduled task named SystemUpdate that runs the implant every hour.")
        self.assertEqual([(row["id"], row["tactic"], row["basis"]) for row in rows], [("T1053.005", "Execution", "described")])
        self.assertIn("SystemUpdate", rows[0]["evidence"])

    def test_tactic_and_name_come_from_attack_not_from_the_model(self) -> None:
        row = extract_techniques("The operators deployed a web shell on the exposed server to keep access.")[0]
        self.assertEqual((row["id"], row["name"], row["tactic"]), ("T1505.003", "Web Shell", "Persistence"))

    def test_sub_technique_replaces_its_parent(self) -> None:
        text = "The group sent phishing emails to staff. Each phishing email carried a malicious link to a fake login page."
        found = ids(text)
        self.assertIn("T1566.002", found)
        self.assertNotIn("T1566", found)

    def test_what_a_flaw_could_allow_is_not_an_observed_technique(self) -> None:
        for sentence in (
            "An attacker could exploit the flaw in the firewall to deploy a web shell on the server.",
            "Successful exploitation of the vulnerability may allow attackers to run PowerShell commands on the server.",
            "CVE-2026-76519 can allow a malicious email attachment to lead to arbitrary file writes.",
            "Attackers can use the same AI models to find flaws in any server.",
        ):
            with self.subTest(sentence):
                self.assertEqual(ids(sentence), [])

    def test_advice_and_negation_are_not_observed_techniques(self) -> None:
        for sentence in (
            "Defenders should monitor for scheduled task creation and new web shells on servers.",
            "Disable PowerShell for users who do not need it and review the startup folder.",
            "The binary has no persistence, payload download or anti-analysis logic at all.",
            "The company said no ransomware attack had been confirmed as of October 27.",
        ):
            with self.subTest(sentence):
                self.assertEqual(ids(sentence), [])

    def test_background_about_other_campaigns_is_not_this_attack(self) -> None:
        for sentence in (
            "Previous attack chains documented by Elastic have led to DLL sideloading of the loader.",
            "Since November 2021, CISA has flagged 38 Ivanti vulnerabilities, including 12 abused in ransomware attacks.",
            "This includes the SolarWinds software supply chain compromise in December 2020.",
            "Credential stuffing attacks are a major concern for retailers during peak shopping season.",
        ):
            with self.subTest(sentence):
                self.assertEqual(ids(sentence), [])

    def test_sentences_about_other_things_do_not_trigger_rules(self) -> None:
        for sentence in (
            "Russian media screenshots reportedly showed messages referencing nuclear warheads.",
            "Brotli is a lossless compression algorithm and data format developed by Google.",
            "Microsoft has released an update to remove trust in certificates associated with the authority.",
        ):
            with self.subTest(sentence):
                self.assertEqual(ids(sentence), [])

    def test_encrypted_data_is_not_ransomware(self) -> None:
        self.assertNotIn("T1486", ids("The operators also planted encrypted fallback C2 data within the comments of benign GitHub issues."))
        self.assertIn("T1486", ids("The attackers then deployed LockBit ransomware across the virtual machines in the network."))

    def test_headlines_of_other_stories_are_ignored(self) -> None:
        self.assertEqual(ids("Cisco Patches Actively Exploited ASA and FTD VPN Flaw That Can Crash Firewalls"), [])
        self.assertEqual(ids("Chinese Hackers Use AI-Powered ARTEX to Target Over 200 Organizations Worldwide"), [])

    def test_lines_repeated_across_articles_are_promotion(self) -> None:
        promo = "Once attackers are using valid credentials, prevention drops sharply."
        repeated = repeated_lines([f"Story {n}.\n{promo}" for n in range(3)])
        self.assertIn(promo, repeated)
        self.assertEqual(ids(promo, ignore_lines=repeated), [])

    def test_detection_queries_and_advice_sections_are_skipped(self) -> None:
        self.assertEqual(ids('if(parsed_lookup = 0 and (tool in ("whoami", "hostname", "ifconfig", "netstat"), "discovery", "none"))'), [])
        filler = "The loader unpacked itself on the host and waited for the next stage of the operation. " * 12
        self.assertEqual(ids(f"{filler}\nRecommendations\nAttackers used web shells against unpatched servers, so review your exposed servers."), [])

    def test_reports_about_products_and_opinion_get_no_behaviour_rules(self) -> None:
        text = "Attackers used stolen credentials and deployed web shells on the servers of the victims."
        self.assertTrue(ids(text))
        self.assertEqual(ids(text, classification="opinion_editorial"), [])
        self.assertEqual(ids(text, classification="product_update"), [])

    def test_stated_ids_need_attack_context_and_map_retired_ids_forward(self) -> None:
        rows = extract_techniques("MITRE ATT&CK mapping\nT1562.001\nT1574.002\nT9999")
        self.assertEqual({row["id"]: row["basis"] for row in rows}, {"T1685": "stated", "T1574.001": "stated"})
        self.assertEqual(ids("The Cisco T1600 appliance was shipped in March to the new site."), [])

    def test_cited_reports_add_techniques_without_overriding_the_articles_own(self) -> None:
        own = extract_techniques("The operators deployed a web shell on the exposed server to keep access.")
        cited = extract_techniques("The operators deployed a web shell on another exposed server. Later they ran Mimikatz on the host to get passwords.", source="https://vendor.example/report")
        merged = merge_techniques(own, cited)
        by_id = {row["id"]: row for row in merged}
        self.assertNotIn("source", by_id["T1505.003"])
        self.assertEqual(by_id["T1003.001"]["source"], "https://vendor.example/report")

    def test_every_rule_points_at_a_current_technique(self) -> None:
        catalog = load_catalog()
        for technique, _pattern in _RULES:
            with self.subTest(technique):
                self.assertIn(technique, catalog)
                self.assertEqual(current_technique(technique, catalog), technique)
                self.assertTrue(catalog[technique].get("tactics"))


class SectionMapTest(unittest.TestCase):
    STORY_TEXT = "The attackers moved through the network over several weeks and stole data from the servers. " * 6

    def test_indicator_section_runs_from_its_heading_to_the_next_section(self) -> None:
        text = f"{self.STORY_TEXT}\nIndicators of Compromise\nevil-cdn.com\n45.12.9.8\nConclusion\nThe campaign continues."
        spans = map_sections(text)
        self.assertEqual(section_at(spans, text.index("evil-cdn.com")), INDICATORS)
        self.assertEqual(section_at(spans, text.index("The campaign")), STORY)

    def test_a_table_of_contents_does_not_open_an_indicator_section(self) -> None:
        text = f"Contents\nIntroduction\nIndicators of Compromise\nConclusion\n{self.STORY_TEXT}"
        self.assertEqual(map_sections(text), [(0, STORY)])

    def test_menus_at_the_top_are_not_advice(self) -> None:
        text = f"Related Unit 42 Topics\nMicrosoft Defender\nLearn More\n{self.STORY_TEXT}\nMitigation guidance\nPatch now."
        spans = map_sections(text)
        self.assertEqual(section_at(spans, text.index("attackers")), STORY)
        self.assertEqual(section_at(spans, text.index("Patch now")), ADVICE)

    def test_a_detection_column_does_not_close_an_indicator_table(self) -> None:
        text = f"{self.STORY_TEXT}\nIoCs\nSHA-1\nFilename\nDetection\n32d0c3300825b0bb991c4a8f1e6244f0ad2da989\nyinkaroj.exe\nWin64/Stealc.A"
        self.assertEqual(section_at(map_sections(text), text.index("yinkaroj.exe")), INDICATORS)


class CleanerTest(unittest.TestCase):
    def test_sentences_mentioning_cookies_or_privacy_are_kept(self) -> None:
        page = "<p>The stealer exfiltrates session cookies and saved passwords from every browser profile on the machine to its server.</p><p>Accept cookies</p>" + "<p>The operators reused the same panel across several campaigns this year and later moved to new servers.</p>"
        text = clean_article_text(page, min_words=5)
        self.assertIn("session cookies", text)
        self.assertNotIn("Accept cookies", text)

    def test_line_breaks_keep_indicator_lists_apart(self) -> None:
        text = clean_article_text("<pre>45.12.9.8<br>91.92.243.10<br/>5.2.71.18</pre>" + "<p>" + "word " * 40 + "</p>", min_words=5)
        self.assertIn("45.12.9.8\n91.92.243.10\n5.2.71.18", text)

    def test_sidebar_of_other_stories_is_cut(self) -> None:
        page = "<p>" + "The attackers moved through the network and stole data. " * 20 + "</p><p>Top Stories This Week</p><p>Cisco Patches Actively Exploited ASA Flaw</p>"
        self.assertNotIn("Cisco Patches", clean_article_text(page))


class IocMergeTest(unittest.TestCase):
    def test_model_values_pass_the_same_screen_and_get_their_real_type(self) -> None:
        raw = "Indicators of Compromise\n185.186.245[.]144\nc:\\windows\\temp\\svchosts.exe\nAttackers used chatgpt.com and https://<10-char-hex>.nxcli.io/wp-admin/key.php in lures."
        merged = _merge_validated_llm_iocs(
            base_iocs=[],
            llm_iocs=[
                {"type": "domain", "value": "185.186.245.144"},
                {"type": "filename", "value": "c:\\windows\\temp\\svchosts.exe"},
                {"type": "domain", "value": "chatgpt.com"},
                {"type": "url", "value": "https://<10-char-hex>.nxcli.io/wp-admin/key.php"},
                {"type": "function", "value": "Console.Clear"},
            ],
            raw_text=raw,
        )
        self.assertEqual([(row["type"], row["value"]) for row in merged], [("ip", "185.186.245.144"), ("path", "c:\\windows\\temp\\svchosts.exe")])
        self.assertTrue(all(row["origin"] == "llm" for row in merged))
        self.assertEqual(_reclassify_ioc_type("filetype", "report.pdf"), "filetype")

    def test_every_kept_value_says_why_and_rejected_ones_are_reported(self) -> None:
        rejected: list[dict] = []
        kept = extract_iocs("The C2 server evil-cdn[.]com was contacted. See learn.microsoft.com for details and run cmd.exe to check.", rejected=rejected)
        self.assertEqual([(row["value"], row["evidence"], row["confidence"], row.get("role")) for row in kept], [("evil-cdn.com", "defanged", "high", "C2")])
        self.assertEqual({row["value"]: row["reason"] for row in rejected}, {"learn.microsoft.com": "benign_service", "cmd.exe": "system_program"})


class CatalogTest(unittest.TestCase):
    def test_catalog_is_current_and_keeps_old_ids_resolvable(self) -> None:
        path = Path(__file__).resolve().parents[2] / "config" / "mitre" / "enterprise_attack_techniques.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        catalog = load_catalog()
        self.assertEqual(data["version"], "20.0")
        self.assertEqual(current_technique("T1562.001", catalog), "T1685")
        self.assertEqual(current_technique("T1574.002", catalog), "T1574.001")
        self.assertEqual(current_technique("T9999", catalog), "")


if __name__ == "__main__":
    unittest.main()
