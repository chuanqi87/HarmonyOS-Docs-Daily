"""Translate fetch targets into public document API requests."""

from __future__ import annotations

from typing import Any

from ..http import http_post_json
from ..urls import normalize_object_id
from .targets import FetchTarget


def extract_content(value: dict[str, Any]) -> tuple[str, str]:
    def first_string(record: dict[str, Any], keys: tuple[str, ...]) -> str:
        return next(
            (record[k] for k in keys if isinstance(record.get(k), str) and record[k]),
            "",
        )

    title = first_string(value, ("title", "docTitle", "name"))
    content = value.get("content")
    html = ""
    if isinstance(content, dict):
        html = first_string(content, ("content", "html"))
        title = title or first_string(content, ("title",))
    elif isinstance(content, str):
        html = content
    if not html:
        html = first_string(value, ("htmlContent", "html", "documentContent"))
    return title, html


def summarize_value(obj: Any, max_str: int = 160) -> Any:
    if isinstance(obj, dict):
        out = {}
        for k, v in obj.items():
            if k in {"content", "html", "htmlContent"} and isinstance(v, (str, dict)):
                if isinstance(v, str):
                    out[k] = f"<stripped {len(v)} chars>"
                else:
                    out[k] = summarize_value(v, max_str)
            else:
                out[k] = summarize_value(v, max_str)
        return out
    if isinstance(obj, list):
        if len(obj) > 40:
            return [summarize_value(x, max_str) for x in obj[:20]] + [
                f"... <{len(obj)} items>"
            ]
        return [summarize_value(x, max_str) for x in obj]
    if isinstance(obj, str) and len(obj) > max_str:
        return obj[:max_str] + f"... <{len(obj)} chars>"
    return obj


def fetch_document(target: FetchTarget) -> dict[str, Any]:
    """Fetch one document via getCenterDocument or getDocumentById."""
    oid = normalize_object_id(target.object_id)
    if target.l2_alias:
        body = {
            "centerPrefix": "doccenter",
            "language": "cn",
            "level2NodeAlias": target.l2_alias,
            "isApi": 1 if (target.is_api or target.l2_alias == "references") else 0,
            "fileName": oid,
        }
        res = http_post_json("getCenterDocument", body, timeout=25)
        api = "getCenterDocument"
    elif target.catalog_name:
        body = {
            "objectId": oid,
            "version": "",
            "catalogName": target.catalog_name,
            "language": "cn",
        }
        res = http_post_json("getDocumentById", body, timeout=25)
        api = "getDocumentById"
    else:
        return {
            "ok": False,
            "error": "missing l2_alias and catalog_name",
            "http_status": None,
            "api": None,
        }

    result: dict[str, Any] = {
        "ok": False,
        "api": api,
        "request": body,
        "http_status": res.http_status,
        "elapsed_s": res.elapsed_s,
        "bytes": res.bytes,
        "error": res.error,
    }
    if not res.ok or not isinstance(res.body, dict):
        return result
    if res.body.get("code") not in (0, "0"):
        result["error"] = f"api code={res.body.get('code')} {res.body.get('message')}"
        result["body_summary"] = summarize_value(res.body)
        return result
    value = res.body.get("value") or {}
    if not isinstance(value, dict):
        result["error"] = "Document API returned an invalid value"
        return result
    title, html = extract_content(value)
    if not html.strip():
        result["error"] = "Document API returned empty content"
        return result
    result.update(
        {
            "ok": True,
            "title": title or target.title,
            "html": html,
            "value": value,
        }
    )
    return result
