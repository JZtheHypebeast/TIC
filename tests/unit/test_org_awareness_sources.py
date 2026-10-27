"""Organizational awareness source clients: NVD paging, CVE.org conversion, KEV details, EPSS, CPE parsing."""

from __future__ import annotations

import json
import logging
import re
import sys
import threading
import time
import unittest
from datetime import datetime, timedelta, timezone
from unittest.mock import patch

from app.core import http
from app.services.llm.prompts.organizational_awareness import build_cve_refine_prompt, summarize_cpes
from app.services.organizational_awareness import epss_client, nvd_client, orchestrator, vendor_matcher
from app.services.organizational_awareness.cve_org_client import to_nvd_shape
from app.services.organizational_awareness.normalizer import extract_cvss, normalize_cve
from app.services.organizational_awareness.vendor_matcher import (
    build_vendor_patterns,
    collect_cpe_products,
    extract_vendor_from_cpes,
    iter_cpe_uris,
    scan_text_fields_for_vendor,
)

LOG = logging.getLogger("test-org-sources")

NVD2_CVE = {
    "id": "CVE-2026-0001",
    "descriptions": [{"lang": "en", "value": "Flaw in an app."}],
    "references": [{"url": "https://security.paloaltonetworks.com/CVE-2026-0001"}],
    "configurations": [
        {
            "nodes": [
                {"cpeMatch": [{"vulnerable": True, "criteria": "cpe:2.3:a:paloaltonetworks:pan-os:10.2:*:*:*:*:*:*:*"}]},
                {"cpeMatch": [{"vulnerable": False, "criteria": "cpe:2.3:o:microsoft:windows:-:*:*:*:*:*:*:*"}]},
            ]
        }
    ],
    "metrics": {"cvssMetricV40": [{"cvssData": {"baseScore": 9.3, "baseSeverity": "CRITICAL"}}]},
}


class VendorMatcherTest(unittest.TestCase):
    def test_nvd2_configuration_list_yields_only_vulnerable_cpes(self) -> None:
        self.assertEqual(iter_cpe_uris(NVD2_CVE), ["cpe:2.3:a:paloaltonetworks:pan-os:10.2:*:*:*:*:*:*:*"])
        self.assertEqual(collect_cpe_products(NVD2_CVE), ["pan-os"])

    def test_platform_cpe_does_not_attribute_the_platform_vendor(self) -> None:
        self.assertIsNone(extract_vendor_from_cpes(NVD2_CVE, build_vendor_patterns(["Microsoft"])))
        self.assertEqual(extract_vendor_from_cpes(NVD2_CVE, build_vendor_patterns(["Microsoft", "Palo Alto Networks"])), "Palo Alto Networks")
        self.assertEqual(extract_vendor_from_cpes(NVD2_CVE, build_vendor_patterns(["paloaltonetworks"])), "paloaltonetworks")

    def test_reference_list_is_scanned(self) -> None:
        self.assertEqual(scan_text_fields_for_vendor(NVD2_CVE, build_vendor_patterns(["paloaltonetworks"])), "paloaltonetworks")


class NormalizerTest(unittest.TestCase):
    def test_cvss_v4_only_records_are_scored(self) -> None:
        self.assertEqual(extract_cvss(NVD2_CVE), (9.3, "CRITICAL"))

    def test_kev_details_are_carried(self) -> None:
        kev = {"CVE-2026-0001": {"date_added": "2026-10-25", "ransomware_use": "Known", "due_date": "2026-11-15", "vendor": "X"}}
        entry = normalize_cve(NVD2_CVE, "Palo Alto Networks", kev, source_url=None, source_type="nvd_published", modified_only=False)
        self.assertTrue(entry["vulnerability"]["known_exploited"])
        self.assertEqual(entry["vulnerability"]["kev"], {"date_added": "2026-10-25", "due_date": "2026-11-15", "ransomware_use": "Known"})

    def test_plain_kev_id_set_still_supported(self) -> None:
        entry = normalize_cve(NVD2_CVE, "V", {"CVE-2026-0001"}, source_url=None, source_type="nvd_published", modified_only=False)
        self.assertTrue(entry["vulnerability"]["known_exploited"])
        self.assertNotIn("kev", entry["vulnerability"])


