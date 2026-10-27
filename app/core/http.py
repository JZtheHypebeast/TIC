"""Shared stdlib HTTP helpers used by every collector.

Windows installs trusted root certificates on demand: the first time its own TLS stack (Edge,
curl, PowerShell) meets a root from Microsoft's root program, it downloads and installs it. Python
only reads the roots already on disk, so a feed signed by a not-yet-installed root fails
verification until something else happens to fetch it. `open_url` recovers from that once per host
by asking Windows to build the server's certificate chain (which performs that same download) and
then retrying with Python's normal verification. Trust decisions stay with Windows; nothing is
bypassed.
"""

from __future__ import annotations

import socket
import ssl
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from typing import Any, Callable, Iterable, Iterator, TypeVar
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse, urlunparse
from urllib.request import Request, urlopen

_recovered_hosts: set[str] = set()
_recovery_lock = threading.Lock()

T = TypeVar("T")
R = TypeVar("R")
# Concurrent requests per batch of independent fetches (feeds, article pages, CVE records).
FETCH_WORKERS = 8


def map_concurrently(fn: Callable[[T], R], items: Iterable[T], *, workers: int = FETCH_WORKERS) -> Iterator[R]:
    """Yield fn(item) for each item in input order while up to `workers` calls run at once.

    Network waits overlap; callers still consume results one by one, in the original order. Leaving the
    loop early (break, exception, closing the generator) cancels the calls that have not started.
    """
    items = list(items)
    if workers <= 1 or len(items) <= 1:
        for item in items:
            yield fn(item)
        return
    pool = ThreadPoolExecutor(max_workers=min(workers, len(items)), thread_name_prefix="tic-fetch")
    try:
        for future in [pool.submit(fn, item) for item in items]:
            yield future.result()
    finally:
        pool.shutdown(wait=True, cancel_futures=True)


def open_url(request: Request | str, timeout: float = 20) -> Any:
    """`urlopen` that recovers once per host from a Windows root certificate not yet installed."""
    try:
        return urlopen(request, timeout=timeout)
    except URLError as exc:
        if not _is_certificate_failure(exc) or not _recover_windows_trust(request, timeout):
            raise
        return urlopen(request, timeout=timeout)


def fetch_text(url: str, *, user_agent: str, timeout: float = 20, headers: dict[str, str] | None = None) -> tuple[str, str | None]:
    """Fetch a URL as text. Returns (body, None) or ("", short human-readable error)."""
    request = Request(url, headers={"User-Agent": user_agent, **(headers or {})})
    try:
        with open_url(request, timeout=timeout) as response:
            return response.read().decode("utf-8", errors="replace"), None
    except (URLError, OSError, ValueError) as exc:
        return "", describe_error(exc)


def fetch_feed(url: str, *, user_agent: str, timeout: float = 20) -> tuple[str, dict[str, Any]]:
    """Fetch a feed and return (body, health record). Callers fill in `entries` after parsing."""
    started = time.monotonic()
    body, error = fetch_text(url, user_agent=user_agent, timeout=timeout)
    return body, {"url": url, "ok": error is None, "error": error, "entries": 0, "seconds": round(time.monotonic() - started, 1)}


def finish_feed_health(health: dict[str, Any], body: str, entries: int) -> dict[str, Any]:
    """Record the parsed entry count; a body that parses to nothing is reported as broken."""
    health["entries"] = entries
    if health["ok"] and body and entries == 0 and "<item" not in body and "<entry" not in body:
        health["ok"] = False
        health["error"] = "not a valid RSS/Atom feed"
    return health


def reachable_loopback_url(url: str) -> str:
    """Rewrite a `localhost` URL to the loopback address that is actually listening.

    `localhost` resolves to ::1 first. When a server listens on 127.0.0.1 only (Ollama's default),
    Windows takes about two seconds to give up on ::1 before falling back, and urllib pays that on
    every request. Other hosts, and servers that are not running, keep the URL unchanged.
    """
    parsed = urlparse(url)
    if (parsed.hostname or "").lower() != "localhost" or "@" in parsed.netloc:
        return url
    port = parsed.port or (443 if parsed.scheme == "https" else 80)
    for address, literal in (("127.0.0.1", "127.0.0.1"), ("::1", "[::1]")):
        try:
            with socket.create_connection((address, port), timeout=0.5):
                pass
        except OSError:
            continue
        netloc = f"{literal}:{parsed.port}" if parsed.port else literal
        return urlunparse(parsed._replace(netloc=netloc))
    return url


def describe_error(exc: BaseException) -> str:
    """Short, user-facing description of a network failure."""
    if isinstance(exc, HTTPError):
        return f"HTTP {exc.code}"
    reason = getattr(exc, "reason", exc)
    if isinstance(reason, ssl.SSLCertVerificationError):
        detail = getattr(reason, "verify_message", "") or getattr(reason, "strerror", "") or "verification failed"
        return f"TLS certificate not trusted ({detail})"
    if isinstance(reason, (socket.timeout, TimeoutError)):
        return "timed out"
    if isinstance(reason, socket.gaierror):
        return "DNS lookup failed"
    if isinstance(reason, ConnectionRefusedError):
        return "connection refused"
    return str(reason)[:160] or type(exc).__name__


