"""Compare navigation sources and merge document identities."""

from __future__ import annotations

from collections import Counter, defaultdict
from typing import Any

from ..sources import L1_ORDER
from ..urls import legacy_doc_url, new_doc_url


def depth_dist(
    docs: list[dict[str, Any]], oids: set[str] | None = None
) -> dict[str, int]:
    c: Counter[int] = Counter()
    seen = set()
    for d in docs:
        oid = d["object_id"]
        if oids is not None and oid not in oids:
            continue
        if oid in seen:
            continue
        seen.add(oid)
        c[int(d.get("depth") or 0)] += 1
    return {str(k): c[k] for k in sorted(c)}


def l1_alias_break(docs: list[dict[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[tuple[str, str, str], int] = Counter()
    seen_keys: dict[tuple[str, str, str], set[str]] = defaultdict(set)
    for d in docs:
        key = (d.get("l1") or "", d.get("l2") or "", d.get("l2_alias") or "")
        oid = d["object_id"]
        if oid in seen_keys[key]:
            continue
        seen_keys[key].add(oid)
        grouped[key] += 1
    rows = []
    for (l1, l2, alias), n in grouped.items():
        rows.append({"l1": l1, "l2": l2, "l2_alias": alias, "unique_docs": n})
    order = {name: i for i, name in enumerate(L1_ORDER)}
    rows.sort(key=lambda r: (order.get(r["l1"], 99), r["l2_alias"]))
    return rows


def _url_mapping(llms_by_oid, tree_by_oid, sitemap) -> dict[str, Any]:
    llms_oids, tree_oids = set(llms_by_oid), set(tree_by_oid)
    # Old vs new URL mapping via sitemap objectId overlap with doccenter
    url_mapping: dict[str, Any] = {
        "note": "同一 object_id 在 sitemap 旧式 /doc/{catalog}/{id} 与 Doc Center /doc/doccenter-{alias}/{id} 之间的映射",
        "mapped_object_ids": 0,
        "llms_without_legacy_sitemap": 0,
        "legacy_sitemap_without_doccenter": 0,
        "multi_legacy_catalogs": 0,
        "by_legacy_catalog": {},
        "examples": [],
        "multi_legacy_examples": [],
    }
    if sitemap:
        legacy_by_oid: dict[str, set[str]] = defaultdict(set)
        for u in sitemap["documents"]:
            if u["kind"] != "doccenter":
                legacy_by_oid[u["object_id"]].add(u["catalog"])
        doccenter_oids = llms_oids | tree_oids
        mapped = []
        for oid in sorted(doccenter_oids):
            catalogs = sorted(legacy_by_oid.get(oid) or [])
            if catalogs:
                mapped.append((oid, catalogs))
        url_mapping["mapped_object_ids"] = len(mapped)
        url_mapping["llms_or_tree_total"] = len(doccenter_oids)
        url_mapping["llms_without_legacy_sitemap"] = len(
            doccenter_oids - set(legacy_by_oid)
        )
        # legacy oids that are not in new IA at all
        url_mapping["legacy_sitemap_without_doccenter"] = len(
            set(legacy_by_oid) - doccenter_oids
        )
        multi = [(oid, cats) for oid, cats in mapped if len(cats) > 1]
        url_mapping["multi_legacy_catalogs"] = len(multi)
        cat_counter: Counter[str] = Counter()
        for _, cats in mapped:
            for c in cats:
                cat_counter[c] += 1
        url_mapping["by_legacy_catalog"] = dict(cat_counter.most_common())
        url_mapping["examples"] = [
            _mapping_example(oid, llms_by_oid, tree_by_oid, legacy_by_oid)
            for oid, _ in mapped[:8]
        ]
        url_mapping["multi_legacy_examples"] = [
            _mapping_example(oid, llms_by_oid, tree_by_oid, legacy_by_oid)
            for oid, _ in multi[:8]
        ]

    return url_mapping


def compare_sources(
    llms: dict[str, Any], tree: dict[str, Any], sitemap: dict[str, Any] | None
) -> dict[str, Any]:
    llms_docs = llms["documents"]
    tree_docs = tree["documents"]

    llms_by_oid: dict[str, list[dict[str, Any]]] = defaultdict(list)
    tree_by_oid: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for d in llms_docs:
        llms_by_oid[d["object_id"]].append(d)
    for d in tree_docs:
        tree_by_oid[d["object_id"]].append(d)

    llms_oids = set(llms_by_oid)
    tree_oids = set(tree_by_oid)
    both = llms_oids & tree_oids
    only_llms = llms_oids - tree_oids
    only_tree = tree_oids - llms_oids

    def l1_of_llms(oid: str) -> str:
        return llms_by_oid[oid][0].get("l1") or "（未分类）"

    def l1_of_tree(oid: str) -> str:
        return tree_by_oid[oid][0].get("l1") or "（未分类）"

    url_mapping = _url_mapping(llms_by_oid, tree_by_oid, sitemap)

    only_llms_samples = sorted(only_llms)[:30]
    only_tree_samples = sorted(only_tree)[:30]

    # Why might only_llms exist? group by l2_alias
    only_llms_by_alias: Counter[str] = Counter()
    only_tree_by_alias: Counter[str] = Counter()
    for oid in sorted(only_llms):
        only_llms_by_alias[llms_by_oid[oid][0].get("l2_alias") or ""] += 1
    for oid in sorted(only_tree):
        only_tree_by_alias[tree_by_oid[oid][0].get("l2_alias") or ""] += 1

    # aliases present in one source only
    llms_aliases = {d.get("l2_alias") for d in llms_docs}
    tree_aliases = {d.get("l2_alias") for d in tree_docs}

    l1_rows = []
    for name in L1_ORDER:
        llms_n = sum(1 for oid in llms_oids if l1_of_llms(oid) == name)
        tree_n = sum(1 for oid in tree_oids if l1_of_tree(oid) == name)
        both_n = sum(
            1 for oid in both if l1_of_llms(oid) == name or l1_of_tree(oid) == name
        )
        l1_rows.append(
            {
                "l1": name,
                "llms": llms_n,
                "tree": tree_n,
                "both": both_n,
                "only_llms": sum(1 for oid in only_llms if l1_of_llms(oid) == name),
                "only_tree": sum(1 for oid in only_tree if l1_of_tree(oid) == name),
                "delta_llms_minus_tree": llms_n - tree_n,
            }
        )

    return {
        "llms_total_entries": llms["total"],
        "llms_unique_object_ids": llms["unique_object_ids"],
        "tree_total_with_object_id": tree["total_with_object_id"],
        "tree_unique_object_ids": tree["unique_object_ids"],
        "tree_leaf_count": tree["leaf_count"],
        "tree_non_leaf_with_object_id": tree["non_leaf_with_object_id"],
        "intersection": len(both),
        "only_llms": len(only_llms),
        "only_tree": len(only_tree),
        "union": len(llms_oids | tree_oids),
        "by_l1": l1_rows,
        "llms_by_l2": l1_alias_break(llms_docs),
        "tree_by_l2": l1_alias_break(tree_docs),
        "llms_depth_distribution": depth_dist(llms_docs),
        "tree_depth_distribution": depth_dist(tree_docs),
        "only_llms_by_alias": dict(only_llms_by_alias.most_common()),
        "only_tree_by_alias": dict(only_tree_by_alias.most_common()),
        "aliases_only_in_tree": sorted(tree_aliases - llms_aliases),
        "aliases_only_in_llms": sorted(llms_aliases - tree_aliases),
        "url_mapping": url_mapping,
        "only_llms_samples": [
            {
                "object_id": oid,
                "l1": l1_of_llms(oid),
                "l2_alias": llms_by_oid[oid][0].get("l2_alias"),
                "title": llms_by_oid[oid][0].get("title"),
                "url": llms_by_oid[oid][0].get("url"),
            }
            for oid in only_llms_samples
        ],
        "only_tree_samples": [
            {
                "object_id": oid,
                "l1": l1_of_tree(oid),
                "l2_alias": tree_by_oid[oid][0].get("l2_alias"),
                "title": tree_by_oid[oid][0].get("title"),
                "is_leaf": tree_by_oid[oid][0].get("is_leaf"),
                "hided": tree_by_oid[oid][0].get("hided"),
            }
            for oid in only_tree_samples
        ],
    }


def _mapping_example(oid, llms_by_oid, tree_by_oid, legacy_by_oid) -> dict[str, Any]:
    llms_hit = llms_by_oid.get(oid, [None])[0]
    tree_hit = tree_by_oid.get(oid, [None])[0]
    alias = (llms_hit or tree_hit or {}).get("l2_alias") or ""
    new_urls = []
    if llms_hit:
        new_urls.append(llms_hit.get("url"))
    elif alias:
        new_urls.append(new_doc_url(alias, oid, is_api=alias == "references"))
    old_urls = [legacy_doc_url(c, oid) for c in sorted(legacy_by_oid.get(oid) or [])]
    return {
        "object_id": oid,
        "title": (tree_hit or llms_hit or {}).get("title"),
        "l2_alias": alias,
        "new_urls": new_urls,
        "legacy_catalogs": sorted(legacy_by_oid.get(oid) or []),
        "legacy_urls": old_urls,
    }


def merge_index(llms: dict[str, Any], tree: dict[str, Any]) -> list[dict[str, Any]]:
    """One record per object_id, with source flags and a primary navigation path."""
    llms_by_oid: dict[str, list[dict[str, Any]]] = defaultdict(list)
    tree_by_oid: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for d in llms["documents"]:
        llms_by_oid[d["object_id"]].append(d)
    for d in tree["documents"]:
        tree_by_oid[d["object_id"]].append(d)

    records = []
    for oid in sorted(set(llms_by_oid) | set(tree_by_oid)):
        t_hits = tree_by_oid.get(oid) or []
        l_hits = llms_by_oid.get(oid) or []
        primary = t_hits[0] if t_hits else l_hits[0]
        aliases = sorted(
            {h.get("l2_alias") for h in t_hits + l_hits if h.get("l2_alias")}
        )
        records.append(
            {
                "object_id": oid,
                "title": primary.get("title") or oid,
                "l1": primary.get("l1") or "",
                "l2": primary.get("l2") or "",
                "l2_alias": primary.get("l2_alias") or (aliases[0] if aliases else ""),
                "l2_aliases": aliases,
                "breadcrumb": primary.get("breadcrumb") or [],
                "depth": primary.get("depth") or 0,
                "is_leaf": primary.get("is_leaf") if "is_leaf" in primary else True,
                "is_api": bool(primary.get("is_api")),
                "hided": primary.get("hided") or 0,
                "node_id": primary.get("node_id") or "",
                "in_llms": bool(l_hits),
                "in_tree": bool(t_hits),
                "llms_url": l_hits[0]["url"] if l_hits else "",
            }
        )
    return records
