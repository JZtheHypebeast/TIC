"""Unit tests for indicator memory across runs and the shareable indicator package."""

from __future__ import annotations

import csv
import io
import json
import logging
import re
import tempfile
import unittest
import zlib
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

from app.pipelines import articles as articles_pipeline
from app.reporting.builders import articles_pdf
from app.reporting.builders.pdf_layout import report_marking
from app.reporting.executive_stats import INDICATOR_TYPES
from app.services.articles.ioc_memory import (
    IOC_LABELS,
    RENEW_AFTER_DAYS,
    ExpiryPolicy,
    NeverBlock,
    active_blocklist,
    defang,
    intended_use,
    known_indicators,
    remember_iocs,
)
from app.services.export.ioc_package import hunt_queries, run_rows, write_ioc_package
from app.storage.repository import Repository
from app.web.server import _result_runs

TODAY = date(2026, 11, 2)
NOW = datetime(2026, 11, 2, 18, 0, tzinfo=timezone.utc)
SHA256 = "158215c7371e868f3d0c7fd2e92f05026a8678a3635629d89bd6042ee543278a"
MD5 = "5318f29ef434341d989d543b14fd2a48"


def ioc(kind: str, value: str, confidence: str = "high", **fields) -> dict:
    return {"type": kind, "value": value, "confidence": confidence, "evidence": "indicator_section", **fields}


def article(url: str, *iocs: dict, title: str = "Report") -> dict:
    return {"title": title, "url": url, "source": "feed", "iocs": list(iocs)}


def store_run(root: Path, day: str, items: list[dict], *, packaged: bool = True, time: str = "120000") -> Path:
    """A finished earlier run: its JSON, and when packaged, the marker of a finished package."""
    run_dir = root / "articles" / day / time
    run_dir.mkdir(parents=True)
    (run_dir / "articles.json").write_text(json.dumps({"items": items}), encoding="utf-8")
    if packaged:
        (run_dir / "iocs").mkdir()
        (run_dir / "iocs" / "README.txt").write_text("done", encoding="utf-8")
    return run_dir


def read_csv(path: Path) -> list[dict[str, str]]:
    return list(csv.DictReader(io.StringIO(path.read_text(encoding="utf-8-sig"))))


class TempResults(unittest.TestCase):
    def setUp(self) -> None:
        holder = tempfile.TemporaryDirectory()
        self.addCleanup(holder.cleanup)
        self.root = Path(holder.name)

    def remember(self, items: list[dict], *, today: date = TODAY, never_block: NeverBlock | None = None) -> dict:
        return remember_iocs(items, self.root, today=today, never_block=never_block or NeverBlock())


