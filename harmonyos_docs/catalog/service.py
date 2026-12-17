"""Build a catalog snapshot from refreshed sources or a strictly offline cache."""

from pathlib import Path
from typing import Any

from ..clock import iso_shanghai, label_shanghai
from ..files import dump_json
from ..sources import LLMS_INDEX_URL
from .comparison import compare_sources, merge_index
from .parsers import load_tree_body, parse_catalog_tree, parse_llms, parse_sitemap
from .sources import fetch_full_catalog_tree, fetch_llms, fetch_sitemap


def build_catalog(
    *,
    cache_dir: Path,
    out_path: Path,
    use_cache: bool = False,
    sitemap_path: Path | None = None,
    include_sitemap: bool = True,
) -> dict[str, Any]:
    llms_dir = cache_dir / "llms"
    tree_path = cache_dir / "getCenterFullCatalogTree.json"
    sitemap_path = sitemap_path or cache_dir / "sitemap.xml"
    if use_cache:
        required = [llms_dir / "llms.txt", tree_path]
        if include_sitemap:
            required.append(sitemap_path)
        missing = [str(path) for path in required if not path.is_file()]
        if missing:
            raise FileNotFoundError("Missing offline cache: " + ", ".join(missing))
        llms_fetch = tree_fetch = {"skipped": True, "reason": "offline cache"}
    else:
        llms_fetch = fetch_llms(llms_dir)
        tree_fetch = fetch_full_catalog_tree(tree_path)
        if include_sitemap and not sitemap_path.exists():
            fetch_sitemap(sitemap_path)

    llms = parse_llms(llms_dir)
    tree = parse_catalog_tree(load_tree_body(tree_path))
    if not llms["documents"] or not tree["documents"]:
        raise ValueError(
            "Source indexes contain no documents; refusing to replace the catalog"
        )
    sitemap = parse_sitemap(sitemap_path) if include_sitemap else None
    comparison = compare_sources(llms, tree, sitemap)
    payload = {
        "generated_at": iso_shanghai(),
        "generated_at_label": label_shanghai(),
        "sources": {
            "llms": {
                "index_url": LLMS_INDEX_URL,
                "index_update_time": llms["index_update_time"],
                "files": llms["files"],
                "total_entries": llms["total"],
                "unique_object_ids": llms["unique_object_ids"],
                "fetch": llms_fetch,
            },
            "tree": {
                "endpoint": "getCenterFullCatalogTree",
                "fetch": tree_fetch,
                **{key: value for key, value in tree.items() if key != "documents"},
            },
            "sitemap": {k: v for k, v in sitemap.items() if k != "documents"}
            if sitemap
            else None,
        },
        "comparison": comparison,
        "documents": merge_index(llms, tree),
    }
    stats_path = out_path.with_name(
        "catalog_stats.json"
        if out_path.name == "catalog_index.json"
        else out_path.stem + "_stats.json"
    )
    dump_json(out_path, payload)
    dump_json(
        stats_path, {key: value for key, value in payload.items() if key != "documents"}
    )
    return payload