class CVEOrgShapeTest(unittest.TestCase):
    def test_cna_and_adp_containers_become_an_nvd_record(self) -> None:
        record = {
            "cveMetadata": {"cveId": "CVE-2026-0002", "state": "PUBLISHED", "datePublished": "2026-10-26T08:00:00Z", "dateUpdated": "2026-10-26T09:00:00Z", "assignerShortName": "acme"},
            "containers": {
                "cna": {
                    "providerMetadata": {"shortName": "acme"},
                    "descriptions": [{"lang": "en-US", "value": "Acme Gateway allows RCE."}],
                    "affected": [{"vendor": "Acme", "product": "Gateway"}],
                    "metrics": [{"cvssV4_0": {"version": "4.0", "baseScore": 8.7, "baseSeverity": "HIGH"}}],
                    "references": [{"url": "https://acme.example/advisory"}],
                },
                "adp": [{"providerMetadata": {"shortName": "CISA-ADP"}, "affected": [{"vendor": "acme", "product": "gateway", "cpes": ["cpe:2.3:a:acme:gateway:*:*:*:*:*:*:*:*"]}]}],
            },
        }
        cve = to_nvd_shape(record)
        self.assertEqual(cve["vendorProject"], "Acme")
        self.assertEqual(cve["affectedProducts"], ["Acme Gateway", "acme gateway"])
        self.assertEqual(extract_cvss(cve), (8.7, "HIGH"))
        self.assertEqual(iter_cpe_uris(cve), ["cpe:2.3:a:acme:gateway:*:*:*:*:*:*:*:*"])
        self.assertEqual(cve["descriptions"], [{"lang": "en", "value": "Acme Gateway allows RCE."}])

    def test_rejected_records_are_dropped(self) -> None:
        self.assertIsNone(to_nvd_shape({"cveMetadata": {"cveId": "CVE-2026-0003", "state": "REJECTED"}}))


class NVDClientTest(unittest.TestCase):
    def test_window_follows_pagination_until_total_results(self) -> None:
        pages = [
            {"totalResults": 3, "vulnerabilities": [{"cve": {"id": "A"}}, {"cve": {"id": "B"}}]},
            {"totalResults": 3, "vulnerabilities": [{"cve": {"id": "C"}}]},
        ]
        urls = []

        def fake_fetch(url, **_kwargs):
            urls.append(url)
            return json.dumps(pages[len(urls) - 1]), None

        now = datetime.now(timezone.utc)
        with patch.object(nvd_client, "fetch_text", side_effect=fake_fetch), patch.object(nvd_client._NVD_LIMITER, "wait"):
            result = nvd_client.NVDClient("https://nvd.example/api", LOG, True).fetch_window(now - timedelta(hours=24), now, "modified")
        self.assertEqual([item["cve"]["id"] for item in result], ["A", "B", "C"])
        self.assertIn("startIndex=0", urls[0])
        self.assertIn("startIndex=2", urls[1])

    def test_rate_limit_responses_are_retried(self) -> None:
        responses = [("", "HTTP 403"), (json.dumps({"totalResults": 1, "vulnerabilities": [{"cve": {"id": "A"}}]}), None)]
        with patch.object(nvd_client, "fetch_text", side_effect=responses), patch.object(nvd_client._NVD_LIMITER, "wait"), patch.object(nvd_client.time, "sleep") as slept:
            cve = nvd_client.NVDClient("https://nvd.example/api", LOG, True).fetch_single("A")
        self.assertEqual(cve, {"id": "A"})
        slept.assert_called_once()

    def test_errors_are_recorded(self) -> None:
        with patch.object(nvd_client, "fetch_text", return_value=("", "DNS lookup failed")), patch.object(nvd_client._NVD_LIMITER, "wait"):
            client = nvd_client.NVDClient("https://nvd.example/api", LOG, True)
            self.assertIsNone(client.fetch_single("A"))
        self.assertEqual(client.errors, ["DNS lookup failed"])