def _is_certificate_failure(exc: URLError) -> bool:
    return isinstance(getattr(exc, "reason", None), ssl.SSLCertVerificationError)


def _recover_windows_trust(request: Request | str, timeout: float) -> bool:
    """Let Windows fetch the missing root for this host. Returns True when a retry is worthwhile."""
    if sys.platform != "win32":
        return False
    url = request.full_url if isinstance(request, Request) else request
    parsed = urlparse(url)
    host = parsed.hostname or ""
    if not host:
        return False
    with _recovery_lock:
        if host in _recovered_hosts:
            return False
        _recovered_hosts.add(host)
    try:
        chain = _server_chain(host, parsed.port or 443, timeout)
        return bool(chain) and _windows_build_chain(chain)
    except (OSError, ValueError, AttributeError):
        return False


def _server_chain(host: str, port: int, timeout: float) -> list[bytes]:
    """DER certificates the server presents, read without verifying them."""
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE
    with socket.create_connection((host, port), timeout=timeout) as raw, context.wrap_socket(raw, server_hostname=host) as tls:
        if hasattr(tls, "get_unverified_chain"):  # Python 3.13+
            return [cert if isinstance(cert, bytes) else cert.public_bytes() for cert in tls.get_unverified_chain()]
        leaf = tls.getpeercert(binary_form=True)
        return [leaf] if leaf else []


def _windows_build_chain(chain: list[bytes]) -> bool:
    """Build the chain with CryptoAPI, which installs a missing trusted root as a side effect."""
    import ctypes
    from ctypes import wintypes

    class CERT_ENHKEY_USAGE(ctypes.Structure):
        _fields_ = [("cUsageIdentifier", wintypes.DWORD), ("rgpszUsageIdentifier", ctypes.c_void_p)]

    class CERT_USAGE_MATCH(ctypes.Structure):
        _fields_ = [("dwType", wintypes.DWORD), ("Usage", CERT_ENHKEY_USAGE)]

    class CERT_CHAIN_PARA(ctypes.Structure):
        _fields_ = [("cbSize", wintypes.DWORD), ("RequestedUsage", CERT_USAGE_MATCH)]

    encoding = 0x1 | 0x10000  # X509_ASN_ENCODING | PKCS_7_ASN_ENCODING
    crypt32 = ctypes.WinDLL("crypt32", use_last_error=True)
    crypt32.CertCreateCertificateContext.restype = ctypes.c_void_p
    crypt32.CertCreateCertificateContext.argtypes = [wintypes.DWORD, ctypes.c_char_p, wintypes.DWORD]
    crypt32.CertOpenStore.restype = ctypes.c_void_p
    crypt32.CertOpenStore.argtypes = [ctypes.c_void_p, wintypes.DWORD, ctypes.c_void_p, wintypes.DWORD, ctypes.c_void_p]
    crypt32.CertAddEncodedCertificateToStore.argtypes = [ctypes.c_void_p, wintypes.DWORD, ctypes.c_char_p, wintypes.DWORD, wintypes.DWORD, ctypes.c_void_p]
    crypt32.CertGetCertificateChain.argtypes = [
        ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p,
        ctypes.POINTER(CERT_CHAIN_PARA), wintypes.DWORD, ctypes.c_void_p, ctypes.POINTER(ctypes.c_void_p),
    ]
    crypt32.CertFreeCertificateChain.argtypes = [ctypes.c_void_p]
    crypt32.CertFreeCertificateContext.argtypes = [ctypes.c_void_p]
    crypt32.CertCloseStore.argtypes = [ctypes.c_void_p, wintypes.DWORD]

    leaf = crypt32.CertCreateCertificateContext(encoding, chain[0], len(chain[0]))
    if not leaf:
        return False
    # Intermediates the server sent go into a temporary store so Windows can link the chain.
    extra = crypt32.CertOpenStore(ctypes.c_void_p(2), 0, None, 0, None)  # CERT_STORE_PROV_MEMORY
    try:
        for der in chain[1:]:
            crypt32.CertAddEncodedCertificateToStore(extra, encoding, der, len(der), 4, None)  # CERT_STORE_ADD_ALWAYS
        params = CERT_CHAIN_PARA()
        params.cbSize = ctypes.sizeof(CERT_CHAIN_PARA)
        context = ctypes.c_void_p()
        built = crypt32.CertGetCertificateChain(None, leaf, None, extra, ctypes.byref(params), 0, None, ctypes.byref(context))
        if context:
            crypt32.CertFreeCertificateChain(context)
        return bool(built)
    finally:
        if extra:
            crypt32.CertCloseStore(extra, 0)
        crypt32.CertFreeCertificateContext(leaf)


class RateLimiter:
    """Minimum spacing between calls to one service, shared across threads."""

    def __init__(self, interval_seconds: float) -> None:
        self.interval = interval_seconds
        self._lock = threading.Lock()
        self._next = 0.0

    def wait(self) -> None:
        with self._lock:
            now = time.monotonic()
            delay = self._next - now
            self._next = max(now, self._next) + self.interval
        if delay > 0:
            time.sleep(delay)
