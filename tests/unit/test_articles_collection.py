"""Article collection: main-content selection, cited reports, listing links, feed parsing and health."""

from __future__ import annotations

import io
import logging
import unittest
from contextlib import redirect_stderr
from datetime import datetime, timezone
from unittest.mock import patch

from app.services.articles import orchestrator, rss_client
from app.services.articles.cleaner import clean_article_text, find_article_links
from app.services.articles.rss_client import FeedEntry, _parse_feed

STORY = " ".join(f"Attackers abused the flaw in step {index} to deploy a loader on exposed servers." for index in range(40))


class MainContentTest(unittest.TestCase):
    def test_largest_article_block_wins_over_a_leading_promo(self) -> None:
        page = f"<html><body><article><h3>Webinar: 11 Real Stories</h3><p>Register now.</p></article><article><p>{STORY}</p></article></body></html>"
        text = clean_article_text(page)
        self.assertIn("step 39", text)
        self.assertNotIn("Webinar", text)

    def test_cms_content_div_is_found_when_main_holds_only_a_header(self) -> None:
        page = (
            "<html><body><main><h1>Title</h1><p>By the team</p></main>"
            f'<div class="post entry-content-wrapper"><div class="inner"><p>{STORY}</p></div><div><p>more</p></div></div>'
            "<footer>footer</footer></body></html>"
        )
        self.assertIn("step 39", clean_article_text(page))

    def test_menu_heading_near_the_top_does_not_cut_the_story(self) -> None:
        page = f"<html><body><main><p>Topics</p><p>Threat intel</p><p>{STORY}</p><p>Related articles</p><p>Other story text</p></main></body></html>"
        text = clean_article_text(page)
        self.assertIn("step 39", text)
        self.assertNotIn("Other story text", text)


class CitedReportTest(unittest.TestCase):
    PAGE = (
        '<html><body><nav><a href="https://unit42.paloaltonetworks.com/menu-link-report/">menu</a></nav>'
        f"<article><p>{STORY}</p>"
        '<p>According to <a href="https://research.checkpoint.com/2026/infostealer-riding-the-ai-train/">Check Point</a>,'
        ' see also <a href="https://research.checkpoint.com/">their blog</a>, our <a href="/related/">story</a> and'
        ' <a href="https://sansec.io/research/magento-loader">Sansec</a>.</p></article></body></html>'
    )

    def test_only_article_body_links_are_returned(self) -> None:
        links = find_article_links(self.PAGE, "https://news.example/story")
        self.assertIn("https://news.example/related/", links)
        self.assertNotIn("https://unit42.paloaltonetworks.com/menu-link-report/", links)

    def test_research_report_links_are_selected_not_homepages(self) -> None:
        sources = ("research.checkpoint.com/20", "sansec.io/research/", "unit42.paloaltonetworks.com/")
        picked = orchestrator._cited_report_urls(self.PAGE, "https://news.example/story", sources, limit=2)
        self.assertEqual(picked, ["https://research.checkpoint.com/2026/infostealer-riding-the-ai-train/", "https://sansec.io/research/magento-loader"])

    def test_cited_iocs_are_tagged_and_deduplicated(self) -> None:
        base = [{"type": "domain", "value": "evil-cdn.com"}]
        with patch.object(orchestrator, "fetch_page", return_value=f"<html><body><article><p>{STORY} C2 evil-cdn[.]com and 45.12.9[.]8</p></article></body></html>"):
            cited = orchestrator._read_cited_report("https://research.checkpoint.com/2026/x/", [], 30, logging.getLogger("t"))
        merged = orchestrator._merge_cited_iocs(base, cited["iocs"])
        self.assertEqual([(item["type"], item["value"], item.get("source")) for item in merged], [
            ("domain", "evil-cdn.com", None),
            ("ip", "45.12.9.8", "https://research.checkpoint.com/2026/x/"),
        ])


class ListingLinkTest(unittest.TestCase):
    def test_entries_sharing_one_link_are_not_fetched(self) -> None:
        now = datetime.now(timezone.utc)
        listing = "https://vendor.example/advisories/upcoming/"
        entries = [
            FeedEntry("ZDI-CAN-1: Vendor A", listing, "Vendor A CVSS 7.8 reported 2026-10-26 deadline 2027-02-23", now, "feed-zdi"),
            FeedEntry("ZDI-CAN-2: Vendor B", listing, "Vendor B CVSS 5.5 reported 2026-10-26 deadline 2027-02-23", now, "feed-zdi"),
            FeedEntry("Real article", "https://news.example/a", "summary text for the real article here", now, "feed-news"),
        ]
        config = {"articles": {"llm_enrichment_enabled": False}}
        with patch.object(orchestrator, "fetch_entries", return_value=entries), \
                patch.object(orchestrator, "fetch_page", return_value="") as fetched, \
                redirect_stderr(io.StringIO()):
            orchestrator.collect(config, logging.getLogger("t"))
        self.assertEqual([call.args[0] for call in fetched.call_args_list], ["https://news.example/a"])


class FeedParsingTest(unittest.TestCase):
    def test_atom_root_feed_is_parsed_with_published_time(self) -> None:
        atom = (
            '<feed xmlns="http://www.w3.org/2005/Atom"><entry><title>Post</title><link href="https://blog.example/p"/>'
            "<published>2026-10-26T08:00:00Z</published><updated>2026-10-28T09:00:00Z</updated></entry></feed>"
        )
        entries = _parse_feed(atom, "feed")
        self.assertEqual([(entry.title, entry.url, entry.published.day) for entry in entries], [("Post", "https://blog.example/p", 26)])

    def test_feed_health_records_failures_and_counts(self) -> None:
        rss = "<rss><channel><item><title>A</title><link>https://x.example/a</link></item></channel></rss>"
        responses = {
            "https://ok.example/feed": (rss, {"url": "https://ok.example/feed", "ok": True, "error": None, "entries": 0, "seconds": 0.1}),
            "https://bad.example/feed": ("", {"url": "https://bad.example/feed", "ok": False, "error": "TLS certificate not trusted", "entries": 0, "seconds": 0.1}),
            "https://html.example/feed": ("<html>login</html>", {"url": "https://html.example/feed", "ok": True, "error": None, "entries": 0, "seconds": 0.1}),
        }
        health: list[dict] = []
        with patch.object(rss_client, "fetch_feed", side_effect=lambda url, **_: responses[url]):
            entries = rss_client.fetch_entries(list(responses), logging.getLogger("t"), True, health=health)
        self.assertEqual(len(entries), 1)
        self.assertEqual([(item["ok"], item["entries"], item["error"]) for item in health], [
            (True, 1, None),
            (False, 0, "TLS certificate not trusted"),
            (False, 0, "not a valid RSS/Atom feed"),
        ])


if __name__ == "__main__":
    unittest.main()
