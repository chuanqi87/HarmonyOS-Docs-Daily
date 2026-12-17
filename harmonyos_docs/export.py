"""Export verified Markdown to stable paths for per-page Git history."""

import re
from pathlib import Path

from .fetching.targets import targets_from_catalog
from .files import atomic_write_text, load_json
from .report import fingerprint


def public_text(markdown: str, url: str) -> str:
    body = (
        markdown.partition("\n---\n")[2] if markdown.startswith("---\n") else markdown
    )
    body = re.sub(r"\?HW-CC-KV=V[^\s)<>\"]+", "", body)
    if not body.strip() or "HW-CC-Sign=" in body:
        raise ValueError(f"Missing body or residual signed URL in {url}")
    return f"[官网原文]({url})\n\n{body.strip()}\n"


def export_docs(snapshot: Path, output: Path, index: dict) -> None:
    records = index["documents"]
    manifest = load_json(snapshot / "snapshot.json")
    if manifest["snapshot_date"] != index["date"] or manifest["documents"] != len(
        records
    ):
        raise ValueError("Index and snapshot differ")
    expected = set()
    for target in targets_from_catalog(snapshot / "catalog_index.json"):
        relative = Path(target.out_dir_name) / f"{target.object_id}.md"
        row = records[target.object_id]
        markdown = (snapshot / "corpus" / relative).read_text(encoding="utf-8")
        if fingerprint(markdown) != row["hash"]:
            raise ValueError(f"Fingerprint mismatch for {relative}")
        text = public_text(markdown, row["url"])
        path = output / relative
        expected.add(path)
        if path.exists():
            previous = path.read_text(encoding="utf-8")
            if fingerprint(previous) == fingerprint(text):
                continue
        atomic_write_text(path, text)
    if not expected or len(expected) != len(records):
        raise ValueError("Incomplete export")
    for stale in set(output.glob("doccenter-*/*.md")) - expected:
        stale.unlink()