class EPSSTest(unittest.TestCase):
    def test_scores_are_parsed(self) -> None:
        body = json.dumps({"data": [{"cve": "CVE-2024-3400", "epss": "0.94", "percentile": "0.999", "date": "2026-10-26"}]})
        with patch.object(epss_client, "fetch_text", return_value=(body, None)):
            scores = epss_client.fetch_epss(["cve-2024-3400"], LOG, True)
        self.assertEqual(scores, {"CVE-2024-3400": {"score": 0.94, "percentile": 0.999, "date": "2026-10-26"}})


class CPEPromptSummaryTest(unittest.TestCase):
    def test_many_versions_collapse_to_a_range_per_product(self) -> None:
        cpes = [f"cpe:2.3:a:cisco:ucs:4.1\\({build}\\):*:*:*:*:*:*:*" for build in ("3a", "1b", "2c", "4d", "5e", "6f")]
        cpes += ["cpe:2.3:a:cisco:nfvis:3.3.1:*:*:*:*:*:*:*", "cpe:2.3:a:cisco:nfvis:4.18.2a:*:*:*:*:*:*:*"]
        cpes.append("cpe:2.3:a:cisco:ise:*:*:*:*:*:*:*:*")
        self.assertEqual(
            summarize_cpes(cpes),
            ["cisco:ucs - 6 versions from 4.1(1b) through 4.1(6f)", "cisco:nfvis - 3.3.1, 4.18.2a", "cisco:ise"],
        )

    def test_prompt_lists_products_not_raw_cpes(self) -> None:
        cpes = [f"cpe:2.3:a:cisco:ucs:{minor}.0:*:*:*:*:*:*:*" for minor in range(300)]
        prompt = build_cve_refine_prompt({"vulnerability": {"id": "CVE-2026-0001"}}, {}, cpes, "Cisco")
        self.assertIn("cisco:ucs - 300 versions from 0.0 through 299.0", prompt)
        self.assertNotIn("cpe:2.3", prompt)


class _ScriptedLLM:
    """Returns (or raises) one scripted response per generate_json call."""

    def __init__(self, *responses) -> None:
        self.responses = list(responses)
        self.calls = 0

    def generate_json(self, **_kwargs):
        self.calls += 1
        response = self.responses.pop(0)
        if isinstance(response, Exception):
            raise response
        return response


def _refine_records(count: int) -> dict:
    return {
        f"CVE-2026-{index:04d}": {"vendor": {"name": "Cisco"}, "vulnerability": {"id": f"CVE-2026-{index:04d}", "description": "Original text."}}
        for index in range(count)
    }


class LLMRefinementTest(unittest.TestCase):
    def test_failed_cve_keeps_its_text_and_the_rest_are_refined(self) -> None:
        results = _refine_records(3)
        client = _ScriptedLLM(
            RuntimeError("Ollama response did not contain valid JSON."),
            {"description": "Refined one."},
            {"description": "Refined two."},
        )
        failed = orchestrator._refine_with_llm(results, build_vendor_patterns(["Cisco"]), client=client, logger=LOG, max_items=0)
        descriptions = [item["vulnerability"].get("description_llm") for item in results.values()]
        self.assertEqual(failed, 1)
        self.assertEqual(descriptions, [None, "Refined one.", "Refined two."])

    def test_per_version_answers_fold_into_one_line_per_product(self) -> None:
        results = _refine_records(1)
        affected = [{"product": "ucs", "version": f"4.{minor}"} for minor in (10, 2, 9, 1, 3, 4)]
        affected += [{"product": "UCS", "version": "4.2"}, {"product": "imc", "version": "affected"}]
        client = _ScriptedLLM({"affected": affected})
        orchestrator._refine_with_llm(results, build_vendor_patterns(["Cisco"]), client=client, logger=LOG, max_items=0)
        self.assertEqual(
            results["CVE-2026-0000"]["vulnerability"]["affected_software"],
            [{"product": "ucs", "version": "6 versions from 4.1 through 4.10"}, {"product": "imc"}],
        )

    def test_repeated_failures_stop_refinement_without_raising(self) -> None:
        results = _refine_records(6)
        client = _ScriptedLLM(*[RuntimeError("timed out")] * 6)
        failed = orchestrator._refine_with_llm(results, build_vendor_patterns(["Cisco"]), client=client, logger=LOG, max_items=0)
        self.assertEqual(client.calls, 3)
        self.assertEqual(failed, 6)