class MemoryTest(TempResults):
    def test_a_first_sighting_is_new_and_goes_to_the_load_files(self) -> None:
        items = [article("https://a.example/1", ioc("ip", "45.9.148.1"))]
        summary = self.remember(items)
        row = items[0]["iocs"][0]
        self.assertEqual((row["status"], row["first_seen"], row["report_count"], row["use"], row["load"]), ("new", "2026-11-02", 1, "block", True))
        self.assertEqual((summary["new"], summary["seen_before"], summary["to_load"]), (1, 0, 1))

    def test_an_earlier_report_gives_its_date_and_counts_as_another_report(self) -> None:
        store_run(self.root, "20261020", [article("https://a.example/1", ioc("ip", "45.9.148.1", load=True))])
        items = [article("https://b.example/2", ioc("ip", "45.9.148.1"))]
        summary = self.remember(items)
        row = items[0]["iocs"][0]
        self.assertEqual((row["status"], row["first_seen"], row["report_count"]), ("seen_before", "2026-10-20", 2))
        self.assertEqual((summary["new"], summary["seen_before"]), (0, 1))

    def test_the_same_article_collected_twice_is_one_report(self) -> None:
        store_run(self.root, "20261020", [article("https://a.example/1", ioc("ip", "45.9.148.1"))])
        items = [article("https://a.example/1", ioc("ip", "45.9.148.1"))]
        self.remember(items)
        self.assertEqual(items[0]["iocs"][0]["report_count"], 1)

    def test_the_comparison_ignores_case(self) -> None:
        store_run(self.root, "20261020", [article("https://a.example/1", ioc("hash", MD5.upper()))])
        items = [article("https://b.example/2", ioc("hash", MD5))]
        self.remember(items)
        self.assertEqual(items[0]["iocs"][0]["status"], "seen_before")

    def test_a_value_already_loaded_is_not_loaded_again(self) -> None:
        store_run(self.root, "20261030", [article("https://a.example/1", ioc("ip", "45.9.148.1", load=True))])
        items = [article("https://b.example/2", ioc("ip", "45.9.148.1"))]
        summary = self.remember(items)
        self.assertFalse(items[0]["iocs"][0]["load"])
        self.assertEqual(summary["to_load"], 0)

    def test_a_value_named_again_long_after_loading_is_renewed(self) -> None:
        day = TODAY - timedelta(days=RENEW_AFTER_DAYS)
        store_run(self.root, day.strftime("%Y%m%d"), [article("https://a.example/1", ioc("ip", "45.9.148.1", load=True))])
        items = [article("https://b.example/2", ioc("ip", "45.9.148.1"))]
        self.remember(items)
        self.assertTrue(items[0]["iocs"][0]["load"])

    def test_a_run_whose_package_never_finished_did_not_load_anything(self) -> None:
        store_run(self.root, "20261030", [article("https://a.example/1", ioc("ip", "45.9.148.1", load=True))], packaged=False)
        items = [article("https://b.example/2", ioc("ip", "45.9.148.1"))]
        self.remember(items)
        self.assertTrue(items[0]["iocs"][0]["load"])

    def test_a_run_older_than_the_evidence_rules_gives_a_date_but_was_never_loaded(self) -> None:
        store_run(self.root, "20261027", [article("https://a.example/1", {"type": "ip", "value": "45.9.148.1"})])
        items = [article("https://b.example/2", ioc("ip", "45.9.148.1"))]
        self.remember(items)
        row = items[0]["iocs"][0]
        self.assertEqual((row["first_seen"], row["load"]), ("2026-10-27", True))

    def test_the_current_run_folder_is_not_its_own_history(self) -> None:
        run_dir = store_run(self.root, "20261102", [article("https://a.example/1", ioc("ip", "45.9.148.1"))])
        items = [article("https://a.example/1", ioc("ip", "45.9.148.1"))]
        remember_iocs(items, self.root, today=TODAY, exclude_dir=run_dir, never_block=NeverBlock())
        self.assertEqual(items[0]["iocs"][0]["status"], "new")

    def test_damaged_runs_and_unknown_folders_are_skipped(self) -> None:
        damaged = self.root / "articles" / "20261030" / "120000"
        damaged.mkdir(parents=True)
        (damaged / "articles.json").write_text("{not json", encoding="utf-8")
        store_run(self.root, "notadate", [article("https://a.example/1", ioc("ip", "45.9.148.1"))])
        self.assertEqual(known_indicators(self.root), {})

    def test_use_follows_the_type_and_the_evidence(self) -> None:
        self.assertEqual(intended_use("ip", "high"), "block")
        self.assertEqual(intended_use("domain", "medium"), "detect")
        self.assertEqual(intended_use("email", "high"), "detect")
        self.assertEqual(intended_use("filetype", "high"), "hunt")
        self.assertEqual(intended_use("registry_key", "high"), "hunt")

    def test_stale_indicators_are_counted_once(self) -> None:
        store_run(self.root, "20260801", [article("https://a.example/1", ioc("ip", "45.9.148.1"))])
        store_run(self.root, "20261030", [article("https://b.example/2", ioc("ip", "45.9.148.2"))])
        self.assertEqual(self.remember([], today=date(2026, 10, 31))["expired_since_last_run"], 1)
        store_run(self.root, "20261031", [article("https://c.example/3", ioc("ip", "45.9.148.3"))])
        self.assertEqual(self.remember([], today=date(2026, 11, 1))["expired_since_last_run"], 0)

    def test_the_tracked_types_are_the_reported_types(self) -> None:
        self.assertEqual(set(IOC_LABELS), set(INDICATOR_TYPES))


