"""Publish only document identities, public links and content fingerprints."""

import hashlib
import re
from html import escape
from pathlib import Path

from .fetching.targets import targets_from_catalog
from .files import load_json
from .urls import new_doc_url


def fingerprint(markdown: str) -> str:
    if markdown.startswith("---\n"):
        markdown = markdown.partition("\n---\n")[2]
    body = re.sub(
        r"https://[\w.-]+\.dbankcdn\.cn/[^\s)]+/([^/\s)?]+)(?:\?[^\s)]*)?",
        r"cdn/\1",
        markdown,
    )
    return hashlib.sha256(body.strip().encode()).hexdigest()


def make_index(snapshot: Path) -> dict:
    manifest = load_json(snapshot / "snapshot.json")
    docs = {}
    for target in targets_from_catalog(snapshot / "catalog_index.json"):
        oid = target.object_id
        meta = load_json(snapshot / "corpus" / target.out_dir_name / f"{oid}.meta.json")
        docs[oid] = {
            "title": target.title or meta["title"],
            "url": new_doc_url(target.l2_alias, oid, target.is_api),
            "hash": fingerprint(
                (snapshot / "corpus" / target.out_dir_name / f"{oid}.md").read_text(
                    encoding="utf-8"
                )
            ),
        }
    if not docs or len(docs) != manifest["documents"]:
        raise ValueError("Document count differs from verified snapshot")
    return {"date": manifest["snapshot_date"], "documents": dict(sorted(docs.items()))}


def compare(old: dict, new: dict) -> dict:
    removed = old.keys() - new.keys()
    if len(removed) > len(old) * 0.05:
        raise ValueError(
            "Over 5% of previous IDs disappeared. Review the catalog manually."
        )
    groups = {
        "新增": sorted(new.keys() - old.keys()),
        "正文变化": [],
        "标题或链接变化": [],
        "移出目录": sorted(removed),
    }
    for oid in sorted(old.keys() & new.keys()):
        if old[oid]["hash"] != new[oid]["hash"]:
            groups["正文变化"].append(oid)
        elif old[oid] != new[oid]:
            groups["标题或链接变化"].append(oid)
    return groups


def render(previous: dict, latest: dict) -> str:
    old, new = previous["documents"], latest["documents"]
    groups = compare(old, new)
    summary = " · ".join(f"{name} {len(ids)}" for name, ids in groups.items())
    lines = [
        f"# {latest['date']} 鸿蒙中文文档变化",
        "",
        summary,
        "",
        f"对比 {previous['date']} 与 {latest['date']} 两次采集，共 {len(new):,} 篇。",
        "移出目录仅表示本次索引未收录。链接指向官网，内容可能继续更新。",
    ]
    for name, ids in groups.items():
        if not ids:
            continue
        lines.extend(["", f"## {name}（{len(ids)}）", ""])
        for oid in ids:
            row = new.get(oid) or old[oid]
            title = (
                escape(" ".join(row["title"].split()))
                .replace("[", "&#91;")
                .replace("]", "&#93;")
            )
            lines.append(f"- [{title}]({row['url']}) · `{oid}`")
    return "\n".join(lines) + "\n"
