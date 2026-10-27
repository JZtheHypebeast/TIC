"""GeoFeed analysis (region, grounding checks, relevance to the bank) and the GeoFeed and article PDFs."""

from __future__ import annotations

import logging
import re
import tempfile
import unittest
import zlib
from datetime import datetime
from pathlib import Path

from app.pipelines.common import run_pipeline
from app.reporting.builders import articles_pdf, geofeed_pdf
from app.reporting.service import ReportingService
from app.services.export import pdf_canvas
from app.services.geofeed.analysis import analyze, assess, backfill, decision, display_title, headline_key, is_on_topic, is_relevant, split_publisher
from app.services.geofeed.region import canonical_country, locate
from app.storage.repository import Repository


def llm(**fields) -> dict:
    """An LLM proposal with quiet defaults."""
    return {"summary": "Not specified", "event": "other", "aggressor": "Not specified", "target": "Not specified", "war_signals": [], "trend": "Stable", "trend_evidence": "", "risk_level": "Low", **fields}


def item(title: str, summary: str = "", proposal: dict | None = None, **fields) -> dict:
    return {"title": title, "url": f"https://news.example/{headline_key(title).replace(' ', '-')}", "published": "2026-10-27T12:00:00+00:00", **analyze(title, summary, proposal), **fields}


def pdf_text(pdf: bytes) -> str:
    return b"".join(zlib.decompress(stream) for stream in re.findall(rb"stream\n(.*?)\nendstream", pdf, re.S)).decode("latin-1")


class RegionTest(unittest.TestCase):
    def test_tiers_rank_by_the_closest_place(self) -> None:
        self.assertEqual(locate("Aruba coast guard intercepts a boat from Paraguaná").name, "Aruba")
        self.assertEqual(locate("Netherlands extends US aviation agreement despite tensions - Curaçao Chronicle").name, "Dutch Caribbean")
        self.assertEqual(locate("Venezuela mobilizes troops on the Guyana border").name, "Venezuela & Colombia")
        self.assertEqual(locate("El Salvador sends special forces to Haiti").name, "Wider Caribbean")
        self.assertEqual(locate("Houthis hit Saudi refinery").name, "Rest of world")

    def test_hpe_aruba_products_and_the_pronoun_us_are_not_places(self) -> None:
        self.assertEqual(locate("HPE Aruba Networking AOS-8 flaws patched; ArubaOS update").tier, 4)
        self.assertEqual(locate("Let us know what you think").countries, ())
        self.assertEqual(locate("2 US Navy ships collide in Caribbean").countries, ("United States",))
        self.assertEqual(canonical_country("Venezuelan government"), "Venezuela")
        self.assertEqual(canonical_country("Houthis"), "Yemen")

    def test_publisher_suffix_is_split_off(self) -> None:
        self.assertEqual(
            split_publisher("Minister Hato over veiligheid en inbraken - Amigoe Aruba", "Minister Hato over veiligheid en inbraken  Amigoe Aruba"),
            ("Minister Hato over veiligheid en inbraken", "", "Amigoe Aruba"),
        )
        self.assertEqual(split_publisher("2 US Navy ships collide in Caribbean - ABC News - Breaking News, Latest News and Videos")[2], "ABC News")
        self.assertEqual(headline_key("Sargeant Said to Exit Venezuela Oil Stake - EnergyNow.com"), headline_key("Sargeant said to exit Venezuela oil stake"))
        self.assertEqual(display_title({"title": "Tensions Rise - An essay", "url": "https://warontherocks.com/x", "publisher": ""}), "Tensions Rise - An essay")