class BlocklistTest(TempResults):
    def blocklist(self, today: date = TODAY, never_block: NeverBlock | None = None) -> list[str]:
        rows = active_blocklist(known_indicators(self.root), today=today, policy=ExpiryPolicy(), never_block=never_block or NeverBlock())
        return [row["value"] for row in rows]

    def test_only_high_confidence_network_values_and_hashes_qualify(self) -> None:
        store_run(self.root, "20261030", [article("https://a.example/1", ioc("ip", "45.9.148.1"), ioc("domain", "weak-evidence.top", "medium"), ioc("filetype", "loader.exe"))])
        self.assertEqual(self.blocklist(), ["45.9.148.1"])

    def test_values_from_runs_older_than_the_evidence_rules_never_qualify(self) -> None:
        store_run(self.root, "20261027", [article("https://a.example/1", {"type": "ip", "value": "45.9.148.1"})])
        self.assertEqual(self.blocklist(), [])

    def test_an_address_expires_but_a_hash_lasts_longer(self) -> None:
        store_run(self.root, "20260601", [article("https://a.example/1", ioc("ip", "45.9.148.1"), ioc("hash", SHA256))])
        self.assertEqual(self.blocklist(date(2026, 8, 30)), ["158215c7371e868f3d0c7fd2e92f05026a8678a3635629d89bd6042ee543278a", "45.9.148.1"])
        self.assertEqual(self.blocklist(date(2026, 8, 31)), [SHA256])

    def test_being_named_again_extends_the_expiry(self) -> None:
        store_run(self.root, "20260601", [article("https://a.example/1", ioc("ip", "45.9.148.1"))])
        store_run(self.root, "20260801", [article("https://b.example/2", ioc("ip", "45.9.148.1"))])
        self.assertEqual(self.blocklist(date(2026, 10, 1)), ["45.9.148.1"])

    def test_a_stored_value_that_is_now_excluded_drops_off(self) -> None:
        store_run(self.root, "20261030", [article("https://a.example/1", ioc("domain", "github.com"), ioc("ip", "10.0.0.5"), ioc("ip", "1.1.1.1"))])
        self.assertEqual(self.blocklist(), [])

    def test_the_never_block_list_applies_to_stored_runs(self) -> None:
        store_run(self.root, "20261030", [article("https://a.example/1", ioc("domain", "mail.partner-bank.aw"), ioc("ip", "190.112.5.9"), ioc("ip", "45.9.148.1"))])
        self.assertEqual(self.blocklist(never_block=NeverBlock(["partner-bank.aw", "190.112.0.0/16"])), ["45.9.148.1"])


class NeverBlockTest(unittest.TestCase):
    def test_what_a_listed_domain_covers(self) -> None:
        listed = NeverBlock(["# our own", "cbaruba.example  # main site", ""])
        self.assertEqual(len(listed), 1)
        self.assertTrue(listed.matches("domain", "cbaruba.example"))
        self.assertTrue(listed.matches("domain", "MAIL.cbaruba.example"))
        self.assertTrue(listed.matches("url", "https://portal.cbaruba.example/login"))
        self.assertTrue(listed.matches("email", "someone@cbaruba.example"))
        self.assertFalse(listed.matches("domain", "notcbaruba.example"))
        self.assertFalse(listed.matches("domain", "cbaruba.example.evil.top"))

    def test_addresses_and_ranges(self) -> None:
        listed = NeverBlock(["190.112.0.0/16", "45.9.148.7"])
        self.assertTrue(listed.matches("ip", "190.112.5.9"))
        self.assertTrue(listed.matches("cidr", "190.112.5.0/24"))
        self.assertTrue(listed.matches("ip", "45.9.148.7"))
        self.assertFalse(listed.matches("ip", "45.9.148.8"))

    def test_a_confirmed_false_positive_of_any_type(self) -> None:
        listed = NeverBlock([MD5.upper(), "harmless-tool.exe"])
        self.assertTrue(listed.matches("hash", MD5))
        self.assertTrue(listed.matches("filetype", "Harmless-Tool.exe"))

    def test_a_missing_file_means_an_empty_list(self) -> None:
        self.assertEqual(len(NeverBlock.load(Path("does/not/exist.txt"))), 0)


