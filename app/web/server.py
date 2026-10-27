"""Loopback-only HTTP server and JSON interface for TIC."""

from __future__ import annotations

import ipaddress
import json
import mimetypes
import os
import re
import time
import webbrowser
import threading
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlparse
from typing import Any, TYPE_CHECKING

from app.web.jobs import JobManager
from app.web.sources import check_sources, latest_feed_health
from app.core.settings import save_user_overrides

if TYPE_CHECKING:
    from app.cli.actions import MenuActions

MAX_PREVIEW_BYTES = 2 * 1024 * 1024
MAX_PDF_BYTES = 20 * 1024 * 1024
ALLOWED_TEXT_SUFFIXES = {".json", ".md", ".txt", ".csv", ".yaml", ".yml", ".log"}
ASSETS_DIR = Path(__file__).parent / "assets"
ASSET_TYPES = {".svg": "image/svg+xml", ".png": "image/png"}
# Every open page polls /api/status every 10 seconds, so an address quiet for longer has closed TIC.
CLIENT_WINDOW_SECONDS = 30.0


class ConnectedClients:
    """Addresses that have used the web UI recently; the sidebar lists the ones from other devices."""

    def __init__(self, window_seconds: float = CLIENT_WINDOW_SECONDS) -> None:
        self.window_seconds = window_seconds
        self._seen: dict[str, float] = {}
        self._lock = threading.Lock()

    def touch(self, address: str) -> None:
        with self._lock:
            self._seen[address] = time.time()

    def network_devices(self) -> list[dict[str, str]]:
        cutoff = time.time() - self.window_seconds
        with self._lock:
            self._seen = {address: seen for address, seen in self._seen.items() if seen >= cutoff}
            active = sorted(self._seen.items())
        return [
            {"address": address, "last_seen": datetime.fromtimestamp(seen, timezone.utc).isoformat(timespec="seconds")}
            for address, seen in active
            if not _is_loopback(address)
        ]


