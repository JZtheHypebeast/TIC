"""HTTP smoke, workflow, background responsiveness, and file boundary tests."""

from __future__ import annotations

import json
import tempfile
import threading
import time
import unittest
from datetime import datetime, timedelta
from http.server import ThreadingHTTPServer
from unittest.mock import patch
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from app.web.jobs import JobManager
from app.web.server import ConnectedClients, create_handler


class FakeActions:
    def __init__(self, config_dir: Path, results_root: Path) -> None:
        self.config = {
            "runtime": {"config_dir": str(config_dir), "active_profile": "alpha", "available_profiles": ["alpha", "beta"]},
            "profiles": {"default": "alpha"},
            "results": {"base_dir": "results"},
            "llm": {"provider": "ollama", "enabled": True, "timeout_seconds": 120},
            "reports": {"executive_summary_allowed_days": [2, 7, 30]},
        }
        self.reporting = type("Reporting", (), {"config": self.config})()
        self.results_root = results_root
        self.repository = type("Repository", (), {"results_root": results_root})()
        self.release_collection = threading.Event()
        self.collection_started = threading.Event()

    def latest_result_folders(self):
        return {"articles": "No runs found"}

    def active_profile_name(self):
        return self.config["runtime"]["active_profile"]

    def available_profiles(self):
        return self.config["runtime"]["available_profiles"]

    def active_source_profile(self):
        return {"name": self.active_profile_name()}

    def ip_reputation_inbox_files(self):
        return []

    def switch_profile(self, name):
        if name not in self.available_profiles():
            return False, "Unknown profile"
        self.config["runtime"]["active_profile"] = name
        self.config["profiles"]["default"] = name
        return True, f"Active profile switched to: {name}"

    def run_collection_job(self, category, hours, report_progress):
        self.collection_started.set()
        report_progress(completed=0, total=1, label="Running controlled action", records=0)
        self.release_collection.wait(timeout=4)
        report_progress(completed=1, total=1, label="Completed controlled action", records=3)
        return [{"run_dir": str(self.results_root / category / "20261018" / "120000")}]

    def run_organizational_awareness(self, hours):
        return {"run_dir": "results/organizational_awareness"}

    def run_articles(self, hours):
        return {"run_dir": "results/articles"}

    def run_geofeed(self, hours):
        return {"run_dir": "results/geofeed"}

    def generate_category_report(self, category):
        return {"report_name": category, "artifacts": {"markdown": str(self.results_root / category / "report.md")}}

    def generate_executive_summary(self, days):
        return {"report_name": "executive", "lookback_days": days}

    def lookup_ip_reputation(self, address):
        return {"address": address, "risk": "Low"}

    def scan_ip_reputation_inbox(self, files):
        return [{"file": name, "status": "completed"} for name in sorted(files)]

    def test_connections(self):
        return "Ollama connection check result"