class DefangTest(unittest.TestCase):
    def test_every_clickable_type(self) -> None:
        self.assertEqual(defang("domain", "evil.example.top"), "evil[.]example[.]top")
        self.assertEqual(defang("ip", "45.9.148.1"), "45[.]9[.]148[.]1")
        self.assertEqual(defang("ip", "2001:db8::1"), "2001[:]db8[:][:]1")
        self.assertEqual(defang("cidr", "45.9.148.0/24"), "45[.]9[.]148[.]0/24")
        self.assertEqual(defang("url", "https://evil.top/a.php?u=http://b.top"), "hxxps://evil[.]top/a[.]php?u=http[://]b[.]top")
        self.assertEqual(defang("email", "a.b@evil.top"), "a.b[@]evil[.]top")

    def test_types_that_cannot_be_clicked_stay_readable(self) -> None:
        self.assertEqual(defang("hash", MD5), MD5)
        self.assertEqual(defang("filetype", "loader.exe"), "loader.exe")


class PackageTest(TempResults):
    def build(self, items: list[dict], *, marking: str = "GREEN", never_block: NeverBlock | None = None) -> Path:
        never_block = never_block or NeverBlock()
        repository = Repository(results_root=self.root)
        run_dir = self.root / "articles" / "20261102" / "180000"
        payload = {"items": items, "ioc_memory": remember_iocs(items, self.root, today=TODAY, exclude_dir=run_dir, never_block=never_block)}
        repository.write_json(run_dir / "articles.json", payload)
        return write_ioc_package(payload, run_dir, self.root, organization="Centrale Bank van Aruba", marking=marking, never_block=never_block, now=NOW)

    def sample(self) -> list[dict]:
        return [
            article(
                "https://news.example/1",
                ioc("ip", "45.9.148.1", role="C2"),
                ioc("domain", "c2-panel.top", "medium"),
                ioc("url", "https://evil.top/a.php"),
                ioc("hash", SHA256, algorithm="sha256"),
                ioc("hash", MD5, algorithm="md5"),
                ioc("email", "phish@evil.top"),
                ioc("cidr", "45.9.148.0/24"),
                ioc("filetype", "loader.exe"),
                title="Campaign targets banks",
            )
        ]

    def test_sentinel_gets_a_plain_array_of_indicators(self) -> None:
        indicators = json.loads((self.build(self.sample()) / "for_soc" / "sentinel_import.json").read_text(encoding="utf-8"))
        self.assertIsInstance(indicators, list)
        self.assertEqual({row["type"] for row in indicators}, {"indicator"})
        patterns = {row["pattern"] for row in indicators}
        self.assertEqual(
            patterns,
            {
                "[ipv4-addr:value = '45.9.148.1']",
                "[ipv4-addr:value = '45.9.148.0/24']",
                "[domain-name:value = 'c2-panel.top']",
                "[url:value = 'https://evil.top/a.php']",
                f"[file:hashes.'SHA-256' = '{SHA256}']",
                f"[file:hashes.'MD5' = '{MD5}']",
                "[email-addr:value = 'phish@evil.top']",
            },
        )

    def test_a_sentinel_indicator_has_what_the_import_requires(self) -> None:
        indicators = json.loads((self.build(self.sample()) / "for_soc" / "sentinel_import.json").read_text(encoding="utf-8"))
        row = next(item for item in indicators if "45.9.148.1'" in item["pattern"])
        self.assertTrue(row["id"].startswith("indicator--"))
        self.assertEqual((row["spec_version"], row["pattern_type"], row["confidence"]), ("2.1", "stix", 85))
        self.assertEqual((row["valid_from"], row["valid_until"]), ("2026-11-02T00:00:00.000Z", "2027-01-31T00:00:00.000Z"))
        self.assertEqual(row["object_marking_refs"], ["marking-definition--34098fce-860f-48ae-8e50-ebd3cc5e41da"])
        self.assertNotIn("45.9.148.1", row["name"])
        self.assertIn("C2", row["description"])

    def test_the_same_indicator_keeps_its_id_so_a_second_import_updates_it(self) -> None:
        first = json.loads((self.build(self.sample()) / "for_soc" / "sentinel_import.json").read_text(encoding="utf-8"))
        ids = {row["pattern"]: row["id"] for row in first}
        other = self.root / "second"
        other.mkdir()
        self.root = other
        second = json.loads((self.build(self.sample()) / "for_soc" / "sentinel_import.json").read_text(encoding="utf-8"))
        self.assertEqual({row["pattern"]: row["id"] for row in second}, ids)

    def test_quotes_and_backslashes_cannot_break_a_stix_pattern(self) -> None:
        items = [article("https://news.example/1", ioc("url", "https://evil.top/a'b\\c"))]
        indicators = json.loads((self.build(items) / "for_soc" / "sentinel_import.json").read_text(encoding="utf-8"))
        self.assertEqual(indicators[0]["pattern"], "[url:value = 'https://evil.top/a\\'b\\\\c']")

    def test_a_hash_stix_has_no_name_for_is_left_out_of_stix(self) -> None:
        items = [article("https://news.example/1", ioc("hash", "a1b2c3d4e5f6" * 4 + "abcdefab"))]
        indicators = json.loads((self.build(items) / "for_soc" / "sentinel_import.json").read_text(encoding="utf-8"))
        self.assertEqual(indicators, [])

    def test_elastic_gets_one_flat_ecs_record_per_line(self) -> None:
        text = (self.build(self.sample()) / "for_soc" / "elastic_import.ndjson").read_text(encoding="utf-8")
        records = [json.loads(line) for line in text.splitlines()]
        by_type = {record.get("threat.indicator.ip") or record.get("threat.indicator.url.domain"): record for record in records}
        self.assertEqual(len(records), 6)  # the IP range has no ECS single-value field
        self.assertEqual(by_type["45.9.148.1"]["threat.indicator.type"], "ipv4-addr")
        self.assertEqual(by_type["45.9.148.1"]["threat.indicator.confidence"], "High")
        self.assertEqual(by_type["45.9.148.1"]["threat.indicator.marking.tlp"], "GREEN")
        self.assertEqual(by_type["45.9.148.1"]["tic.use"], "block")
        self.assertEqual(by_type["c2-panel.top"]["threat.indicator.type"], "domain-name")
        self.assertTrue(any(record.get("threat.indicator.file.hash.sha256") == SHA256 for record in records))
        self.assertTrue(all(not isinstance(value, dict) for record in records for value in record.values()))

    def test_only_what_is_still_to_load_goes_in_the_load_files(self) -> None:
        store_run(self.root, "20261030", [article("https://a.example/1", ioc("ip", "45.9.148.1", load=True))])
        folder = self.build([article("https://b.example/2", ioc("ip", "45.9.148.1"), ioc("ip", "45.9.148.2"))])
        indicators = json.loads((folder / "for_soc" / "sentinel_import.json").read_text(encoding="utf-8"))
        self.assertEqual([row["pattern"] for row in indicators], ["[ipv4-addr:value = '45.9.148.2']"])
        rows = {row["value"]: row for row in read_csv(folder / "for_soc" / "iocs.csv")}
        self.assertEqual((rows["45.9.148.1"]["status"], rows["45.9.148.1"]["in_load_files"]), ("seen_before", "no"))
        self.assertEqual((rows["45.9.148.2"]["status"], rows["45.9.148.2"]["in_load_files"]), ("new", "yes"))

    def test_the_blocklist_spans_all_runs_while_the_load_files_do_not(self) -> None:
        store_run(self.root, "20261030", [article("https://a.example/1", ioc("ip", "45.9.148.1", load=True))])
        folder = self.build([article("https://b.example/2", ioc("ip", "45.9.148.2"), ioc("domain", "weak.top", "medium"))])
        self.assertEqual({row["value"] for row in read_csv(folder / "for_soc" / "blocklist.csv")}, {"45.9.148.1", "45.9.148.2"})

    def test_the_peer_files_carry_no_live_values(self) -> None:
        folder = self.build(self.sample())
        text = (folder / "for_peers" / "iocs_defanged.csv").read_text(encoding="utf-8-sig")
        for live in ("45.9.148.1", "c2-panel.top", "evil.top", "https://evil"):
            self.assertNotIn(live, text)
        self.assertIn("45[.]9[.]148[.]1", text)
        self.assertIn("hxxps://evil[.]top/a[.]php", text)
        self.assertTrue(all(row["tlp"] == "TLP:GREEN" for row in read_csv(folder / "for_peers" / "iocs_defanged.csv")))

    def test_peers_get_a_standard_bundle_with_its_marking_and_producer(self) -> None:
        bundle = json.loads((self.build(self.sample()) / "for_peers" / "iocs.stix.json").read_text(encoding="utf-8"))
        self.assertEqual(bundle["type"], "bundle")
        objects = {item["type"]: item for item in bundle["objects"]}
        self.assertEqual(objects["identity"]["name"], "Centrale Bank van Aruba")
        self.assertEqual(objects["marking-definition"]["definition"], {"tlp": "green"})
        indicators = [item for item in bundle["objects"] if item["type"] == "indicator"]
        self.assertEqual(len(indicators), 7)
        self.assertTrue(all(item["created_by_ref"] == objects["identity"]["id"] for item in indicators))
        self.assertTrue(all(item["object_marking_refs"] == [objects["marking-definition"]["id"]] for item in indicators))

    def test_peers_receive_every_named_indicator_even_when_the_soc_already_loaded_it(self) -> None:
        store_run(self.root, "20261030", [article("https://a.example/1", ioc("ip", "45.9.148.1", load=True))])
        bundle = json.loads((self.build([article("https://b.example/2", ioc("ip", "45.9.148.1"))]) / "for_peers" / "iocs.stix.json").read_text(encoding="utf-8"))
        self.assertEqual([item["pattern"] for item in bundle["objects"] if item["type"] == "indicator"], ["[ipv4-addr:value = '45.9.148.1']"])

    def test_nothing_is_prepared_for_peers_at_an_internal_marking(self) -> None:
        for marking in ("AMBER+STRICT", "RED", ""):
            with self.subTest(marking=marking):
                folder = self.build(self.sample(), marking=marking)
                self.assertFalse((folder / "for_peers").exists())
                self.assertTrue((folder / "for_soc" / "sentinel_import.json").exists())
                self.assertIn("Nothing is prepared for peer banks", (folder / "README.txt").read_text(encoding="utf-8"))
                for path in (self.root / "articles").rglob("*"):
                    path.unlink() if path.is_file() else None
                for path in sorted((self.root / "articles").rglob("*"), reverse=True):
                    path.rmdir()

    def test_a_never_block_match_stays_visible_to_the_soc_and_goes_nowhere_else(self) -> None:
        items = [article("https://news.example/1", ioc("domain", "portal.ownbank.example"), ioc("ip", "45.9.148.1"))]
        folder = self.build(items, never_block=NeverBlock(["ownbank.example"]))
        rows = {row["value"]: row for row in read_csv(folder / "for_soc" / "iocs.csv")}
        self.assertEqual(rows["portal.ownbank.example"]["use"], "review")
        for name in ("for_soc/sentinel_import.json", "for_soc/elastic_import.ndjson", "for_soc/blocklist.csv", "for_soc/hunt_queries.txt", "for_peers/iocs_defanged.csv", "for_peers/iocs.stix.json"):
            text = (folder / name).read_text(encoding="utf-8-sig")
            self.assertNotIn("ownbank", text, name)
            self.assertNotIn("ownbank[.]example", text, name)

    def test_the_readme_warns_until_the_never_block_list_is_filled_in(self) -> None:
        folder = self.build(self.sample())
        self.assertIn("WARNING: the never-block list", (folder / "README.txt").read_text(encoding="utf-8"))
        other = self.root / "filled"
        other.mkdir()
        self.root = other
        folder = self.build(self.sample(), never_block=NeverBlock(["ownbank.example"]))
        self.assertNotIn("WARNING", (folder / "README.txt").read_text(encoding="utf-8"))

    def test_a_cell_cannot_run_as_a_spreadsheet_formula(self) -> None:
        items = [article("https://news.example/1", ioc("filetype", "=cmd|calc.exe"), title="@SUM(1+1) in a headline")]
        folder = self.build(items)
        row = read_csv(folder / "for_soc" / "iocs.csv")[0]
        self.assertEqual((row["value"], row["source_report"]), ("'=cmd|calc.exe", "'@SUM(1+1) in a headline"))
        self.assertEqual(read_csv(folder / "for_peers" / "iocs_defanged.csv")[0]["value_defanged"], "'=cmd|calc.exe")

    def test_a_run_without_indicators_still_finishes_its_package(self) -> None:
        folder = self.build([article("https://news.example/1")])
        self.assertEqual(json.loads((folder / "for_soc" / "sentinel_import.json").read_text(encoding="utf-8")), [])
        self.assertIn("adds no indicators", (folder / "for_soc" / "hunt_queries.txt").read_text(encoding="utf-8"))
        self.assertEqual(read_csv(folder / "for_soc" / "blocklist.csv"), [])