def create_handler(actions: MenuActions, results_root: Path, config: dict[str, Any], jobs: JobManager):
    # Pipelines write one log per run beside the results folder; see app/pipelines/common.py.
    logs_root = results_root.parent / "logs"
    results_root = results_root.resolve()
    clients = ConnectedClients()

    class Handler(BaseHTTPRequestHandler):
        server_version = "TICLocal/1.0"

        def log_message(self, format: str, *args: Any) -> None:
            return

        def do_GET(self) -> None:
            if not self._check_host():
                return
            clients.touch(self.client_address[0])
            parsed = urlparse(self.path)
            if parsed.path == "/":
                self._send(200, (Path(__file__).parent / "index.html").read_bytes(), "text/html; charset=utf-8")
            elif parsed.path in {"/style.css", "/app.js", "/render.js", "/theme.js"}:
                asset = Path(__file__).parent / parsed.path.lstrip("/")
                self._send(200, asset.read_bytes(), "text/css; charset=utf-8" if asset.suffix == ".css" else "text/javascript; charset=utf-8")
            elif parsed.path.startswith("/assets/"):
                self._serve_asset(unquote(parsed.path[len("/assets/"):]))
            elif parsed.path == "/api/dashboard":
                results_config = config.get("results", {})
                results_base_dir = results_config.get("base_dir", "results") if isinstance(results_config, dict) else "results"
                self._json(200, {"latest": actions.latest_result_folders(), "profile": actions.active_profile_name(), "jobs": jobs.list(), "results_base_dir": str(results_base_dir), "errors": _run_errors(logs_root)})
            elif parsed.path == "/api/config":
                self._json(200, {"active": actions.active_profile_name(), "profiles": actions.available_profiles(), "source_profile": actions.active_source_profile(), "config": _hide_secrets(config)})
            elif parsed.path == "/api/jobs":
                self._json(200, {"jobs": jobs.list()})
            elif parsed.path.startswith("/api/jobs/"):
                job = jobs.get(parsed.path.rsplit("/", 1)[-1])
                self._json(200 if job else 404, job.to_dict() if job else {"error": "Job not found"})
            elif parsed.path == "/api/ip/inbox":
                self._json(200, {"files": [path.name for path in actions.ip_reputation_inbox_files()]})
            elif parsed.path == "/api/results":
                self._json(200, {"tree": _result_tree(results_root)})
            elif parsed.path == "/api/results/runs":
                self._json(200, {"runs": _result_runs(results_root)})
            elif parsed.path == "/api/sources/health":
                self._json(200, {"pipelines": latest_feed_health(results_root)})
            elif parsed.path == "/api/status":
                host, port = self.server.server_address[:2]
                self._json(200, {
                    "address": f"[{host}]:{port}" if ":" in str(host) else f"{host}:{port}",
                    # Always false until the server can bind beyond loopback; see serve().
                    "network_access": not _is_loopback(str(host)),
                    "network_devices": clients.network_devices(),
                })
            elif parsed.path.startswith("/api/file/"):
                self._serve_file(unquote(parsed.path[len("/api/file/"):]))
            else:
                self._json(404, {"error": "Not found"})

        def do_POST(self) -> None:
            nonlocal results_root
            if not self._check_host():
                return
            clients.touch(self.client_address[0])
            if not self._check_post_origin():
                return
            try:
                data = self._read_json()
                path = urlparse(self.path).path
                if path == "/api/collections":
                    category = str(data.get("category", ""))
                    hours = _positive_int(data.get("lookback_hours", 24), 24)
                    methods = {
                        "organizational_awareness": actions.run_organizational_awareness,
                        "articles": actions.run_articles,
                        "geofeed": actions.run_geofeed,
                    }
                    if category != "all" and category not in methods:
                        raise ValueError("Choose a supported collection")
                    total = 3 if category == "all" else 1
                    action = lambda progress: actions.run_collection_job(category, hours, progress)
                    job = jobs.submit(category, action, total=total)
                    self._json(202, job.to_dict())
                elif path == "/api/reports":
                    category = str(data.get("category", ""))
                    if category in {"organizational_awareness", "articles", "geofeed"}:
                        result = actions.generate_category_report(category)
                    elif category == "executive_summary":
                        result = actions.generate_executive_summary(_positive_int(data.get("lookback_days", 7), 7))
                    else:
                        raise ValueError("Choose a supported report")
                    self._json(200, _json_safe(result))
                elif path == "/api/profile":
                    ok, message = actions.switch_profile(str(data.get("name", "")))
                    if ok and config is not actions.config:
                        config.clear()
                        config.update(actions.config)
                    self._json(200 if ok else 400, {"ok": ok, "message": message, "active": actions.active_profile_name()})
                elif path == "/api/config":
                    patch = data.get("config")
                    if not isinstance(patch, dict):
                        raise ValueError("Configuration update must be an object")
                    validated = _validate_config_patch(actions.config, patch)
                    runtime = actions.config.get("runtime", {})
                    config_dir_value = runtime.get("config_dir") if isinstance(runtime, dict) else None
                    if not config_dir_value:
                        raise ValueError("Cannot save configuration: config directory is unavailable")
                    config_dir = Path(str(config_dir_value))
                    if not config_dir.is_dir():
                        raise ValueError("Cannot save configuration: config directory is unavailable")
                    new_results_root = None
                    results_patch = validated.get("results", {})
                    if isinstance(results_patch, dict) and "base_dir" in results_patch:
                        configured_path = Path(str(results_patch["base_dir"]))
                        if configured_path.is_absolute():
                            raise ValueError("Results directory must be relative to the TIC project")
                        project_root = config_dir.parent.resolve()
                        candidate_root = (project_root / configured_path).resolve()
                        if candidate_root == project_root or project_root not in candidate_root.parents:
                            raise ValueError("Results directory must stay inside the TIC project")
                        candidate_root.mkdir(parents=True, exist_ok=True)
                        new_results_root = candidate_root
                    save_user_overrides(config_dir, validated)
                    _merge_in_place(actions.config, validated)
                    if new_results_root is not None:
                        actions.repository.results_root = new_results_root
                        results_root = new_results_root
                    if config is not actions.config:
                        config.clear()
                        config.update(actions.config)
                    actions.reporting.config = actions.config
                    self._json(200, {"ok": True, "config": _hide_secrets(actions.config)})
                elif path == "/api/ip/lookup":
                    self._json(200, _json_safe(actions.lookup_ip_reputation(str(data.get("address", "")))))
                elif path == "/api/ip/scan":
                    selected = data.get("files")
                    if not isinstance(selected, list) or not all(isinstance(item, str) for item in selected):
                        raise ValueError("Select one or more inbox files")
                    self._json(200, _json_safe(actions.scan_ip_reputation_inbox(set(selected))))
                elif path == "/api/system/check":
                    self._json(200, {"result": actions.test_connections()})
                elif path == "/api/sources/check":
                    self._json(200, {"sources": check_sources(config)})
                else:
                    self._json(404, {"error": "Not found"})
            except (ValueError, TypeError) as exc:
                self._json(400, {"error": str(exc)})
            except OSError as exc:
                self._json(500, {"error": str(exc)})
            except Exception as exc:
                self._json(500, {"error": str(exc)})

        def _read_json(self) -> dict[str, Any]:
            content_type = self.headers.get("Content-Type", "").split(";", 1)[0].strip().lower()
            if content_type != "application/json":
                raise ValueError("POST requests must use application/json")
            length = int(self.headers.get("Content-Length", "0"))
            if length < 0 or length > 1024 * 1024:
                raise ValueError("Request body is too large")
            payload = json.loads(self.rfile.read(length) or b"{}")
            if not isinstance(payload, dict):
                raise ValueError("Expected a JSON object")
            return payload

        def _check_post_origin(self) -> bool:
            """Allow browser POSTs only from this local UI origin."""
            origin = self.headers.get("Origin")
            referer = self.headers.get("Referer")
            source = origin if origin is not None else referer
            if not source:
                self._json(403, {"error": "POST requests must come from the TIC web UI"})
                return False

            try:
                parsed = urlparse(source)
                request_host = self.headers.get("Host", "").strip()
                request_url = urlparse(f"http://{request_host}")
                source_port = parsed.port if parsed.port is not None else 80
                request_port = request_url.port if request_url.port is not None else self.server.server_port
                same_origin = (
                    parsed.scheme.lower() == "http"
                    and parsed.hostname is not None
                    and parsed.username is None
                    and parsed.password is None
                    and (origin is None or (not parsed.path and not parsed.params and not parsed.query and not parsed.fragment))
                    and parsed.hostname.lower() == request_url.hostname.lower()
                    and source_port == request_port
                )
            except (ValueError, AttributeError):
                same_origin = False

            if not same_origin:
                self._json(403, {"error": "Cross-site POST requests are not allowed"})
                return False
            return True

        def _check_host(self) -> bool:
            host = self.headers.get("Host", "").strip().lower()
            hostname = host.rsplit(":", 1)[0].strip("[]") if ":" in host else host
            if hostname not in {"127.0.0.1", "localhost", "::1"}:
                self._json(403, {"error": "TIC accepts requests only for its local host"})
                return False
            return True

        def _serve_file(self, relative: str) -> None:
            if not relative or "\\" in relative:
                self._json(400, {"error": "Invalid result path"})
                return
            candidate = (results_root / relative).resolve()
            if candidate != results_root and results_root not in candidate.parents:
                self._json(403, {"error": "Path is outside results"})
                return
            if not candidate.is_file():
                self._json(404, {"error": "File not found"})
                return
            size = candidate.stat().st_size
            suffix = candidate.suffix.lower()
            if suffix == ".pdf":
                limit, content_type = MAX_PDF_BYTES, "application/pdf"
            elif suffix in ALLOWED_TEXT_SUFFIXES:
                limit, content_type = MAX_PREVIEW_BYTES, mimetypes.guess_type(candidate.name)[0] or "text/plain"
            else:
                self._json(415, {"error": "This file type cannot be previewed"})
                return
            if size > limit:
                self._json(413, {"error": "File exceeds the preview size limit"})
                return
            self._send(200, candidate.read_bytes(), content_type + ("; charset=utf-8" if content_type.startswith("text/") or "json" in content_type else ""))

        def _serve_asset(self, name: str) -> None:
            # Flat directory of bundled UI images; names never contain separators.
            asset = ASSETS_DIR / name
            if "/" in name or "\\" in name or asset.suffix.lower() not in ASSET_TYPES or not asset.is_file():
                self._json(404, {"error": "Not found"})
                return
            self._send(200, asset.read_bytes(), ASSET_TYPES[asset.suffix.lower()])

        def _json(self, status: int, payload: Any) -> None:
            self._send(status, json.dumps(payload, default=str).encode(), "application/json; charset=utf-8")

        def _send(self, status: int, body: bytes, content_type: str) -> None:
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Content-Security-Policy", "default-src 'self'; frame-src 'self'; style-src 'self'; script-src 'self'")
            self.end_headers()
            self.wfile.write(body)

    return Handler


