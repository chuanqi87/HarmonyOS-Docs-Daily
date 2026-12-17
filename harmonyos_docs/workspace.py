"""Paths for one dated collection in the knowledge base."""

from dataclasses import dataclass
from datetime import date
from pathlib import Path


@dataclass(frozen=True)
class Workspace:
    root: Path
    day: date

    @property
    def snapshot(self) -> Path:
        return (
            self.root / "data/raw/huawei-developer/doccenter-cn" / self.day.isoformat()
        )

    @property
    def catalog(self) -> Path:
        return self.snapshot / "catalog_index.json"

    @property
    def corpus(self) -> Path:
        return self.snapshot / "corpus"

    @property
    def cache(self) -> Path:
        return self.snapshot / "sources"

    @property
    def state_db(self) -> Path:
        return self.snapshot / "state/fetch.sqlite3"
