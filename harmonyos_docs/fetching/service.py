"""Coordinate bounded fetch workers, retries, local reuse, and progress recording."""

import time
from collections.abc import Callable
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from pathlib import Path
from typing import Any

from ..clock import iso_shanghai
from ..http import CircuitBreaker, CircuitOpenError, RateLimiter
from .client import fetch_document
from .state import FetchState
from .storage import existing_document, save_document
from .targets import FetchTarget


class DocumentFetcher:
    def __init__(
        self,
        *,
        out_dir: Path,
        state_db: Path,
        concurrency: int = 2,
        qps: float = 0.8,
        circuit_threshold: int = 3,
        max_retries: int = 2,
        force: bool = False,
        fetch: Callable[[FetchTarget], dict[str, Any]] = fetch_document,
        sleep: Callable[[float], None] = time.sleep,
    ) -> None:
        if concurrency < 1 or max_retries < 0:
            raise ValueError(
                "concurrency must be positive and max_retries non-negative"
            )
        self.out_dir = out_dir
        self.concurrency = concurrency
        self.max_retries = max_retries
        self.force = force
        self.qps = qps
        self._limiter = RateLimiter(qps)
        self._breaker = CircuitBreaker(threshold=circuit_threshold)
        self._state = FetchState(state_db)
        self._fetch = fetch
        self._sleep = sleep

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self._state.close()

    def _fetch_one(self, target: FetchTarget) -> str:
        self._breaker.check()
        previous = self._state.get(target)
        if not self.force:
            saved = existing_document(target, self.out_dir)
            if saved:
                self._state.update(target, **saved, status="ok", error=None)
                return "skipped"

        fetched: dict[str, Any] = {}
        for attempt in range(1, self.max_retries + 2):
            self._breaker.check()
            self._limiter.wait()
            self._breaker.check()
            self._state.update(target, status="fetching", attempts=attempt)
            fetched = self._fetch(target)
            self._breaker.record(fetched.get("http_status"))
            if fetched.get("ok"):
                try:
                    saved = save_document(target, fetched, self.out_dir)
                except OSError as error:
                    fetched["error"] = f"Could not save document: {error}"
                    break
                status = (
                    "unchanged"
                    if previous.get("content_hash") == saved["content_hash"]
                    else "ok"
                )
                self._state.update(
                    target,
                    **saved,
                    status=status,
                    http_status=fetched.get("http_status"),
                    error=None,
                    fetched_at=iso_shanghai(),
                )
                return status
            retryable = fetched.get("http_status") in {None, 429, 500, 502, 503}
            if not retryable or attempt > self.max_retries or self._breaker.tripped:
                break
            self._sleep(min(8, 1.5**attempt))

        self._state.update(
            target,
            status="error",
            http_status=fetched.get("http_status"),
            error=str(fetched.get("error") or "Document fetch failed")[:1000],
            fetched_at=iso_shanghai(),
        )
        return "error"

    def run(
        self,
        targets: list[FetchTarget],
        progress: Callable[[FetchTarget, str], None] | None = None,
    ) -> dict[str, Any]:
        targets = list({(t.object_id, t.source_key): t for t in targets}.values())
        self._state.upsert_targets(targets)
        counts = {"ok": 0, "unchanged": 0, "error": 0, "skipped": 0}
        run_id = self._state.start_run(
            {
                "out_dir": str(self.out_dir.resolve()),
                "target_count": len(targets),
                "concurrency": self.concurrency,
                "qps": self.qps,
                "force": self.force,
            }
        )
        stopped = ""
        remaining = iter(targets)
        try:
            with ThreadPoolExecutor(max_workers=self.concurrency) as pool:
                pending = {}
                while True:
                    while len(pending) < self.concurrency and not stopped:
                        target = next(remaining, None)
                        if target is None:
                            break
                        pending[pool.submit(self._fetch_one, target)] = target
                    if not pending:
                        break
                    completed, _ = wait(pending, return_when=FIRST_COMPLETED)
                    for future in completed:
                        target = pending.pop(future)
                        try:
                            status = future.result()
                        except CircuitOpenError as error:
                            stopped = str(error)
                            continue
                        counts[status] += 1
                        if progress:
                            progress(target, status)
                    if self._breaker.tripped:
                        stopped = self._breaker.reason
        except BaseException as error:
            stopped = str(error) or type(error).__name__
            raise
        finally:
            self._state.finish_run(run_id, counts, stopped)
        return {
            "run_id": run_id,
            "stopped_reason": stopped,
            **counts,
            "unprocessed": len(targets) - sum(counts.values()),
        }