def serve(actions: MenuActions, results_root: Path, config: dict[str, Any], host: str = "127.0.0.1", port: int = 8765) -> None:
    """Start TIC's local browser UI and print its address."""
    if host not in {"127.0.0.1", "localhost", "::1"}:
        raise ValueError("TIC web UI may only bind to loopback")
    jobs = JobManager()
    server = ThreadingHTTPServer((host, port), create_handler(actions, results_root, config, jobs))
    # Wait for in-flight HTTP actions during close so none outlive the CLI's return.
    server.daemon_threads = False
    url = f"http://{host}:{server.server_port}/"
    print(f"TIC web UI: {url} (press Ctrl+C to stop)")
    server_thread = threading.Thread(
        target=server.serve_forever,
        kwargs={"poll_interval": 0.25},
        name="tic-web-server",
        daemon=True,
    )
    server_thread.start()
    try:
        webbrowser.open(url)
        server_thread.join()
    except KeyboardInterrupt:
        print("\nStopping TIC web UI.")
    finally:
        server.shutdown()
        server.server_close()
        jobs.shutdown()


def _is_loopback(host: str) -> bool:
    if host == "localhost":
        return True
    try:
        return ipaddress.ip_address(host.split("%", 1)[0]).is_loopback
    except ValueError:
        return False