class AnalysisTest(unittest.TestCase):
    def test_signals_need_evidence_from_the_text_of_the_right_kind(self) -> None:
        text = "Venezuela deployed two frigates and 3,000 troops to the border on Tuesday."
        proposal = llm(
            event="military_activity",
            war_signals=[
                {"type": "naval", "evidence": "deployed two frigates"},
                {"type": "ground", "evidence": "3,000 troops to the border"},
                {"type": "air", "evidence": "F-35 jets overhead"},  # not in the text
                {"type": "strike", "evidence": "on Tuesday"},  # in the text, but not an attack
            ],
        )
        result = analyze("Venezuela reinforces border", text, proposal)
        self.assertEqual([signal["type"] for signal in result["war_signals"]], ["naval", "ground"])
        self.assertEqual(result["risk_level"], "High")
        self.assertEqual(result["region"]["name"], "Venezuela & Colombia")
        self.assertIn("regional_security", [channel["id"] for channel in result["cba"]["channels"]])

    def test_signals_on_non_military_news_and_unnamed_actors_are_dropped(self) -> None:
        result = analyze(
            "Boeing moves MQ-25A airframe to Illinois",
            "The airframe is being trucked to Illinois.",
            llm(event="other", aggressor="China", target="Boeing", war_signals=[{"type": "ground", "evidence": "being trucked"}]),
        )
        self.assertEqual(result["war_signals"], [])
        self.assertEqual(result["aggressor"], "Not specified")
        self.assertEqual(result["target"], "Boeing")
        self.assertFalse(is_relevant({**result, "title": "Boeing"}))

    def test_summary_sentences_with_names_or_numbers_from_outside_the_text_are_dropped(self) -> None:
        title = "Chevron, Shell Closing in on First Big Oil Deals in Venezuela Since US Captured Maduro"
        summary = "Chevron and Shell are close to oil deals in Venezuela. This follows the US recognising Juan Guaido as interim president in 2019."
        self.assertEqual(analyze(title, "", llm(summary=summary))["summary"], "Chevron and Shell are close to oil deals in Venezuela.")

    def test_trend_needs_evidence_or_agreeing_cues(self) -> None:
        unsupported = analyze("Talks continue in Caracas", "Officials held talks and agreed a dialogue.", llm(trend="Escalating", trend_evidence="tanks rolled in"))
        self.assertEqual(unsupported["trend"], "De-escalating")
        supported = analyze("Iran threatens strikes", "Iran said it would retaliate with strikes.", llm(trend="Escalating", trend_evidence="it would retaliate"))
        self.assertEqual((supported["trend"], supported["trend_evidence"]), ("Escalating", "it would retaliate"))

    def test_keyword_rules_stand_in_when_the_llm_is_unavailable(self) -> None:
        result = analyze("US carrier strike group enters the Caribbean", "Fighter jets flew patrols near Venezuela.", None)
        self.assertEqual([signal["type"] for signal in result["war_signals"]], ["naval", "air"])
        self.assertEqual(result["analysis_source"], "keywords")
        self.assertEqual(backfill({"title": "US carrier strike group enters the Caribbean", "summary": ""})["region"]["name"], "Wider Caribbean")

    def test_relevance_to_the_bank_follows_proximity_and_channels(self) -> None:
        aruba = analyze("Aruba closes airspace as Venezuela tensions rise", "Flights cancelled at Aruba's airport.", llm(event="military_activity", war_signals=[{"type": "airspace", "evidence": "closes airspace"}], risk_level="Elevated"))
        self.assertEqual(aruba["cba"]["level"], "High")
        self.assertEqual(decision(aruba["cba"]["level"], aruba["risk_level"]), "Action Required")
        self.assertIn("tourism", [channel["id"] for channel in aruba["cba"]["channels"]])
        distant = analyze("Royal Navy lacks ships for the High North", "A UK committee report.", llm(event="political"))
        self.assertEqual(distant["cba"]["level"], "Low")
        self.assertFalse(is_on_topic("Wellness takes root in Aruba resorts"))

    def test_assessment_tallies_the_focus_region(self) -> None:
        items = [
            item("Venezuela deploys troops to the border", "", llm(event="military_activity", war_signals=[{"type": "ground", "evidence": "deploys troops"}], trend="Escalating", trend_evidence="deploys troops")),
            item("Venezuela mobilizes militias near Aruba", "", llm(event="military_activity", war_signals=[{"type": "ground", "evidence": "mobilizes militias"}], trend="Escalating", trend_evidence="mobilizes militias")),
            item("Oil prices rise on Hormuz attack", "A tanker was struck.", llm(event="conflict", war_signals=[{"type": "strike", "evidence": "tanker was struck"}])),
        ]
        assessment = assess(items)
        self.assertEqual((assessment["focus_items"], assessment["war_signal_focus_items"], assessment["trend"]["overall"]), (2, 2, "Escalating"))
        self.assertEqual(assessment["posture"], "High")
        self.assertEqual(assessment["countries"][0]["name"], "Venezuela")


