"""Refresh local full text and generate an allowlisted public report."""

import fcntl
import shutil
import subprocess
from pathlib import Path

from .catalog.renames import resolve_missing
from .catalog.service import build_catalog
from .clock import now_shanghai
from .export import export_docs
from .fetching.service import DocumentFetcher
from .fetching.targets import targets_from_catalog
from .files import atomic_write_text, dump_json, load_json
from .report import make_index, render
from .snapshot import verify_snapshot
from .workspace import Workspace

DOCS = ":(glob)docs/doccenter-*/*.md"


def collect(batch: Workspace) -> None:
    if not batch.catalog.exists():
        build_catalog(
            cache_dir=batch.cache, out_path=batch.catalog, include_sitemap=False
        )
    targets = targets_from_catalog(batch.catalog)
    print(f"Collecting {len(targets)} documents", flush=True)
    failed = []

    def record(target, status):
        if status == "error":
            failed.append(target)
            print("Fetch failed:", target.source_key, target.object_id, flush=True)

    with DocumentFetcher(
        out_dir=batch.corpus, state_db=batch.state_db, concurrency=8, qps=5
    ) as fetcher:
        result = fetcher.run(targets, progress=record)
    print(result, flush=True)
    if (
        result["error"] != len(failed)
        or result["stopped_reason"]
        or result["unprocessed"]
    ):
        raise RuntimeError("Incomplete fetch. Keeping previous snapshot.")
    if failed:
        resolve_missing(batch, failed)
    verify_snapshot(batch)


def install(root: Path, source: Path) -> None:
    current = root / "current"
    backup = root / ".local/previous"
    if source != current:
        if backup.exists():
            shutil.rmtree(backup)
        if current.exists():
            current.rename(backup)
        try:
            source.rename(current)
        except OSError:
            if backup.exists():
                backup.rename(current)
            raise


def refresh(root: Path, batch: Workspace) -> bool:
    previous = load_json(root / "index.json")
    day = batch.day.isoformat()
    current = root / "current"
    backup = root / ".local/previous"
    if not current.exists() and backup.exists():
        backup.rename(current)
    manifest = current / "snapshot.json"
    ready = manifest.exists() and load_json(manifest)["snapshot_date"] == day
    if previous["date"] > day:
        raise ValueError("Clock precedes the published snapshot")
    if ready and previous["date"] == day:
        return False
    if not ready:
        collect(batch)
    source = current if ready else batch.snapshot
    latest = make_index(source)
    if previous["date"] == day:
        if latest != previous:
            raise ValueError("A different report for today already exists")
        report = (root / "changes" / f"{day}.md").read_text(encoding="utf-8")
    else:
        report = render(previous, latest)
    install(root, source)
    export_docs(current, root / "docs", latest)
    if not git(
        "-C", str(root), "status", "--porcelain", "--untracked-files=all", "--", DOCS
    ):
        return False
    atomic_write_text(root / "changes" / f"{day}.md", report)
    dump_json(root / "index.json", latest)
    return True


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], text=True).strip()


def publish(day: str) -> None:
    report = Path("changes") / f"{day}.md"
    paths = ["index.json", str(report), DOCS]
    git("add", "--", *paths)
    if not git("diff", "--cached", "--name-only", "--", DOCS):
        raise RuntimeError("Refusing to publish without a docs change")
    summary = report.read_text(encoding="utf-8").splitlines()[2]
    git("commit", "--only", "-m", f"{day} {summary}", "--", *paths)
    git("push", "origin", "HEAD:main")


def main() -> None:
    root = Path.cwd()
    local = root / ".local"
    local.mkdir(exist_ok=True)
    with (local / "daily.lock").open("w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if git("branch", "--show-current") != "main":
            raise RuntimeError("Run on main")
        day = now_shanghai().date()
        print(now_shanghai(), flush=True)
        if not refresh(root, Workspace(local / "staging", day)):
            print("No docs changes. Skipping commit and push.")
            return
        publish(day.isoformat())
        print("Published", day, flush=True)


if __name__ == "__main__":
    main()