def _positive_int(value: Any, default: int) -> int:
    try:
        result = int(value)
        return result if result > 0 else default
    except (TypeError, ValueError):
        return default


def _json_safe(value: Any) -> Any:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _json_safe(item) for key, item in vars(value).items()}
    if isinstance(value, dict):
        return {str(key): _json_safe(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_json_safe(item) for item in value]
    if isinstance(value, Path):
        return str(value)
    if isinstance(value, (str, int, float, bool)) or value is None:
        return value
    if hasattr(value, "__dict__"):
        return _json_safe(vars(value))
    return str(value)


def _hide_secrets(value: Any) -> Any:
    if isinstance(value, dict):
        return {key: ("[redacted]" if _is_secret_config_key(key) else _hide_secrets(item)) for key, item in value.items()}
    if isinstance(value, list):
        return [_hide_secrets(item) for item in value]
    return value


_READ_ONLY_CONFIG_KEYS = {"runtime", "sources_runtime", "source_profile"}
def _is_secret_config_key(key: Any) -> bool:
    normalized = "".join(char for char in str(key).lower() if char.isalnum())
    return any(fragment in normalized for fragment in ("apikey", "token", "password", "secret", "credential", "username"))


def _validate_config_patch(current: dict[str, Any], patch: dict[str, Any], prefix: str = "") -> dict[str, Any]:
    """Accept only existing, non-secret config keys and values of their current type."""
    validated: dict[str, Any] = {}
    for key, value in patch.items():
        name = str(key)
        path = f"{prefix}.{name}" if prefix else name
        if path == "profiles.default":
            raise ValueError("Choose a profile with the profile selector")
        if name in _READ_ONLY_CONFIG_KEYS or _is_secret_config_key(name):
            raise ValueError(f"Configuration field is read-only: {path}")
        if name not in current:
            raise ValueError(f"Unknown configuration field: {path}")
        existing = current[name]
        if isinstance(existing, dict):
            if not isinstance(value, dict):
                raise ValueError(f"Configuration field must be an object: {path}")
            validated[name] = _validate_config_patch(existing, value, path)
        elif isinstance(existing, bool):
            if not isinstance(value, bool):
                raise ValueError(f"Configuration field must be a boolean: {path}")
            validated[name] = value
        elif isinstance(existing, int) and not isinstance(existing, bool):
            if not isinstance(value, int) or isinstance(value, bool):
                raise ValueError(f"Configuration field must be an integer: {path}")
            validated[name] = value
        elif isinstance(existing, float):
            if not isinstance(value, (float, int)) or isinstance(value, bool):
                raise ValueError(f"Configuration field must be numeric: {path}")
            validated[name] = float(value)
        elif isinstance(existing, str):
            if not isinstance(value, str):
                raise ValueError(f"Configuration field must be text: {path}")
            validated[name] = value
        elif isinstance(existing, list):
            if not isinstance(value, list):
                raise ValueError(f"Configuration field must be a list: {path}")
            if _contains_secret_config(existing):
                raise ValueError(f"Configuration field contains read-only sensitive values: {path}")
            if existing:
                for index, item in enumerate(value):
                    _validate_config_value(existing[0], item, f"{path}[{index}]")
            validated[name] = value
        elif existing is None:
            validated[name] = value
        else:
            raise ValueError(f"Configuration field cannot be edited: {path}")
    return validated


def _validate_config_value(expected: Any, value: Any, path: str) -> None:
    """Ensure JSON list entries retain the existing configuration value shape."""
    if isinstance(expected, bool):
        valid = isinstance(value, bool)
    elif isinstance(expected, int):
        valid = isinstance(value, int) and not isinstance(value, bool)
    elif isinstance(expected, float):
        valid = isinstance(value, (float, int)) and not isinstance(value, bool)
    elif isinstance(expected, str):
        valid = isinstance(value, str)
    elif isinstance(expected, list):
        valid = isinstance(value, list)
        if valid and expected:
            for index, item in enumerate(value):
                _validate_config_value(expected[0], item, f"{path}[{index}]")
    elif isinstance(expected, dict):
        valid = (
            isinstance(value, dict)
            and value.keys() == expected.keys()
            and not any(_is_secret_config_key(key) for key in expected)
        )
        if valid:
            for key, item in value.items():
                _validate_config_value(expected[key], item, f"{path}.{key}")
    else:
        valid = value is None
    if not valid:
        raise ValueError(f"Configuration value has an invalid type: {path}")


def _contains_secret_config(value: Any) -> bool:
    if isinstance(value, dict):
        return any(_is_secret_config_key(key) or _contains_secret_config(item) for key, item in value.items())
    if isinstance(value, list):
        return any(_contains_secret_config(item) for item in value)
    return False


def _merge_in_place(target: dict[str, Any], patch: dict[str, Any]) -> None:
    for key, value in patch.items():
        if isinstance(value, dict) and isinstance(target.get(key), dict):
            _merge_in_place(target[key], value)
        else:
            target[key] = value


def _result_tree(root: Path) -> list[dict[str, Any]]:
    if not root.exists():
        return []
    # os.scandir reports type and size with the listing; per-path Path checks cost several stat calls each.
    nodes: list[tuple[list[str], dict[str, Any]]] = []
    pending: list[tuple[str, tuple[str, ...]]] = [(str(root), ())]
    while pending:
        folder, parts = pending.pop()
        try:
            with os.scandir(folder) as listing:
                entries = list(listing)
        except OSError:
            continue
        for entry in entries:
            try:
                if entry.is_symlink():
                    continue
                relative = (*parts, entry.name)
                if entry.is_dir():
                    nodes.append((_sort_parts(relative), {"path": "/".join(relative), "type": "directory"}))
                    pending.append((entry.path, relative))
                elif entry.is_file():
                    nodes.append((_sort_parts(relative), {"path": "/".join(relative), "type": "file", "size": entry.stat().st_size}))
            except OSError:
                continue
    nodes.sort(key=lambda node: node[0])
    return [node for _, node in nodes[:5000]]


def _sort_parts(parts: tuple[str, ...]) -> list[str]:
    """Sort key matching how Path objects order (case-insensitively on Windows)."""
    return [os.path.normcase(part) for part in parts]


_RUN_DATE = re.compile(r"\d{8}")
_RUN_TIME = re.compile(r"\d{6}")


def _result_runs(root: Path) -> list[dict[str, Any]]:
    """List run folders laid out as <category>/<YYYYMMDD>/<HHMMSS>/, newest first."""
    runs: list[dict[str, Any]] = []
    if not root.is_dir():
        return runs
    for category in _subfolders(str(root)):
        for day in _subfolders(category.path):
            if not _RUN_DATE.fullmatch(day.name):
                continue
            for run in _subfolders(day.path):
                if not _RUN_TIME.fullmatch(run.name):
                    continue
                path = f"{category.name}/{day.name}/{run.name}"
                try:
                    with os.scandir(run.path) as listing:
                        files = [
                            {"name": item.name, "path": f"{path}/{item.name}", "size": item.stat().st_size}
                            for item in sorted(listing, key=lambda item: os.path.normcase(item.name))
                            if item.is_file(follow_symlinks=False)
                        ]
                except OSError:
                    continue
                runs.append({"category": category.name, "date": day.name, "time": run.name, "path": path, "files": files})
    runs.sort(key=lambda item: (item["date"], item["time"], item["category"]), reverse=True)
    return runs


def _subfolders(folder: str) -> list[os.DirEntry[str]]:
    """Real (non-symlink) directories directly inside folder."""
    with os.scandir(folder) as listing:
        return [entry for entry in listing if entry.is_dir(follow_symlinks=False)]


_LOG_NAME = re.compile(r"(?P<category>.+)_(?P<time>\d{6})\.log")
_LOG_ERROR = re.compile(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2} \| (?:ERROR|CRITICAL) \| ")


def _run_errors(logs_root: Path, days: int = 60) -> list[dict[str, Any]]:
    """Count ERROR and CRITICAL entries in run logs laid out as <YYYYMMDD>/<category>_<HHMMSS>.log, newest first.

    Only the last `days` days are read: the dashboard compares 30 days with the 30 before them.
    """
    errors: list[dict[str, Any]] = []
    if not logs_root.is_dir():
        return errors
    oldest = (datetime.now() - timedelta(days=days)).strftime("%Y%m%d")
    for day in logs_root.iterdir():
        if day.is_symlink() or not day.is_dir() or not _RUN_DATE.fullmatch(day.name) or day.name < oldest:
            continue
        for log in day.iterdir():
            match = _LOG_NAME.fullmatch(log.name)
            if not match or log.is_symlink() or not log.is_file():
                continue
            try:
                with log.open(encoding="utf-8", errors="replace") as handle:
                    count = sum(1 for line in handle if _LOG_ERROR.match(line))
            except OSError:
                continue
            if count:
                errors.append({"category": match["category"], "date": day.name, "time": match["time"], "errors": count})
    errors.sort(key=lambda item: (item["date"], item["time"], item["category"]), reverse=True)
    return errors
