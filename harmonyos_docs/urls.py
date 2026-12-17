"""Normalize source document identities and source URLs."""

import re

from .sources import DOC_BASE

DOC_URL_RE = re.compile(
    r"^https?://developer\.huawei\.com/consumer/(?:cn|en)/doc/([^?#]+)",
    re.IGNORECASE,
)
LOCSTORE_DOC_RE = re.compile(
    r"^/consumer/(?:cn|en)/doc/([^?#]+)",
    re.IGNORECASE,
)


def normalize_object_id(value: str | None) -> str:
    if not value:
        return ""
    value = value.strip()
    value = value.removesuffix(".md")
    return value.strip("/")


def parse_doc_path(path: str) -> tuple[str, str, str | None]:
    """Split a /doc/{catalog}/.../{file} path.

    Returns (catalog_or_alias_key, object_id, kind) where kind is
    'doccenter' or 'legacy' or 'unknown'.
    """
    path = path.strip().lstrip("/")
    path = path.removesuffix(".md")
    parts = [p for p in path.split("/") if p]
    if not parts:
        return "", "", "unknown"
    # doccenter-references/api/{fileName}
    if parts[0].startswith("doccenter-"):
        alias = parts[0][len("doccenter-") :]
        oid = parts[-1]
        return alias, normalize_object_id(oid), "doccenter"
    catalog = parts[0]
    oid = parts[-1]
    return catalog, normalize_object_id(oid), "legacy"


def parse_doc_url(url: str) -> tuple[str, str, str | None] | None:
    if not url:
        return None
    url = url.strip()
    m = DOC_URL_RE.match(url)
    if m:
        return parse_doc_path(m.group(1))
    m = LOCSTORE_DOC_RE.match(url)
    if m:
        return parse_doc_path(m.group(1))
    if url.startswith("/doc/"):
        return parse_doc_path(url[len("/doc/") :])
    return None


def new_doc_url(alias: str, object_id: str, is_api: bool = False) -> str:
    oid = normalize_object_id(object_id)
    if is_api or alias == "references":
        return f"{DOC_BASE}/doccenter-references/api/{oid}"
    return f"{DOC_BASE}/doccenter-{alias}/{oid}"


def legacy_doc_url(catalog: str, object_id: str) -> str:
    return f"{DOC_BASE}/{catalog}/{normalize_object_id(object_id)}"
