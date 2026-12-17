"""Parse downloaded indexes without network or persistence side effects."""

from __future__ import annotations

import gzip
import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from typing import Any

from ..sources import ALIAS_META, LLMS_SECTION_TO_L1
from ..urls import normalize_object_id, parse_doc_url

LLMS_ITEM_RE = re.compile(
    r"^- \[(?P<title>[^\]]+)\]\((?P<url>https?://[^)]+)\):?(?P<desc>.*)$"
)


def parse_llms(dest_dir: Path) -> dict[str, Any]:
    index_text = (dest_dir / "llms.txt").read_text(encoding="utf-8")
    index_update = _extract_update_time(index_text)

    # Map child file -> L1 from the index section structure
    file_to_l1: dict[str, str] = {}
    current_l1 = ""
    for line in index_text.splitlines():
        heading = line.strip()
        if heading.startswith("### "):
            key = heading[4:].strip().lower()
            current_l1 = LLMS_SECTION_TO_L1.get(key, heading[4:].strip())
            continue
        for url in re.findall(
            r"https://developer\.huawei\.com/consumer/cn/llms/(docs-[a-z0-9\-]+\.txt)",
            line,
        ):
            file_to_l1[url] = current_l1

    docs: list[dict[str, Any]] = []
    file_stats: list[dict[str, Any]] = []
    if not file_to_l1:
        raise ValueError("llms.txt contains no child indexes")
    for path in (dest_dir / name for name in sorted(file_to_l1)):
        text = path.read_text(encoding="utf-8")
        update_time = _extract_update_time(text)
        l1_from_index = file_to_l1.get(path.name, "")
        count = 0
        for line in text.splitlines():
            m = LLMS_ITEM_RE.match(line.strip())
            if not m:
                continue
            url = m.group("url").strip()
            parsed = parse_doc_url(url)
            if not parsed:
                continue
            alias, object_id, kind = parsed
            breadcrumb = [p for p in m.group("title").split("-") if p]
            l1 = l1_from_index
            if not l1 and breadcrumb:
                # first segment is usually the Chinese L1 name
                l1 = breadcrumb[0]
            l2 = (
                breadcrumb[1]
                if len(breadcrumb) > 1
                else (ALIAS_META.get(alias, ("", ""))[1])
            )
            meta = ALIAS_META.get(alias)
            if meta:
                l1 = l1 or meta[0]
                l2 = l2 or meta[1]
            docs.append(
                {
                    "object_id": object_id,
                    "title": breadcrumb[-1] if breadcrumb else object_id,
                    "breadcrumb": breadcrumb,
                    "depth": len(breadcrumb),
                    "l1": l1,
                    "l2": l2,
                    "l2_alias": alias,
                    "url": url,
                    "url_kind": kind,
                    "description": (m.group("desc") or "").strip(),
                    "llms_file": path.name,
                    "llms_update_time": update_time,
                    "is_api": alias == "references" or "/api/" in url,
                }
            )
            count += 1
        file_stats.append(
            {
                "file": path.name,
                "l1": l1_from_index,
                "update_time": update_time,
                "entries": count,
            }
        )

    return {
        "index_update_time": index_update,
        "files": file_stats,
        "documents": docs,
        "total": len(docs),
        "unique_object_ids": len({d["object_id"] for d in docs}),
    }


def _extract_update_time(text: str) -> str:
    match = re.search(r"^update_time:[ \t]*(.+)$", text, re.MULTILINE)
    return match.group(1).strip() if match else ""


def load_tree_body(path: Path) -> dict[str, Any]:
    if path.suffix == ".gz" or str(path).endswith(".json.gz"):
        with gzip.open(path, "rt", encoding="utf-8") as fh:
            return json.load(fh)
    return json.loads(path.read_text(encoding="utf-8"))


