"""HTTP transport, request pacing, and circuit breaking."""

from __future__ import annotations

import json
import math
import threading
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Any

from .sources import API_BASE, DEFAULT_HEADERS


@dataclass
class HttpResult:
    ok: bool
    http_status: int | None
    elapsed_s: float
    bytes: int
    body: Any = None
    text: str | None = None
    error: str | None = None
    headers: dict[str, str] | None = None


class RateLimiter:
    def __init__(self, qps: float = 1.0):
        if not math.isfinite(qps) or qps <= 0:
            raise ValueError("qps must be a finite positive number")
        self.min_interval = 1.0 / qps
        self._last = 0.0
        self._lock = threading.Lock()

    def wait(self) -> None:
        with self._lock:
            now = time.monotonic()
            delay = self._last + self.min_interval - now
            if delay > 0:
                time.sleep(delay)
            self._last = time.monotonic()


class CircuitOpenError(RuntimeError):
    """Raised when the remote source repeatedly rejects requests."""


class CircuitBreaker:
    """Trip after N consecutive 403/429 (or other block) responses."""

    def __init__(
        self, threshold: int = 3, block_statuses: tuple[int, ...] = (403, 429, 503)
    ):
        if threshold < 1:
            raise ValueError("circuit threshold must be positive")
        self.threshold = threshold
        self.block_statuses = block_statuses
        self.consecutive = 0
        self.tripped = False
        self.reason = ""
        self._lock = threading.Lock()

    def record(self, status: int | None) -> None:
        with self._lock:
            if status in self.block_statuses:
                self.consecutive += 1
                if self.consecutive >= self.threshold:
                    self.tripped = True
                    self.reason = f"circuit open after {self.consecutive} consecutive HTTP {status} responses"
            else:
                self.consecutive = 0

    def check(self) -> None:
        with self._lock:
            if self.tripped:
                raise CircuitOpenError(self.reason)


def http_get(
    url: str, timeout: int = 25, headers: dict[str, str] | None = None
) -> HttpResult:
    req_headers = dict(DEFAULT_HEADERS)
    req_headers["Accept"] = "text/plain, text/xml, application/json, */*"
    if headers:
        req_headers.update(headers)
    req = urllib.request.Request(url, method="GET", headers=req_headers)
    return _perform(req, timeout, expect_json=False)


def http_post_json(
    endpoint: str, body: dict[str, Any], timeout: int = 25
) -> HttpResult:
    url = endpoint if endpoint.startswith("http") else f"{API_BASE}/{endpoint}"
    data = json.dumps(body, ensure_ascii=False).encode("utf-8")
    headers = dict(DEFAULT_HEADERS)
    headers["Content-Type"] = "application/json;charset=UTF-8"
    headers["Accept"] = "application/json, text/plain, */*"
    req = urllib.request.Request(url, data=data, method="POST", headers=headers)
    return _perform(req, timeout, expect_json=True)


def _perform(
    req: urllib.request.Request, timeout: int, expect_json: bool
) -> HttpResult:
    t0 = time.monotonic()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read()
            elapsed = time.monotonic() - t0
            text = raw.decode("utf-8", errors="replace")
            body: Any = None
            if expect_json:
                body = json.loads(text) if text else None
            interesting = {
                k: v
                for k, v in resp.headers.items()
                if k.lower()
                in {
                    "content-type",
                    "server",
                    "x-request-id",
                    "retry-after",
                    "x-ratelimit-limit",
                    "x-ratelimit-remaining",
                }
            }
            return HttpResult(
                ok=True,
                http_status=resp.status,
                elapsed_s=round(elapsed, 3),
                bytes=len(raw),
                body=body,
                text=text,
                headers=interesting,
            )
    except urllib.error.HTTPError as e:
        raw = e.read() or b""
        elapsed = time.monotonic() - t0
        snippet = raw[:800].decode("utf-8", errors="replace")
        return HttpResult(
            ok=False,
            http_status=e.code,
            elapsed_s=round(elapsed, 3),
            bytes=len(raw),
            error=snippet,
            headers=dict(e.headers.items()) if e.headers else {},
        )
    except (OSError, ValueError) as e:
        elapsed = time.monotonic() - t0
        return HttpResult(
            ok=False,
            http_status=None,
            elapsed_s=round(elapsed, 3),
            bytes=0,
            error=f"{type(e).__name__}: {e}",
        )
