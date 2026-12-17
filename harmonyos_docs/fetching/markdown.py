"""Lightweight HTML conversion; original HTML remains the authoritative copy."""

import re
from html.parser import HTMLParser

from ..content import strip_cdn_signatures


class _MarkdownParser(HTMLParser):
    BLOCKS = frozenset({"p", "div", "tr", "li", "table", "ul", "ol"})
    HEADINGS = frozenset({"h1", "h2", "h3", "h4", "h5", "h6"})

    def __init__(self, fence: str) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.skip = 0
        self.in_pre = False
        self.pre_language = ""
        self.pre_parts: list[str] = []
        self.hrefs: list[str] = []
        self.fence = fence

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if tag in {"script", "style"}:
            self.skip += 1
        if self.skip:
            return
        if tag == "pre":
            self.in_pre = True
            self.pre_parts = []
            self.pre_language = self._language(values.get("class"))
            return
        if self.in_pre:
            if tag == "code" and not self.pre_language:
                self.pre_language = self._language(values.get("class"))
            if tag == "br":
                self.pre_parts.append("\n")
            return
        if tag in self.BLOCKS | self.HEADINGS or tag == "br":
            self.parts.append("\n")
        if tag in self.HEADINGS:
            self.parts.append("#" * int(tag[1]) + " ")
        if tag == "li":
            self.parts.append("- ")
        if tag == "code":
            self.parts.append("`")
        if tag == "a":
            self.hrefs.append(values.get("href") or "")
            self.parts.append("[")
        if tag == "img":
            src = strip_cdn_signatures(values.get("src") or "")
            self.parts.append(f"![{values.get('alt') or 'image'}]({src})")
        if tag in {"td", "th"}:
            self.parts.append(" | ")

    @staticmethod
    def _language(classes: str | None) -> str:
        values = (classes or "").split()
        language = next((v for v in values if v.startswith("language-")), "")
        return (language or (values[0] if values else "")).removeprefix("language-")

    def handle_endtag(self, tag: str) -> None:
        if tag in {"script", "style"}:
            self.skip = max(0, self.skip - 1)
            return
        if self.skip:
            return
        if tag == "pre" and self.in_pre:
            body = "".join(self.pre_parts).strip("\n")
            self.parts.append(
                f"\n{self.fence}{self.pre_language}\n{body}\n{self.fence}\n"
            )
            self.in_pre = False
            return
        if self.in_pre:
            return
        if tag == "code":
            self.parts.append("`")
        if tag == "a" and self.hrefs:
            self.parts.append(f"]({self.hrefs.pop()})")
        if tag in self.BLOCKS | self.HEADINGS:
            self.parts.append("\n")

    def handle_data(self, data: str) -> None:
        if not self.skip:
            (self.pre_parts if self.in_pre else self.parts).append(data)


def html_to_markdown(html: str) -> str:
    fence_length = max(
        (len(m.group()) + 1 for m in re.finditer(r"`{3,}", html)), default=3
    )
    parser = _MarkdownParser("`" * fence_length)
    parser.feed(html)
    parser.close()
    return "".join(parser.parts).strip()