class VendorHintTest(unittest.TestCase):
    """The substring pre-check must never hide a vendor its regex would match."""

    def test_case_fold_covers_every_character_regex_matches_to_an_ascii_letter(self) -> None:
        letter = re.compile("[a-z]", re.IGNORECASE)
        folded = {chr(cp) for cp in range(128, sys.maxunicode + 1) if letter.fullmatch(chr(cp))}
        self.assertEqual({chr(cp) for cp in vendor_matcher._REGEX_CASE_FOLD}, folded)

    def test_hints_keep_unicode_case_matches(self) -> None:
        patterns = build_vendor_patterns(["Cisco", "Swift", "Palo Alto Networks", "Fox-IT", "Société Générale"])
        for text, vendor in (("CİSCO IOS", "Cisco"), ("ſwift gpi", "Swift"), ("PAN-OS 11", "Palo Alto Networks"),
                             ("PaloAlto firewall", "Palo Alto Networks"), ("fox-it advisory", "Fox-IT"), ("SOCIÉTÉ  GÉNÉRALE", "Société Générale")):
            self.assertEqual(vendor_matcher.match_vendor(text, patterns), vendor, text)
        self.assertIsNone(vendor_matcher.match_vendor("Ciscoe and Swiftly", patterns))


class RSSLookupTest(unittest.TestCase):
    """CVE.org lookups for RSS hints run concurrently but resolve exactly as the sequential loop did."""

    def collect(self, hits: list[str], records: dict[str, dict], **settings) -> tuple[dict, list[str]]:
        fetched: list[str] = []
        lock = threading.Lock()

        def fetch(_client, cve_id):
            with lock:
                fetched.append(cve_id)
            time.sleep(0.01)
            return records.get(cve_id)

        config = {"organizational_awareness": {"epss_enabled": False, "vendors_csv": "Cisco", **settings}}
        llm = _ScriptedLLM(*[{}] * len(hits))
        llm.provider, llm.model, llm.ensure_ready = "ollama", "test", lambda: None
        with patch.object(orchestrator.KEVClient, "fetch_catalog", return_value={}), \
                patch.object(orchestrator.NVDClient, "fetch_window", return_value=[]), \
                patch.object(orchestrator.NVDClient, "fetch_single", return_value=None), \
                patch.object(orchestrator, "discover_cves_from_feeds", return_value=[{"cve": cve_id, "link": f"https://news.example/{cve_id}"} for cve_id in hits]), \
                patch.object(orchestrator.CVEOrgClient, "fetch", fetch), \
                patch.object(orchestrator, "_llm_client_from_config", return_value=llm):
            return orchestrator.collect(config, LOG), fetched

    def test_matches_keep_feed_order(self) -> None:
        hits = [f"CVE-2026-{index:04d}" for index in range(12)]
        records = {cve_id: {"id": cve_id, "vendorProject": "Cisco", "descriptions": [{"lang": "en", "value": "Cisco flaw."}]} for cve_id in hits[::2]}
        payload, _fetched = self.collect(hits, records)
        self.assertEqual([item["vulnerability"]["id"] for item in payload["items"]], hits[::2])
        self.assertEqual(payload["summary"]["cve_org_lookups"], 12)

    def test_consecutive_failures_still_stop_the_loop(self) -> None:
        hits = [f"CVE-2026-{index:04d}" for index in range(60)]
        payload, fetched = self.collect(hits, {}, rss_nvd_consecutive_fail_break=3)
        # Only the three lookups the loop used count toward the budget; a few more may have been in flight.
        self.assertEqual(payload["summary"]["cve_org_lookups"], 3)
        self.assertLess(len(fetched), 3 + 2 * http.FETCH_WORKERS)


if __name__ == "__main__":
    unittest.main()