def parse_catalog_tree(tree_body: dict[str, Any]) -> dict[str, Any]:
    value = tree_body.get("value") or tree_body
    center_nodes = value.get("centerNodeList") or []
    docs: list[dict[str, Any]] = []
    folder_nodes = 0
    hidden_docs = 0
    api_flagged = 0
    max_depth = 0
    l1_info: dict[str, dict[str, Any]] = {}

    def record_l1(name: str, node: dict[str, Any]) -> None:
        if name not in l1_info:
            l1_info[name] = {
                "name": name,
                "center_node_id": node.get("centerNodeId"),
                "split_api_catalog": node.get("splitApiCatalog"),
                "update_time": node.get("updateTime"),
                "create_time": node.get("createTime"),
                "l2": [],
            }

    def walk_center(
        nodes: list, l1: str = "", l2: str = "", l2_alias: str = ""
    ) -> None:
        for node in nodes or []:
            level = node.get("level")
            name = node.get("nodeName") or ""
            alias = node.get("nodeAlias") or l2_alias
            cur_l1, cur_l2, cur_alias = l1, l2, alias
            if level == 1:
                cur_l1 = name
                record_l1(cur_l1, node)
            elif level == 2:
                cur_l2 = name
                cur_alias = node.get("nodeAlias") or alias
                if cur_l1:
                    record_l1(
                        cur_l1,
                        node if level == 1 else {"centerNodeId": node.get("parentId")},
                    )
                    l1_info[cur_l1]["l2"].append(
                        {
                            "name": cur_l2,
                            "alias": cur_alias,
                            "has_api": node.get("hasApi"),
                            "split_api_catalog": node.get("splitApiCatalog"),
                            "update_time": node.get("updateTime"),
                        }
                    )
            # Document tree attached to this center node
            for child in node.get("catalogTreeList") or []:
                walk_catalog(
                    child,
                    cur_l1,
                    cur_l2,
                    cur_alias,
                    depth=1,
                    breadcrumb=[p for p in (cur_l1, cur_l2) if p],
                )
            if node.get("children"):
                walk_center(node["children"], cur_l1, cur_l2, cur_alias)

    def relate_oid(node: dict[str, Any]) -> str:
        rel = node.get("relateDocument")
        if isinstance(rel, dict):
            return normalize_object_id(
                rel.get("objectId") or rel.get("fileName") or rel.get("id") or ""
            )
        if isinstance(rel, str):
            return normalize_object_id(rel)
        return normalize_object_id(node.get("objectId") or node.get("fileName") or "")

    def walk_catalog(
        node: dict[str, Any],
        l1: str,
        l2: str,
        l2_alias: str,
        depth: int,
        breadcrumb: list[str],
    ) -> None:
        nonlocal folder_nodes, hidden_docs, api_flagged, max_depth
        name = node.get("nodeName") or ""
        children = node.get("children") or node.get("childList") or []
        oid = relate_oid(node)
        is_leaf = bool(node.get("isLeaf")) or not children
        crumb = breadcrumb + ([name] if name else [])
        max_depth = max(max_depth, len(crumb))
        has_api = node.get("hasApi") or node.get("apiInfo") or node.get("apiRootNodeId")
        if has_api:
            api_flagged += 1
        if node.get("hided"):
            hidden_docs += 1 if oid else 0
        if oid:
            docs.append(
                {
                    "object_id": oid,
                    "title": name or oid,
                    "breadcrumb": crumb,
                    "depth": len(crumb),
                    "tree_level": node.get("level"),
                    "l1": l1,
                    "l2": l2,
                    "l2_alias": l2_alias,
                    "node_id": node.get("nodeId"),
                    "is_leaf": is_leaf,
                    "hided": node.get("hided") or 0,
                    "search_visible": node.get("searchVisible"),
                    "show_beta": node.get("showBeta") or 0,
                    "has_api": 1 if node.get("hasApi") else 0,
                    "api_info": node.get("apiInfo")
                    if not isinstance(node.get("apiInfo"), (dict, list))
                    else True,
                    "api_root_node_id": node.get("apiRootNodeId") or "",
                    "device_type": node.get("deviceType") or "",
                    "tag": node.get("tag") or "",
                    "update_time": node.get("updateTime") or "",
                    "is_api": l2_alias == "references" or bool(node.get("hasApi")),
                }
            )
        elif children:
            folder_nodes += 1
        for child in children:
            walk_catalog(child, l1, l2, l2_alias, depth + 1, crumb)

    walk_center(center_nodes)

    # Deduplicate exact (object_id, l2_alias) repeats caused by walking overlapping attachments
    uniq: dict[tuple[str, str], dict[str, Any]] = {}
    dups = 0
    for d in docs:
        key = (d["object_id"], d.get("l2_alias") or "")
        if key in uniq:
            dups += 1
            # prefer the deeper / leaf record
            if (
                d.get("is_leaf")
                and not uniq[key].get("is_leaf")
                or d.get("depth", 0) > uniq[key].get("depth", 0)
            ):
                uniq[key] = d
        else:
            uniq[key] = d
    docs = list(uniq.values())

    return {
        "documents": docs,
        "l1_info": list(l1_info.values()),
        "folder_nodes": folder_nodes,
        "hidden_docs": hidden_docs,
        "api_flagged_nodes": api_flagged,
        "max_depth": max_depth,
        "duplicate_pairs_collapsed": dups,
        "total_with_object_id": len(docs),
        "leaf_count": sum(1 for d in docs if d.get("is_leaf")),
        "non_leaf_with_object_id": sum(1 for d in docs if not d.get("is_leaf")),
        "unique_object_ids": len({d["object_id"] for d in docs}),
    }


def parse_sitemap(path: Path) -> dict[str, Any]:
    urls: list[dict[str, Any]] = []
    catalogs: Counter[str] = Counter()
    # iterparse to keep memory reasonable
    for _event, elem in ET.iterparse(path, events=("end",)):
        tag = elem.tag
        if tag.endswith("loc") or tag == "loc":
            loc = (elem.text or "").strip()
            if "/doc/" not in loc:
                continue
            parsed = parse_doc_url(loc)
            if not parsed:
                continue
            catalog, object_id, kind = parsed
            catalogs[catalog] += 1
            urls.append(
                {
                    "url": loc,
                    "catalog": catalog,
                    "object_id": object_id,
                    "kind": kind,
                }
            )
        elem.clear()

    return {
        "source": str(path),
        "total_urls": len(urls),
        "catalog_count": len(catalogs),
        "catalogs": dict(catalogs.most_common()),
        "documents": urls,
        "unique_object_ids": len({u["object_id"] for u in urls if u["object_id"]}),
    }
