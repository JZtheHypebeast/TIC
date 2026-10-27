"""Executive report: statistics across runs, computed wording, LLM guards and the PDF renderer."""

from __future__ import annotations

import json
import logging
import re
import tempfile
import unittest
import zlib
from datetime import date, datetime, timedelta
from pathlib import Path

from app.reporting.builders.executive_pdf import build_pdf, period_label
from app.reporting.executive_stats import article_attack_types, compute_executive_stats, deterministic_brief, report_facts, risk_level
from app.reporting.service import ReportingService
from app.services.export import pdf_canvas

TODAY = date(2026, 10, 27)


class _Results:
    """Builds a results/ and logs/ tree the way the pipelines lay it out."""

    def __init__(self, root: Path) -> None:
        self.results = root / "results"
        self.logs = root / "logs"

    def run(self, category: str, when: datetime, items: list[dict], *, final: bool = True, errors: int = 0) -> None:
        run_dir = self.results / category / f"{when:%Y%m%d}" / f"{when:%H%M%S}"
        run_dir.mkdir(parents=True)
        name = f"{category}.json" if final else f"{category}.partial.json"
        (run_dir / name).write_text(json.dumps({"category": category, "items": items}), encoding="utf-8")
        log = self.logs / f"{when:%Y%m%d}" / f"{category}_{when:%H%M%S}.log"
        log.parent.mkdir(parents=True, exist_ok=True)
        log.write_text("".join(f"{when:%Y-%m-%d %H:%M:%S} | ERROR | tic | failed\n" for _ in range(errors)), encoding="utf-8")

    def stats(self, days: int = 7) -> dict:
        return compute_executive_stats(self.results, self.logs, days, today=TODAY, profile="financial_institution")


def article(slug: str, **fields) -> dict:
    return {"title": slug.replace("-", " ").title(), "url": f"https://news.example/{slug}", "priority": "high", **fields}


def cve(cve_id: str, *, vendor: str = "Cisco", severity: str = "HIGH", kev: bool = False, new_kev: bool = False, score: float = 7.5, epss: float | None = None) -> dict:
    return {
        "vendor": {"name": vendor},
        "modified_only": True,
        "vulnerability": {
            "id": cve_id,
            "severity": severity,
            "score": {"base": score},
            "known_exploited": kev,
            "kev": {"newly_added": True} if new_kev else None,
            "epss": {"score": epss} if epss is not None else None,
            "description": "A flaw &amp; its effects.",
        },
    }


