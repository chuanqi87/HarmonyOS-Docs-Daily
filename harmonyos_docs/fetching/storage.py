"""Persist document triples and validate local copies before resuming a fetch."""

import hashlib
from pathlib import Path
from typing import Any

from ..clock import iso_shanghai
from ..content import content_hash
from ..files import atomic_write_text, dump_json, load_json
from ..urls import legacy_doc_url, new_doc_url
from .client import summarize_value
from .markdown import html_to_markdown
from .targets import FetchTarget

HTML_PREFIX = "<html><head></head><body>"
HTML_SUFFIX = "</body></html>"


def document_paths(target: FetchTarget, root: Path) -> dict[str, Path]:
    directory = root / target.out_dir_name
    return {
        key: directory / f"{target.object_id}{suffix}"
        for key, suffix in (
            ("html_path", ".html"),
            ("md_path", ".md"),
            ("meta_path", ".meta.json"),
        )
    }


def _state_fields(
    paths: dict[str, Path], meta: dict[str, Any], html: str
) -> dict[str, Any]:
    fields = {key: str(path.resolve()) for key, path in paths.items()}
    fields.update(
        {
            key: meta.get(key) or ""
            for key in (
                "content_hash",
                "display_update_time",
                "updated_date",
                "title",
                "catalog_name",
                "url",
            )
        }
    )
    fields["content_bytes"] = len(html.encode("utf-8"))
    return fields


def existing_document(target: FetchTarget, root: Path) -> dict[str, Any] | None:
    paths = document_paths(target, root)
    if not all(path.is_file() for path in paths.values()):
        return None
    try:
        meta = load_json(paths["meta_path"])
        html = paths["html_path"].read_text(encoding="utf-8")
        if meta.get("object_id") != target.object_id:
            return None
        if meta.get("html_derived_from") == "official_markdown":
            source_hash = meta.get("source_content_sha256")
            if (
                not isinstance(source_hash, str)
                or source_hash
                != hashlib.sha256(paths["md_path"].read_bytes()).hexdigest()
            ):
                return None
        fingerprints = {content_hash(html)}
        if html.startswith(HTML_PREFIX) and html.endswith(HTML_SUFFIX):
            fingerprints.add(content_hash(html[len(HTML_PREFIX) : -len(HTML_SUFFIX)]))
        fingerprint = meta.get("content_hash")
        if not isinstance(fingerprint, str) or fingerprint not in fingerprints:
            return None
        return _state_fields(paths, meta, html)
    except (OSError, ValueError, AttributeError):
        return None


def save_document(
    target: FetchTarget, fetched: dict[str, Any], root: Path
) -> dict[str, Any]:
    html = fetched["html"]
    value = fetched["value"]
    markdown = html_to_markdown(html)
    url = target.url or (
        new_doc_url(target.l2_alias, target.object_id, target.is_api)
        if target.l2_alias
        else legacy_doc_url(target.catalog_name, target.object_id)
    )
    meta = {
        "url": url,
        "title": fetched.get("title") or target.title or target.object_id,
        "category": target.out_dir_name,
        "object_id": target.object_id,
        "l1": target.l1,
        "l2_alias": target.l2_alias,
        "catalog_name": value.get("catalogName") or target.catalog_name,
        "api": fetched.get("api"),
        "scraped_at": iso_shanghai(),
        "content_hash": content_hash(html),
        "html_chars": len(html),
        "md_chars": len(markdown),
        "raw_value_summary": summarize_value(
            {k: v for k, v in value.items() if k != "content"}
        ),
    }
    for name, source in (
        ("display_update_time", "displayUpdateTime"),
        ("updated_date", "updatedDate"),
        ("device_version", "deviceVersion"),
        ("doc_id", "docId"),
        ("navigation_address", "navigationAddress"),
        ("version", "version"),
    ):
        meta[name] = value.get(source) or ""
    for name, source in (
        ("version_labels", "versionLabels"),
        ("anchor_list", "anchorList"),
    ):
        meta[name] = value.get(source) or []
    for name, source in (
        ("status", "status"),
        ("is_gray", "isGray"),
        ("restricted_type", "restrictedType"),
        ("show_beta", "showBeta"),
    ):
        meta[name] = value.get(source)
    paths = document_paths(target, root)
    wrapped = (
        html if html.strip().startswith("<html") else HTML_PREFIX + html + HTML_SUFFIX
    )
    atomic_write_text(paths["html_path"], wrapped)
    import json

    frontmatter = "\n".join(
        f"{key}: {json.dumps(meta[key], ensure_ascii=False)}"
        for key in (
            "url",
            "title",
            "category",
            "object_id",
            "api",
            "display_update_time",
            "scraped_at",
            "content_hash",
            "html_chars",
            "md_chars",
        )
    )
    atomic_write_text(paths["md_path"], f"---\n{frontmatter}\n---\n\n{markdown}\n")
    # Metadata is written last: an interrupted write cannot mark a new HTML copy as complete.
    dump_json(paths["meta_path"], meta)
    return _state_fields(paths, meta, html)