class ReportPdfTest(unittest.TestCase):
    def geofeed_payload(self) -> dict:
        items = [
            item("Venezuela mobilizes militias near Aruba - Reuters", "", llm(event="military_activity", aggressor="Venezuela", target="Aruba", war_signals=[{"type": "ground", "evidence": "mobilizes militias"}]), publisher="Reuters"),
            item("Curaçao coast guard intercepts migrant boat", "", llm(event="crime")),
            item("Houthis hit Saudi Ras Tanura refinery with missile", "", llm(event="conflict", aggressor="Houthis", target="Ras Tanura", war_signals=[{"type": "strike", "evidence": "hit Saudi Ras Tanura refinery with missile"}])),
            {"title": "Old run item about Venezuela sanctions and oil exports - EnergyNow.com", "url": "https://news.google.com/rss/articles/x", "summary": "Old run item", "risk_level": "Moderate"},
        ]
        return {
            "window": {"hours": 24, "start": "2026-10-26T16:00:00+00:00", "end": "2026-10-27T16:00:00+00:00"},
            "summary": {"llm_enriched": 3},
            "sources": {"feed_health": [{"url": "https://gcaptain.com/feed/", "ok": True}, {"url": "https://dead.example/rss", "ok": False, "error": "HTTP 404"}], "filtering": {"fetched": 40, "in_window": 10, "duplicates": 2, "off_topic": 4, "excluded_terms": 0}},
            "items": items,
        }

    def test_geofeed_pdf_covers_region_signals_and_bank_risk(self) -> None:
        pdf = geofeed_pdf.build_pdf(self.geofeed_payload(), organization="Centrale Bank van Aruba", generated=datetime(2026, 10, 27, 18, 0))
        self.assertTrue(pdf.startswith(b"%PDF-1.4"))
        text = pdf_text(pdf)
        for heading in ("Situation overview", "REGIONAL RISK POSTURE", "Risk to Centrale Bank van Aruba", "War signals", "Countries involved", "Aruba and Caribbean developments", "Elsewhere in the world", "Sources and method", "High relevance to CBA"):
            self.assertIn(heading, text)
        self.assertIn("Venezuela mobilizes militias near Aruba", text)
        self.assertNotIn("near Aruba - Reuters", text)
        self.assertIn("dead.example", text)
        self.assertEqual(geofeed_pdf.period_label(self.geofeed_payload()), "26–27 Oct 2026")

    def test_article_pdf_lists_every_report_with_indicators(self) -> None:
        reports = [
            {
                "title": f"Report {index}",
                "url": f"https://news.example/report-{index}",
                "published": "2026-10-27T10:00:00+00:00",
                "classification": "active_exploitation" if index % 2 else "vulnerability",
                "priority": "critical" if index == 0 else "high",
                "llm": {"summary": f"Summary {index}.", "technical_analysis": "Technical detail.", "tags": ["ransomware"]},
                "threat_actors": [{"name": "Lazarus"}] if index == 1 else [],
                "mitre_techniques": [{"id": "T1059.001", "name": "PowerShell"}],
                "vulnerabilities": [{"id": "CVE-2026-0001", "severity": "Critical", "cvss": "9.8"}],
                "iocs": [{"type": "ip", "value": f"203.0.113.{value}", "ip_scope": "public"} for value in range(12)],
                "detection_artifacts": [{"name": "Hunt", "idea": "Look for it.", "type": "Endpoint"}],
            }
            for index in range(3)
        ]
        payload = {"window": {"hours": 24, "start": "2026-10-27T00:00:00+00:00", "end": "2026-10-27T16:00:00+00:00"}, "summary": {"fetched": 100, "filtered": 10, "deduped": 3, "llm_enriched": 3}, "items": reports}
        text = pdf_text(articles_pdf.build_pdf(payload, organization="Centrale Bank van Aruba", generated=datetime(2026, 10, 27, 18, 0)))
        for heading in ("Priority reports", "Report mix", "Most common attack types", "Threat actors named", "Top MITRE ATT&CK techniques", "Vulnerabilities in the news", "Reports", "Sources and method", "Report 0", "Report 2", "203.0.113.7", "4 more indicators"):
            self.assertIn(heading, text)

    def test_letters_outside_winansi_get_a_lookalike(self) -> None:
        self.assertEqual(pdf_canvas._encode("Anadolu Ajansı → Kraków"), "Anadolu Ajansi › Kraków".encode("cp1252"))


class WiringTest(unittest.TestCase):
    def test_pipeline_with_a_pdf_builder_writes_pdf_instead_of_markdown(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repository = Repository(results_root=Path(tmp) / "results")
            result = run_pipeline(
                category="geofeed",
                collector=lambda config: ReportPdfTest().geofeed_payload(),
                pdf_builder=geofeed_pdf.build_pdf,
                repository=repository,
                logger=logging.getLogger("test"),
                config={"reports": {"organization_name": "Test Bank"}},
            )
            self.assertEqual(set(result.artifacts) - {"elastic_result"}, {"json", "pdf", "log"})
            self.assertIn("Test Bank", pdf_text(result.artifacts["pdf"].read_bytes()))

    def test_geofeed_category_report_is_the_designed_pdf(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repository = Repository(results_root=Path(tmp) / "results")
            run = repository.create_run_dir("geofeed")
            repository.write_json(run.run_dir / "geofeed.json", ReportPdfTest().geofeed_payload())
            report = ReportingService(repository, logging.getLogger("test"), {}).generate_category_report("geofeed")
            self.assertIn("GeoFeed Situation Report", pdf_text(report.artifacts["pdf"].read_bytes()))
            self.assertIn("## Risk to the bank", report.artifacts["markdown"].read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