class ExecutiveStatsTest(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.data = _Results(Path(self.temp.name))

    def tearDown(self) -> None:
        self.temp.cleanup()

    def test_items_collected_by_overlapping_runs_count_once(self) -> None:
        first = article("ransomware-hits-bank", llm={"tags": ["ransomware"]}, iocs=[{"type": "ip", "value": "203.0.113.5"}])
        self.data.run("articles", datetime(2026, 10, 25, 8), [first])
        updated = {**first, "url": first["url"] + "/?utm_source=rss", "priority": "critical"}
        self.data.run("articles", datetime(2026, 10, 26, 8), [updated, article("phishing-wave", llm={"tags": ["phishing"]}, iocs=[{"type": "ip", "value": "203.0.113.5"}])])
        stats = self.data.stats()
        self.assertEqual(stats["totals"]["articles"], 2)
        self.assertEqual(stats["totals"]["indicators"], 1)  # the same IP from two reports
        self.assertEqual({row["date"]: row["articles"] for row in stats["daily_articles"]}["2026-10-25"], 1)
        self.assertEqual(stats["notable_reports"][0]["priority"], "Critical")  # the newest version wins

    def test_window_is_whole_days_and_previous_period_is_compared(self) -> None:
        self.data.run("articles", datetime(2026, 10, 21, 0, 0, 1), [article("in-window")])
        self.data.run("articles", datetime(2026, 10, 20, 23, 59, 59), [article("previous-a"), article("previous-b")])
        self.data.run("articles", datetime(2026, 10, 1, 12), [article("too-old")])
        stats = self.data.stats(7)
        self.assertEqual((stats["window"]["start"], stats["window"]["end"]), ("2026-10-21", "2026-10-27"))
        self.assertEqual(stats["totals"]["articles"], 1)
        self.assertEqual(stats["previous_totals"]["articles"], 2)

    def test_failed_incomplete_and_placeholder_runs(self) -> None:
        self.data.run("organizational_awareness", datetime(2026, 10, 26, 9), [cve("CVE-2026-0001")], errors=2)
        self.data.run("articles", datetime(2026, 10, 26, 9), [article("partial-run")], final=False)
        placeholder = {"title": "Offline placeholder article", "source": "articles_stub", "url": "https://example.invalid/articles-placeholder"}
        self.data.run("articles", datetime(2026, 10, 27, 9), [placeholder])
        stats = self.data.stats()
        coverage = {row["pipeline"]: row for row in stats["coverage"]}
        self.assertEqual((coverage["organizational_awareness"]["runs"], coverage["organizational_awareness"]["failed_runs"]), (1, 1))
        self.assertEqual((coverage["articles"]["runs"], coverage["articles"]["incomplete_runs"], coverage["articles"]["unique_items"]), (2, 1, 1))
        self.assertEqual(coverage["geofeed"]["runs"], 0)

    def test_attack_types_carry_their_techniques(self) -> None:
        powershell = {"id": "T1059.001", "name": "PowerShell"}
        self.data.run(
            "articles",
            datetime(2026, 10, 27, 8),
            [
                article("lockbit-returns", llm={"tags": ["Ransomware"]}, mitre_techniques=[powershell, {"id": "T1486", "name": "Data Encrypted for Impact"}]),
                article("akira-extortion", llm={"tags": ["extortion"]}, mitre_techniques=[{"id": "T1486", "name": "Data Encrypted for Impact"}]),
                article("edge-zero-day", classification="active_exploitation", mitre_techniques=[powershell]),
                article("vendor-earnings"),
            ],
        )
        stats = self.data.stats()
        types = {row["name"]: row for row in stats["attack_types"]["types"]}
        self.assertEqual(stats["attack_types"]["types"][0]["name"], "Ransomware & extortion")
        self.assertEqual(types["Ransomware & extortion"]["articles"], 2)
        self.assertEqual(types["Ransomware & extortion"]["techniques"][0], {"id": "T1486", "name": "Data Encrypted for Impact", "articles": 2})
        self.assertEqual(types["Vulnerability exploitation"]["articles"], 1)
        self.assertEqual(stats["attack_types"]["articles_without_type"], 1)
        self.assertEqual(article_attack_types({"title": "Brute force attempts", "llm": {"tags": ["ratings"]}}), ["Credential theft & account takeover"])

    def test_threat_actors_rank_by_reports(self) -> None:
        self.data.run(
            "articles",
            datetime(2026, 10, 27, 8),
            [
                article("a", threat_actors=[{"name": "Lazarus"}], mitre_techniques=[{"id": "T1204", "name": "User Execution"}]),
                article("b", threat_actors=[{"name": "lazarus"}, {"name": "APT28"}]),
                article("c", threat_actors=[{"name": "Unknown"}]),
            ],
        )
        actors = self.data.stats()["threat_actors"]
        self.assertEqual([(row["name"], row["articles"]) for row in actors], [("Lazarus", 2), ("APT28", 1)])
        self.assertEqual(actors[0]["techniques"][0]["id"], "T1204")

    def test_vulnerabilities_rank_known_exploited_first(self) -> None:
        self.data.run(
            "organizational_awareness",
            datetime(2026, 10, 27, 8),
            [cve("CVE-2026-0001", severity="CRITICAL", score=10.0), cve("CVE-2026-0002", kev=True, new_kev=True, vendor="Microsoft", epss=0.4), cve("CVE-2026-0003", kev=True, score=9.0)],
        )
        self.data.run("articles", datetime(2026, 10, 27, 9), [article("x", vulnerabilities=[{"id": "cve-2026-0002"}, {"id": "CVE-2026-0002"}])])
        vulns = self.data.stats()["vulnerabilities"]
        self.assertEqual([row["id"] for row in vulns["priority"]], ["CVE-2026-0002", "CVE-2026-0003", "CVE-2026-0001"])
        self.assertEqual((vulns["kev"], vulns["kev_newly_added"], vulns["severity"]["CRITICAL"]), (2, 1, 1))
        self.assertEqual(vulns["priority"][0]["description"], "A flaw & its effects.")
        self.assertEqual(vulns["in_the_news"], [{"id": "CVE-2026-0002", "articles": 1, "vendor": "Microsoft", "severity": "High"}])

    def test_computed_wording_states_the_figures(self) -> None:
        self.data.run("organizational_awareness", datetime(2026, 10, 27, 8), [cve("CVE-2026-0002", kev=True, new_kev=True)])
        self.data.run("articles", datetime(2026, 10, 27, 9), [article("lockbit", llm={"tags": ["ransomware"]}, iocs=[{"type": "domain", "value": "evil.example"}])])
        stats = self.data.stats()
        brief = deterministic_brief(stats)
        self.assertEqual(risk_level(stats), "High")
        self.assertTrue(brief["risk_posture"].startswith("High: 1 known exploited vulnerability affects monitored vendors"))
        self.assertIn("GeoFeed did not run", brief["risk_posture"])
        self.assertIn("Ransomware & extortion was the most common attack type", brief["executive_summary"])
        for action in brief["recommended_actions"]:
            self.assertRegex(action, r"^Within (24|48) hours|^Within 7 days")
            self.assertRegex(action, r"(Team|Lead): ")
        self.assertTrue(any("CVE-2026-0002 (Cisco)" in fact for fact in report_facts(stats)))


class NarrativeGuardTest(unittest.TestCase):
    def test_sentences_with_numbers_outside_the_facts_are_dropped(self) -> None:
        facts = "80 threat reports were analysed. 9 are in CISA's catalogue."
        text = "80 threat reports were analysed. 9 critical CVEs scored 9.8 or higher.\n\nAct now on the 9 CVEs."
        self.assertEqual(ReportingService._supported_by(text, facts), "80 threat reports were analysed.\n\nAct now on the 9 CVEs.")

    def test_llm_posture_must_state_the_computed_level(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data = _Results(Path(tmp))
            data.run("organizational_awareness", datetime.now(), [cve("CVE-2026-0002", kev=True, new_kev=True)])
            service = ReportingService(repository=type("Repo", (), {"results_root": data.results})(), logger=logging.getLogger("t"))
            stats = compute_executive_stats(data.results, data.logs, 7)
            drafted = {"executive_summary": "One CVE affecting monitored vendors is listed. " * 6, "risk_posture": "Elevated", "recommended_actions": []}
            service._generate_exec_brief = lambda _stats: drafted
            brief = service._executive_brief(stats)
        self.assertTrue(brief["risk_posture"].startswith("High:"))
        self.assertEqual(brief["source"], "llm")
        self.assertEqual(brief["recommended_actions"], deterministic_brief(stats)["recommended_actions"])


class PdfTest(unittest.TestCase):
    def test_widths_match_helvetica_metrics_and_wrapping_fits(self) -> None:
        self.assertAlmostEqual(pdf_canvas.text_width("A a", 10), (667 + 278 + 556) / 100)
        self.assertAlmostEqual(pdf_canvas.text_width("A", 10, bold=True), 7.22)
        lines = pdf_canvas.wrap("The quick brown fox jumps over the lazy dog " * 5, 120, 9.5)
        self.assertTrue(all(pdf_canvas.text_width(line, 9.5) <= 120 for line in lines))
        self.assertEqual(pdf_canvas.truncate("A long label that will not fit", 60, 9)[-1], "…")

    def test_report_renders_every_section_with_links(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data = _Results(Path(tmp))
            data.run("organizational_awareness", datetime(2026, 10, 27, 8), [cve(f"CVE-2026-{i:04d}", kev=i < 3, severity="CRITICAL" if i % 3 == 0 else "HIGH") for i in range(40)])
            data.run(
                "articles",
                datetime(2026, 10, 26, 8),
                [article(f"story-{i}", llm={"tags": ["ransomware", "phishing"][i % 2 :], "summary": "Attackers did things. " * 8}, threat_actors=[{"name": "Lazarus"}] if i % 4 == 0 else [], mitre_techniques=[{"id": "T1059.001", "name": "PowerShell"}], iocs=[{"type": "hash", "value": f"{i:064x}"}]) for i in range(30)],
            )
            data.run("geofeed", datetime(2026, 10, 27, 7), [{"title": "Strait closed", "url": "https://geo.example/strait", "risk_level": "High", "decision": "Action Required", "countries_involved": "Aruba, Venezuela", "score": 9}])
            stats = data.stats()
        brief = deterministic_brief(stats) | {"source": "llm", "executive_summary": "Ünïcode “quotes” — and ✓ symbols render safely.\n\nSecond paragraph."}
        pdf = build_pdf(stats, brief, organization="Centrale Bank van Aruba", generated=datetime(2026, 10, 27, 16, 0))
        self.assertTrue(pdf.startswith(b"%PDF-1.4") and pdf.rstrip().endswith(b"%%EOF"))
        pages = len(re.findall(rb"/Type /Page\b", pdf))
        text = b"".join(zlib.decompress(stream) for stream in re.findall(rb"stream\n(.*?)\nendstream", pdf, re.S)).decode("latin-1")
        for heading in ("Executive summary", "Key findings", "Recommended actions", "Most common attack types", "Most referenced threat actors", "Top MITRE ATT&CK techniques", "Vulnerability exposure", "Priority vulnerabilities", "Geopolitical developments", "Indicators of compromise", "Collection coverage", f"Page {pages} of {pages}"):
            self.assertIn(heading, text)
        self.assertIn("Summary drafted by TIC's local language model", text)
        self.assertIn(b"/URI (https://nvd.nist.gov/vuln/detail/CVE-2026-0000)", pdf)
        self.assertEqual(period_label(stats), "21–27 Oct 2026")


if __name__ == "__main__":
    unittest.main()
