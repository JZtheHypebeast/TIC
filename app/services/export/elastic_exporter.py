"""Elastic export service with optional bulk delivery and retry."""

from __future__ import annotations

import hashlib
import json
import time
from typing import Any
from urllib.request import Request, urlopen


def export_to_elastic(
    *,
    payload: dict[str, Any],
    endpoint: str,
    index_name: str,
    enabled: bool,
    api_key: str | None = None,
    username: str | None = None,
    password: str | None = None,
    dry_run: bool = True,
    timeout_seconds: int = 15,
    max_retries: int = 3,
    retry_backoff_seconds: float = 0.5,
    batch_size: int = 100,
) -> dict[str, Any]:
    """Send payload items to Elasticsearch bulk API when enabled."""
    items = payload.get("items", [])
    if not isinstance(items, list):
        items = []

    if not enabled:
        return {
            "status": "skipped",
            "index": index_name,
            "reason": "Elastic export disabled",
            "records": len(items),
        }

    if dry_run:
        return {
            "status": "dry_run",
            "index": index_name,
            "records": len(items),
            "endpoint": endpoint,
        }

    if batch_size <= 0:
        batch_size = 100
    headers = {"Content-Type": "application/x-ndjson"}

    if api_key:
        headers["Authorization"] = f"ApiKey {api_key}"
    elif username and password:
        token = _basic_auth_token(username, password)
        headers["Authorization"] = f"Basic {token}"

    total_errors = 0
    sent_records = 0
    batch_failures = 0
    last_error = ""
    for chunk in _chunked(items, batch_size):
        bulk_body = _format_bulk_payload(chunk, index_name)
        chunk_sent, chunk_errors, chunk_error_text = _send_bulk_with_retry(
            endpoint=endpoint,
            headers=headers,
            bulk_body=bulk_body,
            timeout_seconds=timeout_seconds,
            max_retries=max_retries,
            retry_backoff_seconds=retry_backoff_seconds,
        )
        sent_records += chunk_sent
        total_errors += chunk_errors
        if chunk_error_text:
            batch_failures += 1
            last_error = chunk_error_text

    if batch_failures == 0 and total_errors == 0:
        status = "ok"
    elif sent_records > 0:
        status = "partial_error"
    else:
        status = "failed"

    return {
        "status": status,
        "index": index_name,
        "records": len(items),
        "sent_records": sent_records,
        "error_count": total_errors,
        "batch_failures": batch_failures,
        "error": last_error or None,
    }


def export_to_elastic_stub(index_name: str, payload: dict[str, Any]) -> dict[str, Any]:
    """Backward-compatible stub wrapper for legacy call sites."""
    items = payload.get("items", [])
    return {
        "status": "skipped",
        "index": index_name,
        "reason": "Use export_to_elastic() for live delivery",
        "records": len(items) if isinstance(items, list) else 0,
    }


def _format_bulk_payload(docs: list[dict[str, Any]], index: str) -> str:
    """Create NDJSON bulk payload with deterministic document IDs."""
    lines: list[str] = []
    for doc in docs:
        doc_id = _make_id(doc)
        lines.append(json.dumps({"index": {"_index": index, "_id": doc_id}}, ensure_ascii=False))
        lines.append(json.dumps(doc, ensure_ascii=False))
    return "\n".join(lines) + "\n"


def _make_id(doc: dict[str, Any]) -> str:
    """Generate deterministic ID from stable fields."""
    raw = json.dumps(doc, sort_keys=True, ensure_ascii=False)
    return hashlib.sha1(raw.encode("utf-8", errors="ignore")).hexdigest()


def _basic_auth_token(username: str, password: str) -> str:
    """Build HTTP basic token string."""
    import base64

    data = f"{username}:{password}".encode("utf-8")
    return base64.b64encode(data).decode("ascii")


def _chunked(items: list[dict[str, Any]], size: int) -> list[list[dict[str, Any]]]:
    """Split records into fixed-size chunks."""
    return [items[idx : idx + size] for idx in range(0, len(items), size)]


def _send_bulk_with_retry(
    *,
    endpoint: str,
    headers: dict[str, str],
    bulk_body: str,
    timeout_seconds: int,
    max_retries: int,
    retry_backoff_seconds: float,
) -> tuple[int, int, str | None]:
    """Send one bulk payload with retries and parse per-item errors."""
    last_error = None
    for attempt in range(1, max_retries + 1):
        try:
            request = Request(
                f"{endpoint.rstrip('/')}/_bulk",
                data=bulk_body.encode("utf-8"),
                headers=headers,
                method="POST",
            )
            with urlopen(request, timeout=timeout_seconds) as response:
                text = response.read().decode("utf-8", errors="replace")
            parsed = json.loads(text)
            if not isinstance(parsed, dict):
                return 0, 0, "invalid_response"
            items = parsed.get("items", [])
            if not isinstance(items, list):
                items = []
            item_errors = 0
            item_sent = 0
            for item in items:
                if not isinstance(item, dict):
                    continue
                action_data = next(iter(item.values()), None)
                if not isinstance(action_data, dict):
                    continue
                status = int(action_data.get("status", 0))
                if 200 <= status < 300:
                    item_sent += 1
                else:
                    item_errors += 1
            return item_sent, item_errors, None
        except Exception as exc:
            last_error = str(exc)
            if attempt < max_retries:
                time.sleep(retry_backoff_seconds * attempt)
    return 0, 0, last_error or "unknown"