class HuntQueriesTest(TempResults):
    def test_sentinel_and_kibana_queries_cover_each_type(self) -> None:
        items = [article("https://a.example/1", ioc("ip", "45.9.148.1"), ioc("domain", "c2-panel.top"), ioc("hash", MD5), ioc("filetype", "loader.exe"), ioc("registry_key", "HKCU\\Software\\Evil"))]
        self.remember(items)
        text = hunt_queries(run_rows(items))
        self.assertIn('let values = dynamic(["45.9.148.1"]);', text)
        self.assertIn("union isfuzzy=true", text)
        self.assertIn("(DeviceNetworkEvents | where RemoteIP in (values))", text)
        self.assertIn('source.ip : ("45.9.148.1") or destination.ip : ("45.9.148.1")', text)
        self.assertIn('dns.question.name : ("c2-panel.top")', text)
        self.assertIn('"HKCU\\\\Software\\\\Evil"', text)
        self.assertIn('file.name : ("loader.exe")', text)

    def test_already_loaded_values_are_not_hunted_again(self) -> None:
        store_run(self.root, "20261030", [article("https://a.example/1", ioc("ip", "45.9.148.1", load=True), ioc("filetype", "old-loader.exe"))])
        items = [article("https://b.example/2", ioc("ip", "45.9.148.1"), ioc("filetype", "old-loader.exe"), ioc("ip", "45.9.148.2"))]
        self.remember(items)
        text = hunt_queries(run_rows(items))
        self.assertIn("45.9.148.2", text)
        self.assertNotIn("45.9.148.1", text)
        self.assertNotIn("old-loader.exe", text)


