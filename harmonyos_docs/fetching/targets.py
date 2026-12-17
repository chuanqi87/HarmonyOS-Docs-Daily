"""Validated fetch identities and selection from the catalog snapshot."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from ..files import load_json
from ..urls import new_doc_url, normalize_object_id


@dataclass(frozen=True)
class FetchTarget:
    object_id: str
    l2_alias: str = ""
    catalog_name: str = ""
    title: str = ""
    l1: str = ""
    is_api: bool = False
    url: str = ""

    def __post_init__(self) -> None:
        for name in ("object_id", "l2_alias", "catalog_name"):
            value = getattr(self, name)
            if value and (
                value in {".", ".."} or not re.fullmatch(r"[A-Za-z0-9_.-]+", value)
            ):
                raise ValueError(f"Invalid {name}: {value!r}")
        if not self.object_id or not (self.l2_alias or self.catalog_name):
            raise ValueError("A target requires an object_id and alias or catalog_name")
        if self.l2_alias.startswith("doccenter-"):
            raise ValueError("Use the alias without the doccenter- prefix")
        if self.l2_alias and self.catalog_name:
            raise ValueError("Choose an alias or a legacy catalog_name")

    @property
    def source_key(self) -> str:
        return self.l2_alias or self.catalog_name

    @property
    def out_dir_name(self) -> str:
        if self.l2_alias:
            return f"doccenter-{self.l2_alias}"
        return self.catalog_name


def targets_from_catalog(
    catalog_path: Path, aliases: list[str] | None = None, limit: int | None = None
) -> list[FetchTarget]:
    data = load_json(catalog_path)
    docs = data.get("documents") or []
    out: list[FetchTarget] = []
    for d in docs:
        alias = d.get("l2_alias") or ""
        if aliases and alias not in aliases:
            continue
        oid = d.get("object_id") or ""
        if not oid:
            continue
        out.append(
            FetchTarget(
                object_id=oid,
                l2_alias=alias,
                title=d.get("title") or "",
                l1=d.get("l1") or "",
                is_api=bool(d.get("is_api")),
                url=d.get("llms_url")
                or new_doc_url(alias, oid, is_api=bool(d.get("is_api"))),
            )
        )
        if limit and len(out) >= limit:
            break
    return out


def select_targets(
    catalog_path: Path,
    *,
    object_ids: list[str],
    aliases: list[str],
    catalog_name: str = "",
    limit: int | None = None,
) -> list[FetchTarget]:
    if catalog_name and (not object_ids or aliases):
        raise ValueError(
            "--catalog-name requires --object-id and cannot be combined with --alias"
        )
    if object_ids and len(aliases) > 1:
        raise ValueError("Use one --alias with --object-id")
    if not object_ids:
        return targets_from_catalog(catalog_path, aliases or None, limit)
    data = load_json(catalog_path).get("documents", []) if catalog_path.exists() else []
    by_id = {row["object_id"]: row for row in data}
    targets = []
    for supplied in object_ids:
        oid = normalize_object_id(supplied)
        if oid != supplied.strip().removesuffix(".md"):
            raise ValueError(f"Invalid object_id: {supplied!r}")
        row = by_id.get(oid, {})
        alias = (
            "" if catalog_name else (aliases[0] if aliases else row.get("l2_alias", ""))
        )
        if not (alias or catalog_name):
            raise ValueError(
                f"Unknown object_id {oid}; provide --alias or --catalog-name"
            )
        targets.append(
            FetchTarget(
                object_id=oid,
                l2_alias=alias,
                catalog_name=catalog_name,
                title=row.get("title", ""),
                l1=row.get("l1", ""),
                is_api=alias == "references"
                or (alias == row.get("l2_alias") and bool(row.get("is_api"))),
            )
        )
    return targets[:limit] if limit else targets
