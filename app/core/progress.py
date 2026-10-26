"""Terminal progress helpers with legacy-style animated loading bars."""

from __future__ import annotations

import itertools
import shutil
import signal
import sys
import threading
import time
from contextlib import contextmanager
from typing import Any, Callable, Iterator


ProgressListener = Callable[[dict[str, Any]], None]

TERMINAL_WIDTH_DEFAULT = 80
PROGRESS_MIN_LEN = 10
PROGRESS_MAX_LEN = 60
INLINE_CLEAR = "\x1b[K"
DEFAULT_ANIMATE_DELAY = 0.05
DEFAULT_LIVE_DELAY = 0.08

_listeners: list[ProgressListener] = []
_listeners_lock = threading.Lock()


@contextmanager
def progress_listener(callback: ProgressListener) -> Iterator[None]:
    """Forward every progress_bar update to callback while the context is active."""
    with _listeners_lock:
        _listeners.append(callback)
    try:
        yield
    finally:
        with _listeners_lock:
            _listeners.remove(callback)


def _notify_listeners(event: dict[str, Any]) -> None:
    """Deliver a progress event; listener failures must never break a pipeline."""
    with _listeners_lock:
        listeners = list(_listeners)
    for callback in listeners:
        try:
            callback(event)
        except Exception:
            pass


def _terminal_width(default: int = TERMINAL_WIDTH_DEFAULT) -> int:
    """Return safe terminal width with fallback."""
    try:
        cols = shutil.get_terminal_size().columns
        return cols if cols and cols > 20 else default
    except (AttributeError, OSError, ValueError):
        return default


def progress_bar(
    current: int,
    total: int,
    *,
    prefix: str = "",
    length: int | None = None,
    fill: str = "#",
    status: str | None = None,
    item: str | None = None,
    force: bool = False,
) -> None:
    """Render a single progress-bar frame in-place.

    ``item`` names the record currently being processed (CVE ID, article title);
    it is forwarded to progress listeners and not drawn in the terminal.
    """
    if _listeners:
        _notify_listeners({"prefix": prefix, "current": current, "total": total, "status": status or "", "item": item})
    _ensure_resize_handler()
    width = _terminal_width(TERMINAL_WIDTH_DEFAULT)
    if length is None:
        length = max(PROGRESS_MIN_LEN, min(PROGRESS_MAX_LEN, width - 30))

    total_val = int(total) if total and total > 0 else 0
    if total_val <= 0:
        ratio = 1.0
    else:
        ratio = max(0.0, min(1.0, float(current) / float(total_val)))

    percent = ratio * 100.0
    out_no_cr = _fit_progress_line(
        prefix=prefix,
        status=status,
        width=width,
        percent=percent,
        ratio=ratio,
        requested_len=length,
        fill=fill,
    )

    stream = sys.stderr if getattr(sys, "stderr", None) else sys.stdout
    lock = getattr(progress_bar, "_lock", None)
    if lock is None:
        lock = threading.Lock()
        progress_bar._lock = lock  # type: ignore[attr-defined]

    with lock:
        _set_last_progress_state(
            current=current,
            total=total,
            prefix=prefix,
            length=length,
            fill=fill,
            status=status,
            complete=ratio >= 1.0,
        )
        last_str = getattr(progress_bar, "_last_str", None)
        if (not force) and last_str == out_no_cr:
            return
        stream.write("\r" + out_no_cr + INLINE_CLEAR)
        stream.flush()
        progress_bar._last_str = out_no_cr  # type: ignore[attr-defined]

        if ratio >= 1.0:
            stream.write("\n")
            stream.flush()
            progress_bar._last_str = ""  # type: ignore[attr-defined]
            progress_bar._last_state = None  # type: ignore[attr-defined]


def _fit_progress_line(
    *,
    prefix: str,
    status: str | None,
    width: int,
    percent: float,
    ratio: float,
    requested_len: int,
    fill: str,
) -> str:
    """Build a progress line that fits within terminal width."""
    safe_width = max(20, width)
    prefix_text = prefix
    status_text = status or ""
    bar_len = max(4, requested_len)

    for _ in range(4):
        bar = _build_bar(ratio, bar_len, fill)
        base = f"{prefix_text} [{bar}] {percent:3.0f}%"
        line = f"{base} {status_text}".rstrip() if status_text else base
        if len(line) <= safe_width:
            return line

        # First trim status since it's the noisiest segment.
        if status_text:
            budget = safe_width - len(base) - 1
            if budget <= 0:
                status_text = ""
            else:
                status_text = _truncate_text(status_text, budget)
            continue

        # Then reduce bar length.
        non_bar = len(prefix_text) + len(" [] ") + 4
        max_bar = max(4, safe_width - non_bar)
        if max_bar < bar_len:
            bar_len = max_bar
            continue

        # Finally trim prefix.
        budget = safe_width - (len(f"[{_build_bar(ratio, bar_len, fill)}] {percent:3.0f}%") + 1)
        prefix_text = _truncate_text(prefix_text, max(3, budget))

    fallback = f"{percent:3.0f}%"
    if status_text:
        fallback = f"{fallback} {_truncate_text(status_text, max(5, safe_width - len(fallback) - 1))}"
    return _truncate_text(fallback, safe_width)