class WebServerTest(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        root = Path(self.temp.name)
        self.config_dir = root / "config"
        self.config_dir.mkdir()
        (self.config_dir / "default.yaml").write_text("profiles:\n  default: alpha\n", encoding="utf-8")
        self.results = root / "results"
        self.results.mkdir()
        self.actions = FakeActions(self.config_dir, self.results)
        self.jobs = JobManager()
        handler = create_handler(self.actions, self.results, self.actions.config, self.jobs)
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        self.server_thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.server_thread.start()
        self.base = f"http://127.0.0.1:{self.server.server_port}"

    def tearDown(self) -> None:
        self.actions.release_collection.set()
        self.server.shutdown()
        self.server.server_close()
        self.server_thread.join(timeout=2)
        self.jobs.shutdown()
        self.temp.cleanup()

    def request(self, path: str, method: str = "GET", body=None, origin: str | None = None):
        headers = {"Host": f"127.0.0.1:{self.server.server_port}"}
        data = None
        if body is not None:
            data = json.dumps(body).encode()
            headers["Content-Type"] = "application/json"
        if origin is not None:
            headers["Origin"] = origin
        request = Request(self.base + path, data=data, headers=headers, method=method)
        try:
            with urlopen(request, timeout=3) as response:
                payload = response.read()
                content_type = response.headers.get("Content-Type", "")
                parsed = json.loads(payload) if "application/json" in content_type else payload
                return response.status, content_type, parsed
        except HTTPError as error:
            payload = error.read()
            content_type = error.headers.get("Content-Type", "")
            error.close()
            return error.code, content_type, json.loads(payload) if "application/json" in content_type else payload

    def post(self, path: str, body):
        return self.request(path, "POST", body, self.base)

    def test_existing_get_views_and_file_previews(self) -> None:
        run = self.results / "articles" / "20261018" / "120000"
        run.mkdir(parents=True)
        (run / "articles.md").write_text("# Result", encoding="utf-8")
        (run / "report.pdf").write_bytes(b"%PDF-1.4\n%%EOF")
        for path in ("/", "/style.css", "/app.js", "/render.js", "/theme.js", "/assets/cba-mark.svg", "/assets/backdrop-light.svg", "/assets/backdrop-dark.svg", "/api/dashboard", "/api/config", "/api/jobs", "/api/ip/inbox", "/api/results"):
            status, _content_type, _payload = self.request(path)
            self.assertEqual(status, 200, path)
        status, content_type, _payload = self.request("/assets/cba-mark.svg")
        self.assertTrue(content_type.startswith("image/svg+xml"))
        for path in ("/assets/../server.py", "/assets/%2e%2e%2fserver.py", "/assets/missing.svg", "/assets/theme.js"):
            status, _content_type, _payload = self.request(path)
            self.assertEqual(status, 404, path)
        status, _content_type, tree = self.request("/api/results")
        self.assertTrue(any(item["path"].startswith("articles/20261018/120000") for item in tree["tree"]))
        status, _content_type, runs = self.request("/api/results/runs")
        self.assertEqual(status, 200)
        run = next(item for item in runs["runs"] if item["path"] == "articles/20261018/120000")
        self.assertEqual((run["category"], run["date"], run["time"]), ("articles", "20261018", "120000"))
        self.assertEqual({item["name"] for item in run["files"]}, {"articles.md", "report.pdf"})
        status, content_type, body = self.request("/api/file/articles/20261018/120000/articles.md")
        self.assertEqual((status, body.decode()), (200, "# Result"))
        status, content_type, body = self.request("/api/file/articles/20261018/120000/report.pdf")
        self.assertEqual(status, 200)
        self.assertTrue(content_type.startswith("application/pdf"))
        self.assertEqual(body[:5], b"%PDF-")

    def test_dashboard_counts_error_entries_in_recent_run_logs(self) -> None:
        logs = self.results.parent / "logs"
        today = logs / datetime.now().strftime("%Y%m%d")
        old = logs / (datetime.now() - timedelta(days=90)).strftime("%Y%m%d")
        for folder in (today, old):
            folder.mkdir(parents=True)
        (today / "organizational_awareness_142005.log").write_text(
            "2026-10-27 14:20:05 | INFO | tic | Running pipeline\n"
            "2026-10-27 14:20:13 | ERROR | tic | Pipeline category=organizational_awareness failed\n"
            "Traceback (most recent call last):\n"
            "  ERROR | not a log entry\n"
            "2026-10-27 14:20:14 | CRITICAL | tic | Ollama is not running\n",
            encoding="utf-8",
        )
        (today / "articles_150000.log").write_text("2026-10-27 15:00:00 | WARNING | tic | Feed timed out\n", encoding="utf-8")
        (today / "notes.txt").write_text("2026-10-27 15:00:00 | ERROR | tic | not a run log\n", encoding="utf-8")
        (old / "geofeed_090000.log").write_text("2026-07-29 09:00:00 | ERROR | tic | outside the window\n", encoding="utf-8")
        status, _content_type, payload = self.request("/api/dashboard")
        self.assertEqual(status, 200)
        self.assertEqual(payload["errors"], [{"category": "organizational_awareness", "date": today.name, "time": "142005", "errors": 2}])

    def test_status_reports_loopback_address_and_no_network_devices(self) -> None:
        status, _content_type, payload = self.request("/api/status")
        self.assertEqual(status, 200)
        self.assertEqual(payload, {"address": f"127.0.0.1:{self.server.server_port}", "network_access": False, "network_devices": []})

    def test_connected_clients_lists_recent_non_local_addresses(self) -> None:
        clients = ConnectedClients(window_seconds=30)
        with patch("app.web.server.time.time", return_value=1000.0):
            for address in ("127.0.0.1", "::1", "192.168.1.40", "192.168.1.20"):
                clients.touch(address)
        with patch("app.web.server.time.time", return_value=1020.0):
            clients.touch("192.168.1.40")
            self.assertEqual([device["address"] for device in clients.network_devices()], ["192.168.1.20", "192.168.1.40"])
        with patch("app.web.server.time.time", return_value=1045.0):
            self.assertEqual(clients.network_devices(), [{"address": "192.168.1.40", "last_seen": "1970-01-01T00:17:00+00:00"}])

    def test_source_health_endpoints(self) -> None:
        run = self.results / "articles" / "20261027" / "060000"
        run.mkdir(parents=True)
        health = [{"url": "https://feed.example/rss", "ok": False, "error": "HTTP 404", "entries": 0, "seconds": 0.1}]
        (run / "articles.json").write_text(json.dumps({"generated_at": "2026-10-27T05:00:00+00:00", "sources": {"feed_health": health}}), encoding="utf-8")
        status, _content_type, payload = self.request("/api/sources/health")
        self.assertEqual(status, 200)
        articles = next(item for item in payload["pipelines"] if item["category"] == "articles")
        self.assertEqual((articles["run"], articles["feeds"]), ("articles/20261027/060000", health))
        self.assertIsNone(next(item for item in payload["pipelines"] if item["category"] == "geofeed")["feeds"])

        checked = [{"url": "https://feed.example/rss", "ok": True, "error": None, "entries": 3, "kind": "feed", "pipelines": ["articles"]}]
        with patch("app.web.server.check_sources", return_value=checked):
            status, _content_type, payload = self.post("/api/sources/check", {})
        self.assertEqual((status, payload["sources"]), (200, checked))

    def test_all_non_collection_post_workflows_and_config_persistence(self) -> None:
        self.actions.config["test_integrations"] = [{"api-key": "never-return-this"}]
        _status, _type, config_response = self.request("/api/config")
        self.assertEqual(config_response["config"]["test_integrations"][0]["api-key"], "[redacted]")
        status, _type, report = self.post("/api/reports", {"category": "articles"})
        self.assertEqual(status, 200)
        self.assertEqual(report["report_name"], "articles")
        status, _type, lookup = self.post("/api/ip/lookup", {"address": "8.8.8.8"})
        self.assertEqual((status, lookup["address"]), (200, "8.8.8.8"))
        status, _type, scanned = self.post("/api/ip/scan", {"files": ["input.md"]})
        self.assertEqual((status, scanned[0]["file"]), (200, "input.md"))
        status, _type, check = self.post("/api/system/check", {})
        self.assertEqual((status, check["result"]), (200, "Ollama connection check result"))
        status, _type, profile = self.post("/api/profile", {"name": "beta"})
        self.assertEqual((status, profile["active"]), (200, "beta"))
        self.assertEqual(self.actions.active_profile_name(), "beta")
        status, _type, saved = self.post("/api/config", {"config": {"llm": {"enabled": False}, "reports": {"executive_summary_allowed_days": [3, 10]}}})
        self.assertEqual(status, 200)
        self.assertFalse(saved["config"]["llm"]["enabled"])
        persisted = json.loads((self.config_dir / "user.json").read_text(encoding="utf-8"))
        self.assertFalse(persisted["llm"]["enabled"])
        self.assertEqual(persisted["reports"]["executive_summary_allowed_days"], [3, 10])
        self.assertEqual(self.actions.config["runtime"]["active_profile"], "beta")
        status, _type, _saved = self.post("/api/config", {"config": {"results": {"base_dir": "results-alternate"}}})
        self.assertEqual(status, 200)
        alternate = self.results.parent / "results-alternate"
        self.assertEqual(self.actions.repository.results_root, alternate)
        (alternate / "test.txt").write_text("new results root", encoding="utf-8")
        self.assertEqual(self.request("/api/file/test.txt")[2].decode(), "new results root")
        self.assertEqual(self.request("/api/dashboard")[2]["results_base_dir"], "results-alternate")
        self.assertEqual(self.post("/api/config", {"config": {"results": {"base_dir": "../outside"}}})[0], 400)
        self.assertEqual(self.post("/api/config", {"config": {"results": {"base_dir": "."}}})[0], 400)
        self.assertEqual(self.post("/api/config", {"config": {"secrets": {"password": "x"}}})[0], 400)
        self.assertEqual(self.post("/api/config", {"config": {"not_a_setting": True}})[0], 400)
        self.assertEqual(self.post("/api/config", {"config": {"test_integrations": [{"api-key": "new"}]}})[0], 400)

    def test_collection_job_is_background_and_other_views_stay_responsive(self) -> None:
        status, _type, submitted = self.post("/api/collections", {"category": "articles", "lookback_hours": 24})
        self.assertEqual(status, 202, submitted)
        self.assertTrue(self.actions.collection_started.wait(timeout=2))
        status, _type, jobs = self.request("/api/jobs")
        self.assertEqual(status, 200)
        job = next(item for item in jobs["jobs"] if item["id"] == submitted["id"])
        self.assertEqual(job["status"], "running")
        self.assertEqual(job["progress"]["label"], "Running controlled action")
        for path in ("/api/dashboard", "/api/results", "/api/config", "/api/ip/inbox"):
            self.assertEqual(self.request(path)[0], 200, path)
        self.assertEqual(self.post("/api/system/check", {})[0], 200)
        self.actions.release_collection.set()
        deadline = time.monotonic() + 3
        while time.monotonic() < deadline:
            status, _type, final_job = self.request(f"/api/jobs/{submitted['id']}")
            if final_job["status"] == "completed":
                break
            time.sleep(0.01)
        self.assertEqual(final_job["status"], "completed")
        self.assertEqual(final_job["progress"]["records"], 3)

    def test_cross_site_posts_file_escape_and_unsupported_file_are_rejected(self) -> None:
        self.assertEqual(self.request("/api/system/check", "POST", {}, "http://attacker.example")[0], 403)
        outside = self.results.parent / "outside.txt"
        outside.write_text("secret", encoding="utf-8")
        status, _type, _body = self.request("/api/file/%2E%2E/outside.txt")
        self.assertEqual(status, 403)
        binary = self.results / "unexpected.bin"
        binary.write_bytes(b"not previewable")
        status, _type, _body = self.request("/api/file/unexpected.bin")
        self.assertEqual(status, 415)


if __name__ == "__main__":
    unittest.main()
