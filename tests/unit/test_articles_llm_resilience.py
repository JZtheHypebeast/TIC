"""Articles collection keeps its run when the LLM fails on individual articles."""

from __future__ import annotations

import io
import logging
import unittest
from contextlib import redirect_stderr
from datetime import datetime, timezone
from unittest.mock import patch

from app.services.articles import orchestrator
from app.services.articles.rss_client import FeedEntry

ARTICLE = (
    "Attackers exploited CVE-2026-1234 in a widely used VPN appliance to gain remote code execution "
    "on exposed devices, then deployed ransomware across victim networks after stealing credentials. "
)
LLM_PAYLOAD = {
    "summary": "Attackers exploited a VPN flaw to deploy ransomware.",
    "category": "Active Exploitation",
    "priority": {"score": 80, "label": "High", "reason": "Exploited in the wild."},
}


def _entries(count: int) -> list[FeedEntry]:
    now = datetime.now(timezone.utc)
    return [
        FeedEntry(title=f"Article {index}", url=f"https://example.com/{index}", summary=f"{ARTICLE} Detail {index}.", published=now, feed="https://example.com/feed")
        for index in range(1, count + 1)
    ]


class ArticlesLLMResilienceTest(unittest.TestCase):
    def collect(self, count: int, outcomes: list[str]) -> dict:
        """Run collect() with each LLM call either succeeding ("ok") or timing out ("fail")."""
        calls = iter(outcomes)

        def generate(**_kwargs):
            if next(calls) == "fail":
                raise RuntimeError("Failed to call Ollama generate API at http://localhost:11434: timed out")
            return dict(LLM_PAYLOAD)

        config = {"articles": {"llm_enrichment_enabled": True}, "llm": {"provider": "ollama", "enabled": True}}
        with patch.object(orchestrator, "fetch_entries", return_value=_entries(count)), \
                patch.object(orchestrator, "fetch_page", return_value=""), \
                patch.object(orchestrator.LLMClient, "ensure_ready", return_value=None), \
                patch.object(orchestrator.LLMClient, "generate_json", side_effect=generate), \
                redirect_stderr(io.StringIO()):
            return orchestrator.collect(config, logging.getLogger("test-articles"))

    def test_single_llm_failure_keeps_the_article_and_finishes_the_run(self) -> None:
        with self.assertLogs("test-articles", level="WARNING") as logs:
            payload = self.collect(3, ["ok", "fail", "ok"])

        self.assertEqual([item["title"] for item in payload["items"]], ["Article 1", "Article 2", "Article 3"])
        self.assertEqual(payload["summary"]["llm_enriched"], 2)
        failed = payload["items"][1]
        self.assertIn("timed out", failed["llm_error"])
        self.assertNotIn("llm", failed)
        self.assertEqual(set(failed) & {"healthcare_relevance", "financial_relevance"}, set(payload["items"][0]) & {"healthcare_relevance", "financial_relevance"})
        self.assertIn("LLM enrichment failed for entry 2/3", logs.output[0])

    def test_scattered_failures_do_not_abort(self) -> None:
        with self.assertLogs("test-articles", level="WARNING"):
            payload = self.collect(5, ["fail", "ok", "fail", "fail", "ok"])
        self.assertEqual(len(payload["items"]), 5)
        self.assertEqual(payload["summary"]["llm_enriched"], 2)

    def test_repeated_consecutive_failures_abort_because_ollama_is_unhealthy(self) -> None:
        with self.assertLogs("test-articles", level="WARNING"):
            with self.assertRaisesRegex(RuntimeError, "timed out"):
                self.collect(5, ["ok", "fail", "fail", "fail", "ok"])


if __name__ == "__main__":
    unittest.main()