class ReportMarkingTest(unittest.TestCase):
    def pdf_text(self, pdf: bytes) -> str:
        return b"".join(zlib.decompress(stream) for stream in re.findall(rb"stream\n(.*?)\nendstream", pdf, re.S)).decode("latin-1")

    def payload(self) -> dict:
        items = [
            {
                "title": "Campaign targets banks",
                "url": "https://news.example/1",
                "priority": "high",
                "classification": "malware_campaign",
                "published": "2026-11-02T10:00:00+00:00",
                "iocs": [
                    ioc("domain", "c2-panel.top", status="new", first_seen="2026-11-02", report_count=1, use="block"),
                    ioc("ip", "45.9.148.1", status="seen_before", first_seen="2026-10-27", report_count=3, use="block"),
                    ioc("domain", "portal.ownbank.example", status="new", first_seen="2026-11-02", report_count=1, use="review"),
                ],
            }
        ]
        return {"items": items, "window": {"start": "2026-11-02T00:00:00+00:00", "end": "2026-11-02T18:00:00+00:00", "hours": 24}, "summary": {}, "ioc_memory": {"new": 2, "seen_before": 1, "expired_since_last_run": 4, "expiry_days": 90, "hash_expiry_days": 365}}

    def test_the_marking_comes_from_the_settings_and_a_mistake_fails_closed(self) -> None:
        config = {"reports": {"tlp_articles": "green", "tlp_geofeed": "TLP:AMBER+STRICT", "tlp_executive": "GREENISH"}}
        self.assertEqual(report_marking(config, "articles"), "GREEN")
        self.assertEqual(report_marking(config, "geofeed"), "AMBER+STRICT")
        self.assertEqual(report_marking(config, "executive"), "AMBER+STRICT")
        self.assertEqual(report_marking(config, "other"), "")
        self.assertEqual(report_marking(None, "articles"), "")

    def test_the_marking_is_on_every_page(self) -> None:
        payload = self.payload()
        payload["items"] = payload["items"] * 12
        pdf = articles_pdf.build_pdf(payload, organization="Centrale Bank van Aruba", generated=datetime(2026, 11, 2, 18, 0), marking="GREEN")
        pages = len(re.findall(rb"/Type\s*/Page\b", pdf))
        self.assertGreater(pages, 1)
        self.assertEqual(self.pdf_text(pdf).count("TLP:GREEN"), pages)

    def test_no_marking_is_drawn_unless_one_is_set(self) -> None:
        self.assertNotIn("TLP:", self.pdf_text(articles_pdf.build_pdf(self.payload(), organization="CBA", generated=datetime(2026, 11, 2, 18, 0))))

    def test_the_report_shows_indicators_defanged_with_their_history(self) -> None:
        text = self.pdf_text(articles_pdf.build_pdf(self.payload(), organization="CBA", generated=datetime(2026, 11, 2, 18, 0), marking="GREEN"))
        self.assertIn("c2-panel[.]top", text)
        self.assertNotIn("c2-panel.top", text)
        self.assertIn("45[.]9[.]148[.]1", text)
        self.assertIn("Seen since 27 Oct, 3 reports", text)
        self.assertIn("New", text)
        self.assertIn("2 new, from 1 reports", text)
        self.assertIn("4 went stale since the last run", text)

    def test_a_never_block_match_is_left_out_of_the_report(self) -> None:
        text = self.pdf_text(articles_pdf.build_pdf(self.payload(), organization="CBA", generated=datetime(2026, 11, 2, 18, 0)))
        self.assertNotIn("ownbank", text)


