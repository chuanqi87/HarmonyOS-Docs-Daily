"""Verify a dated corpus against its catalog before publishing its manifest."""

from collections import Counter
from pathlib import Path

from .clock import iso_shanghai
from .fetching.storage import document_paths, existing_document
from .fetching.targets import targets_from_catalog
from .files import dump_json, load_json
from .workspace import Workspace


def compare_catalogs(current_ids: set[str], baseline: Workspace) -> dict:
    previous = targets_from_catalog(baseline.catalog)
    previous_ids = {target.object_id for target in previous}
    return {
        "snapshot_date": baseline.day.isoformat(),
        "catalog_entries": len(previous_ids),
        "added_object_ids": sorted(current_ids - previous_ids),
        "removed_object_ids": sorted(previous_ids - current_ids),
    }


def verify_snapshot(workspace: Workspace, baseline: Workspace | None = None) -> dict:
    targets = targets_from_catalog(workspace.catalog)
    ids = {target.object_id for target in targets}
    if not targets or len(ids) != len(targets):
        raise ValueError("Expected a non-empty catalog with unique document IDs")

    expected: set[Path] = set()
    primary_sources: Counter = Counter()
    scraped_times = []
    for target in targets:
        paths = document_paths(target, workspace.corpus)
        expected.update(paths.values())
        if not existing_document(target, workspace.corpus):
            raise ValueError(
                f"Missing or invalid document: {target.source_key}/{target.object_id}"
            )
        meta = load_json(paths["meta_path"])
        if (
            not meta.get("url")
            or not meta.get("scraped_at")
            or paths["md_path"].stat().st_size == 0
        ):
            raise ValueError(
                f"Missing source URL, timestamp or Markdown: {target.object_id}"
            )
        scraped_times.append(meta["scraped_at"])
        source = (
            "official_markdown"
            if meta.get("html_derived_from") == "official_markdown"
            else "document_api_html"
        )
        primary_sources[source] += 1

    actual = {
        path
        for path in workspace.corpus.rglob("*")
        if path.is_file() and path.name != ".DS_Store"
    }
    if actual != expected:
        extras = sorted(
            str(path.relative_to(workspace.corpus)) for path in actual - expected
        )
        raise ValueError(
            f"Corpus differs from catalog: {len(expected - actual)} missing, extra: {extras[:10]}"
        )

    manifest = {
        "schema_version": 1,
        "snapshot_date": workspace.day.isoformat(),
        "timezone": "Asia/Shanghai",
        "catalog_generated_at": load_json(workspace.catalog)["generated_at"],
        "catalog_entries": len(ids),
        "documents": len(targets),
        "file_count": len(actual),
        "total_bytes": sum(path.stat().st_size for path in actual),
        "first_document_scraped_at": min(scraped_times),
        "last_document_scraped_at": max(scraped_times),
        "primary_sources": dict(primary_sources),
        "verified_at": iso_shanghai(),
    }
    if baseline:
        manifest["previous_snapshot"] = compare_catalogs(ids, baseline)
    dump_json(workspace.snapshot / "snapshot.json", manifest)
    return manifest
