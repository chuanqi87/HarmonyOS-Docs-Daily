"""Thread-safe persistence for fetch progress, scoped to one local workspace."""

import json
import sqlite3
import threading
from collections.abc import Iterable
from pathlib import Path
from typing import Any

from ..clock import iso_shanghai
from .targets import FetchTarget

SCHEMA = """
CREATE TABLE IF NOT EXISTS fetch_state (
    object_id TEXT NOT NULL, source_key TEXT NOT NULL,
    title TEXT, l1 TEXT, l2_alias TEXT, catalog_name TEXT, url TEXT,
    status TEXT NOT NULL DEFAULT 'pending', http_status INTEGER, error TEXT,
    display_update_time TEXT, updated_date TEXT, content_hash TEXT, content_bytes INTEGER,
    attempts INTEGER DEFAULT 0, fetched_at TEXT, html_path TEXT, md_path TEXT, meta_path TEXT,
    PRIMARY KEY (object_id, source_key)
);
CREATE INDEX IF NOT EXISTS idx_fetch_status ON fetch_state(status);
CREATE TABLE IF NOT EXISTS fetch_runs (
    id INTEGER PRIMARY KEY AUTOINCREMENT, started_at TEXT, finished_at TEXT, config_json TEXT,
    ok_count INTEGER DEFAULT 0, unchanged_count INTEGER DEFAULT 0,
    error_count INTEGER DEFAULT 0, skipped_count INTEGER DEFAULT 0, stopped_reason TEXT
);
"""


class FetchState:
    def __init__(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        self._lock = threading.RLock()
        self._connection = sqlite3.connect(path, check_same_thread=False)
        self._connection.row_factory = sqlite3.Row
        self._connection.executescript(SCHEMA)
        self._fields = {
            row["name"]
            for row in self._connection.execute("PRAGMA table_info(fetch_state)")
        } - {"object_id", "source_key"}

    def close(self) -> None:
        self._connection.close()

    def upsert_targets(self, targets: Iterable[FetchTarget]) -> None:
        with self._lock, self._connection:
            self._connection.executemany(
                """INSERT INTO fetch_state
                   (object_id, source_key, title, l1, l2_alias, catalog_name, url)
                   VALUES (?, ?, ?, ?, ?, ?, ?)
                   ON CONFLICT(object_id, source_key) DO UPDATE SET
                   title=excluded.title, l1=excluded.l1, url=excluded.url""",
                [
                    (
                        t.object_id,
                        t.source_key,
                        t.title,
                        t.l1,
                        t.l2_alias,
                        t.catalog_name,
                        t.url,
                    )
                    for t in targets
                ],
            )

    def get(self, target: FetchTarget) -> dict[str, Any]:
        with self._lock:
            row = self._connection.execute(
                "SELECT * FROM fetch_state WHERE object_id=? AND source_key=?",
                (target.object_id, target.source_key),
            ).fetchone()
        return dict(row) if row else {}

    def update(self, target: FetchTarget, **fields: Any) -> None:
        if not fields or not fields.keys() <= self._fields:
            raise ValueError("Invalid fetch state fields")
        columns = ", ".join(f"{name}=?" for name in fields)
        with self._lock, self._connection:
            self._connection.execute(
                f"UPDATE fetch_state SET {columns} WHERE object_id=? AND source_key=?",
                [*fields.values(), target.object_id, target.source_key],
            )

    def start_run(self, config: dict[str, Any]) -> int:
        with self._lock, self._connection:
            cursor = self._connection.execute(
                "INSERT INTO fetch_runs (started_at, config_json) VALUES (?, ?)",
                (iso_shanghai(), json.dumps(config, ensure_ascii=False)),
            )
            return cursor.lastrowid

    def finish_run(self, run_id: int, counts: dict[str, int], reason: str) -> None:
        with self._lock, self._connection:
            self._connection.execute(
                """UPDATE fetch_runs SET finished_at=?, ok_count=?, unchanged_count=?,
                   error_count=?, skipped_count=?, stopped_reason=? WHERE id=?""",
                (
                    iso_shanghai(),
                    counts["ok"],
                    counts["unchanged"],
                    counts["error"],
                    counts["skipped"],
                    reason,
                    run_id,
                ),
            )