class PipelineTest(TempResults):
    def payload(self, _config: dict) -> dict:
        items = [article("https://news.example/1", ioc("ip", "45.9.148.1"))]
        return {
            "items": items,
            "generated_at": NOW.isoformat(),
            "window": {"start": NOW.isoformat(), "end": NOW.isoformat(), "hours": 24},
            "summary": {},
            "ioc_memory": remember_iocs(items, self.root, today=TODAY, never_block=NeverBlock()),
        }

    def config(self) -> dict:
        return {"reports": {"tlp_articles": "GREEN"}}

    def test_a_run_writes_its_package_and_the_next_one_knows_it_was_loaded(self) -> None:
        repository = Repository(results_root=self.root)
        with patch.object(articles_pipeline, "collect", self.payload):
            result = articles_pipeline.run(repository, logging.getLogger("test"), self.config())
        folder = Path(result["artifacts"]["iocs"])
        self.assertTrue((folder / "for_peers" / "iocs.stix.json").exists())
        self.assertIn("TLP:GREEN", b"".join(zlib.decompress(stream) for stream in re.findall(rb"stream\n(.*?)\nendstream", Path(result["artifacts"]["pdf"]).read_bytes(), re.S)).decode("latin-1"))
        again = [article("https://other.example/2", ioc("ip", "45.9.148.1"))]
        remember_iocs(again, self.root, today=TODAY, never_block=NeverBlock())
        self.assertEqual((again[0]["iocs"][0]["status"], again[0]["iocs"][0]["load"]), ("seen_before", False))

    def test_a_failed_package_keeps_the_run_and_its_indicators_stay_to_load(self) -> None:
        repository = Repository(results_root=self.root)
        with patch.object(articles_pipeline, "collect", self.payload), patch.object(articles_pipeline, "write_ioc_package", side_effect=OSError("disk full")):
            with self.assertLogs("test", level="ERROR"):
                result = articles_pipeline.run(repository, logging.getLogger("test"), self.config())
        self.assertNotIn("iocs", result["artifacts"])
        self.assertTrue(Path(result["artifacts"]["pdf"]).exists())
        again = [article("https://other.example/2", ioc("ip", "45.9.148.1"))]
        remember_iocs(again, self.root, today=TODAY, never_block=NeverBlock())
        self.assertTrue(again[0]["iocs"][0]["load"])

    def test_the_web_ui_lists_the_package_files(self) -> None:
        repository = Repository(results_root=self.root)
        with patch.object(articles_pipeline, "collect", self.payload):
            articles_pipeline.run(repository, logging.getLogger("test"), self.config())
        names = {file["name"] for run in _result_runs(self.root) for file in run["files"]}
        self.assertTrue({"articles.pdf", "iocs/README.txt", "iocs/for_soc/blocklist.csv", "iocs/for_peers/iocs.stix.json"} <= names)


if __name__ == "__main__":
    unittest.main()