def _build_bar(ratio: float, length: int, fill: str) -> str:
    """Build bar segment for a ratio and length."""
    filled = max(0, min(length, int(round(length * ratio))))
    return fill * filled + "-" * (length - filled)


def _truncate_text(text: str, max_len: int) -> str:
    """Truncate text with ellipsis when it exceeds max_len."""
    if max_len <= 0:
        return ""
    if len(text) <= max_len:
        return text
    if max_len <= 3:
        return text[:max_len]
    return text[: max_len - 3] + "..."


def _set_last_progress_state(
    *,
    current: int,
    total: int,
    prefix: str,
    length: int,
    fill: str,
    status: str | None,
    complete: bool,
) -> None:
    """Persist last rendered progress parameters for resize-triggered redraw."""
    progress_bar._last_state = {  # type: ignore[attr-defined]
        "current": current,
        "total": total,
        "prefix": prefix,
        "length": length,
        "fill": fill,
        "status": status,
        "complete": complete,
    }


def _ensure_resize_handler() -> None:
    """Install SIGWINCH handler once so progress line redraws on terminal resize."""
    if getattr(progress_bar, "_resize_handler_set", False):  # type: ignore[attr-defined]
        return
    if not hasattr(signal, "SIGWINCH"):
        progress_bar._resize_handler_set = True  # type: ignore[attr-defined]
        return
    try:
        signal.signal(signal.SIGWINCH, _handle_resize)
    except (ValueError, OSError):
        # ValueError when called outside main thread; safe to ignore.
        pass
    progress_bar._resize_handler_set = True  # type: ignore[attr-defined]


def _handle_resize(_signum: int, _frame) -> None:
    """Force redraw of active progress line after terminal width changes."""
    state = getattr(progress_bar, "_last_state", None)
    if not isinstance(state, dict):
        return
    if bool(state.get("complete")):
        return
    progress_bar(
        int(state.get("current", 0)),
        int(state.get("total", 0)),
        prefix=str(state.get("prefix", "")),
        length=int(state.get("length", 10)),
        fill=str(state.get("fill", "#")),
        status=str(state.get("status", "")) if state.get("status") is not None else None,
        force=True,
    )


def animate_progress(prefix: str, steps: int = 20, delay: float = DEFAULT_ANIMATE_DELAY) -> None:
    """Render a short finite animated progress run."""
    for i in range(steps + 1):
        progress_bar(i, steps, prefix=prefix)
        time.sleep(delay)


def start_live_progress(prefix: str, total: int, shared: dict, delay: float = DEFAULT_LIVE_DELAY):
    """Start background live progress updates using shared current/status values."""
    stop_event = threading.Event()

    def _runner() -> None:
        while not stop_event.is_set():
            current = int(shared.get("current", 0) or 0)
            status = shared.get("status")
            progress_bar(current, total, prefix=prefix, status=status)
            time.sleep(delay)

        final = min(int(shared.get("current", 0) or 0), total if total > 0 else 1)
        progress_bar(final if total > 0 else 1, total if total > 0 else 1, prefix=prefix, status=shared.get("status"))

    thread = threading.Thread(target=_runner, daemon=True)
    thread.start()
    return stop_event, thread


def stop_live_progress(stop_event: threading.Event, thread: threading.Thread, wait: bool = True) -> None:
    """Stop a background live progress thread."""
    stop_event.set()
    if wait:
        thread.join(timeout=2.0)


@contextmanager
def stage(message: str) -> Iterator[None]:
    """Display stage markers without animated bar overlap."""
    print(f"\n[>] {message}")
    try:
        yield
    except Exception:
        print(f"[x] {message}")
        raise
    else:
        print(f"[✓] {message}")


@contextmanager
def spinner(message: str, enabled: bool = True) -> Iterator[None]:
    """Render lightweight spinner for longer operations."""
    if not enabled:
        yield
        return

    stop_event = threading.Event()

    def _run() -> None:
        for symbol in itertools.cycle("|/-\\"):
            if stop_event.is_set():
                break
            sys.stdout.write(f"\r[{symbol}] {message}")
            sys.stdout.flush()
            time.sleep(DEFAULT_LIVE_DELAY)

    thread = threading.Thread(target=_run, daemon=True)
    thread.start()
    try:
        yield
    finally:
        stop_event.set()
        thread.join(timeout=0.5)
        sys.stdout.write(f"\r[✓] {message}\n")
        sys.stdout.flush()
