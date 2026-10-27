"""Shared HTTP trust recovery and the report lines for KEV, EPSS, hashes, cited reports and source health."""

from __future__ import annotations

import socket
import ssl
import threading
import time
import unittest
from unittest.mock import patch
from urllib.error import URLError

from app.core import http
from app.reporting.builders.articles_builder import build_report as build_articles_report
from app.reporting.builders.organizational_awareness_builder import build_report as build_org_report

CERT_ERROR = URLError(ssl.SSLCertVerificationError(1, "certificate verify failed: unable to get local issuer certificate"))


class MapConcurrentlyTest(unittest.TestCase):
    def test_results_keep_input_order_while_calls_overlap(self) -> None:
        def slow(value: int) -> int:
            time.sleep(0.3 - value * 0.05)  # earlier items finish last
            return value * 10

        started = time.monotonic()
        self.assertEqual(list(http.map_concurrently(slow, range(4))), [0, 10, 20, 30])
        self.assertLess(time.monotonic() - started, 0.6)

    def test_stopping_early_cancels_calls_not_started(self) -> None:
        calls: list[int] = []
        lock = threading.Lock()

        def record(value: int) -> int:
            with lock:
                calls.append(value)
            time.sleep(0.05)
            return value

        results = http.map_concurrently(record, range(100), workers=2)
        self.assertEqual(next(results), 0)
        results.close()
        self.assertLess(len(calls), 10)


class OpenUrlTest(unittest.TestCase):
    def setUp(self) -> None:
        http._recovered_hosts.clear()

    def test_certificate_failure_is_retried_once_after_windows_recovery(self) -> None:
        with patch.object(http, "urlopen", side_effect=[CERT_ERROR, "response"]) as opened, \
                patch.object(http, "_recover_windows_trust", return_value=True) as recovered:
            self.assertEqual(http.open_url("https://feed.example/rss"), "response")
        self.assertEqual(opened.call_count, 2)
        recovered.assert_called_once()

    def test_no_retry_when_recovery_is_not_possible(self) -> None:
        with patch.object(http, "urlopen", side_effect=CERT_ERROR), patch.object(http, "_recover_windows_trust", return_value=False):
            with self.assertRaises(URLError):
                http.open_url("https://feed.example/rss")

    def test_localhost_urls_use_the_loopback_address_that_listens(self) -> None:
        # localhost resolves to ::1 first; Windows spends ~2 s failing it when only 127.0.0.1 listens.
        with socket.socket() as server:
            server.bind(("127.0.0.1", 0))
            server.listen()
            port = server.getsockname()[1]
            self.assertEqual(http.reachable_loopback_url(f"http://localhost:{port}/api"), f"http://127.0.0.1:{port}/api")
        self.assertEqual(http.reachable_loopback_url("http://ollama.example:11434"), "http://ollama.example:11434")
        # Nothing listening: the URL is kept so the caller reports the configured address.
        self.assertEqual(http.reachable_loopback_url(f"http://localhost:{port}"), f"http://localhost:{port}")

    def test_recovery_is_attempted_once_per_host_and_only_on_windows(self) -> None:
        with patch.object(http.sys, "platform", "linux"):
            self.assertFalse(http._recover_windows_trust("https://feed.example/rss", 5))
        with patch.object(http.sys, "platform", "win32"), patch.object(http, "_server_chain", return_value=[b"der"]), \
                patch.object(http, "_windows_build_chain", return_value=True) as built:
            self.assertTrue(http._recover_windows_trust("https://feed.example/rss", 5))
            self.assertFalse(http._recover_windows_trust("https://feed.example/other", 5))
        built.assert_called_once()

    def test_errors_are_described_for_people(self) -> None:
        self.assertEqual(http.describe_error(CERT_ERROR), "TLS certificate not trusted (certificate verify failed: unable to get local issuer certificate)")
        self.assertEqual(http.describe_error(URLError(TimeoutError())), "timed out")


class ReportLinesTest(unittest.TestCase):
    HEALTH = [
        {"url": "https://ok.example/feed", "ok": True, "error": None, "entries": 3},
        {"url": "https://advisories.ncsc.nl/rss/advisories", "ok": False, "error": "TLS certificate not trusted", "entries": 0},
    ]

    def test_cve_card_shows_kev_details_and_epss(self) -> None:
        data = {
            "generated_at": "2026-10-27T06:00:00+00:00",
            "window": {"hours": 24},
            "summary": {"new": 1, "modified": 0, "kev_hits": 1, "kev_added": 1},
            "sources": {"feed_health": self.HEALTH},
            "items": [{
                "vendor": {"name": "Arista"},
                "vulnerability": {
                    "id": "CVE-2026-114625", "score": {"base": 9.8}, "severity": "CRITICAL", "known_exploited": True,
                    "kev": {"date_added": "2026-10-26", "ransomware_use": "Known", "newly_added": True},
                    "epss": {"score": 0.941, "percentile": 0.992},
                },
                "source": {}, "modified_only": False,
            }],
        }
        report = build_org_report(data)
        self.assertIn("**Known Exploited (KEV):** 1 (1 newly added)", report)
        self.assertIn("**Sources unavailable:** advisories.ncsc.nl (TLS certificate not trusted)", report)
        self.assertIn("- **Known Exploited (KEV):** Yes\n- **Added to KEV:** 2026-10-26 (new in this window)\n- **Ransomware Use:** Known", report)
        self.assertIn("- **EPSS:** 94.1% chance of exploitation in 30 days (99th percentile)", report)

    def test_article_shows_hash_algorithm_and_cited_report_iocs(self) -> None:
        cited = "https://research.checkpoint.com/2026/infostealer/"
        data = {
            "generated_at": "2026-10-27T06:00:00+00:00",
            "window": {"hours": 24},
            "summary": {"deduped": 1},
            "sources": {"feed_health": self.HEALTH[:1]},
            "items": [{
                "title": "Stealer", "url": "https://news.example/a", "source_feed": "https://news.example/feed",
                "cited_reports": [cited],
                "iocs": [
                    {"type": "hash", "value": "2deedea02811bb8e288db1a96aac44bbfb533fd624b25f000823fa92baabd9a1", "algorithm": "sha256", "context": "SHA-256: ReportPDFReader.exe"},
                    *[{"type": "ip", "value": f"45.12.9.{n}", "source": cited} for n in range(45)],
                ],
            }],
        }
        report = build_articles_report(data)
        self.assertNotIn("Sources unavailable", report)
        self.assertIn("_Cited report: [research.checkpoint.com](https://research.checkpoint.com/2026/infostealer/)_", report)
        self.assertIn("(SHA256; SHA-256: ReportPDFReader.exe)", report)
        self.assertIn("**IOCs from cited report ([research.checkpoint.com](https://research.checkpoint.com/2026/infostealer/)):**", report)
        self.assertIn("- 5 more in the JSON output", report)


if __name__ == "__main__":
    unittest.main()
