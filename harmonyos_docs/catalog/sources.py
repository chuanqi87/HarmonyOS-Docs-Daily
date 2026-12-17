"""Download official source indexes into an explicitly selected cache."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from ..clock import iso_shanghai
from ..files import atomic_write_text, dump_json
from ..http import http_get, http_post_json
from ..sources import LLMS_INDEX_URL, SITEMAP_URL


def fetch_llms(dest_dir: Path, sleep_s: float = 0.35) -> dict[str, Any]:
    """Download the official llms.txt index and all child files."""
    import time

    dest_dir.mkdir(parents=True, exist_ok=True)
    index_res = http_get(LLMS_INDEX_URL, timeout=45)
    if not index_res.ok or not index_res.text:
        raise RuntimeError(
            f"failed to download llms.txt: {index_res.http_status} {index_res.error}"
        )
    (dest_dir / "llms.txt").write_text(index_res.text, encoding="utf-8")

    child_urls = list(
        dict.fromkeys(
            re.findall(
                r"https://developer\.huawei\.com/consumer/cn/llms/docs-[a-z0-9\-]+\.txt",
                index_res.text,
            )
        )
    )
    if not child_urls:
        raise RuntimeError("llms.txt contains no child indexes")
    children: list[dict[str, Any]] = []
    for url in child_urls:
        time.sleep(sleep_s)
        name = url.rsplit("/", 1)[-1]
        res = http_get(url, timeout=60)
        info = {
            "file": name,
            "url": url,
            "ok": res.ok,
            "http_status": res.http_status,
            "bytes": res.bytes,
            "elapsed_s": res.elapsed_s,
        }
        if res.ok and res.text:
            (dest_dir / name).write_text(res.text, encoding="utf-8")
            info["chars"] = len(res.text)
        else:
            info["error"] = res.error
        children.append(info)

    failed = [c for c in children if not c["ok"] or not c.get("chars")]
    if failed:
        raise RuntimeError(
            f"failed to download {len(failed)} llms child files: {failed}"
        )

    return {
        "index_url": LLMS_INDEX_URL,
        "index_bytes": index_res.bytes,
        "index_elapsed_s": index_res.elapsed_s,
        "child_count": len(children),
        "children": children,
        "fetched_at": iso_shanghai(),
    }


def fetch_full_catalog_tree(dest: Path, timeout: int = 120) -> dict[str, Any]:
    res = http_post_json(
        "getCenterFullCatalogTree",
        {"centerPrefix": "doccenter", "language": "cn"},
        timeout=timeout,
    )
    if not res.ok or not isinstance(res.body, dict):
        raise RuntimeError(
            f"getCenterFullCatalogTree failed: HTTP {res.http_status} {res.error}"
        )
    if res.body.get("code") not in (0, "0", None):
        raise RuntimeError(
            f"getCenterFullCatalogTree API code={res.body.get('code')} {res.body.get('message')}"
        )

    dump_json(dest, res.body)

    return {
        "http_status": res.http_status,
        "bytes": res.bytes,
        "elapsed_s": res.elapsed_s,
        "code": res.body.get("code"),
        "saved_to": str(dest),
        "fetched_at": iso_shanghai(),
    }


def fetch_sitemap(path: Path) -> None:
    result = http_get(SITEMAP_URL, timeout=90)
    if not result.ok or not result.text:
        raise RuntimeError(
            f"Sitemap download failed: HTTP {result.http_status} {result.error}"
        )
    atomic_write_text(path, result.text)
