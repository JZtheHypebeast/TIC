"""Precision/recall regression suite for deterministic IOC extraction.

Run directly for a scored report: python -m tests.unit.test_ioc_corpus
"""

from __future__ import annotations

import json
import unittest
from pathlib import Path
from typing import Any, Callable

from app.services.articles.classifier import extract_iocs

CORPUS = Path(__file__).resolve().parents[1] / "fixtures" / "ioc_corpus.json"


def load_cases() -> list[dict[str, Any]]:
    return json.loads(CORPUS.read_text(encoding="utf-8"))["cases"]


def score_case(case: dict[str, Any], extract: Callable[..., list[dict[str, Any]]] = extract_iocs) -> dict[str, Any]:
    found = {(item["type"], item["value"]) for item in extract(case["text"], source_urls=case.get("source_urls"))}
    expected = {tuple(pair) for pair in case.get("expected", [])}
    forbidden = {tuple(pair) for pair in case.get("forbidden", [])}
    ignored = {tuple(pair) for pair in case.get("ignore", [])}
    unexpected = found & forbidden
    if case.get("complete"):
        unexpected |= found - expected - ignored
    return {"name": case["name"], "hits": found & expected, "missed": expected - found, "false_positives": unexpected}


def score_corpus(extract: Callable[..., list[dict[str, Any]]] = extract_iocs) -> dict[str, Any]:
    results = [score_case(case, extract) for case in load_cases()]
    hits = sum(len(result["hits"]) for result in results)
    missed = sum(len(result["missed"]) for result in results)
    false_positives = sum(len(result["false_positives"]) for result in results)
    return {
        "cases": results,
        "recall": hits / (hits + missed) if hits + missed else 1.0,
        "precision": hits / (hits + false_positives) if hits + false_positives else 1.0,
        "hits": hits,
        "missed": missed,
        "false_positives": false_positives,
    }


class IOCCorpusTest(unittest.TestCase):
    def test_every_labelled_case(self) -> None:
        for result in score_corpus()["cases"]:
            with self.subTest(result["name"]):
                self.assertEqual(result["missed"], set(), "expected IOCs were not extracted")
                self.assertEqual(result["false_positives"], set(), "false positives were extracted")


if __name__ == "__main__":
    report = score_corpus()
    for result in report["cases"]:
        status = "ok  " if not result["missed"] and not result["false_positives"] else "FAIL"
        print(f"{status} {result['name']}")
        for pair in sorted(result["missed"]):
            print(f"       missed: {pair}")
        for pair in sorted(result["false_positives"]):
            print(f"       false positive: {pair}")
    print(f"\nprecision {report['precision']:.0%}  recall {report['recall']:.0%}  "
          f"(hits {report['hits']}, missed {report['missed']}, false positives {report['false_positives']})")
