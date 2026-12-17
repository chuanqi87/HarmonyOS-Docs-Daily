"""Stable content fingerprints independent of expiring CDN signatures."""

import hashlib
import re
from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse

CDN_SIGN_KEYS = {"HW-CC-KV", "HW-CC-Date", "HW-CC-Expire", "HW-CC-Sign"}


def strip_cdn_signatures(text: str) -> str:
    """Remove Huawei CDN signing query parameters before hashing content."""

    def _clean(match: re.Match[str]) -> str:
        url = match.group(0)
        return strip_cdn_url(url)

    return re.sub(r"https?://[^\s\"'<>]+", _clean, text)


def strip_cdn_url(url: str) -> str:
    try:
        parts = urlparse(url)
    except ValueError:
        return url
    if not parts.query:
        return url
    kept = [
        (k, v)
        for k, v in parse_qsl(parts.query, keep_blank_values=True)
        if k not in CDN_SIGN_KEYS
    ]
    return urlunparse(parts._replace(query=urlencode(kept, safe="")))


def content_hash(text: str) -> str:
    normalized = strip_cdn_signatures(text or "")
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()
