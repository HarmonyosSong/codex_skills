#!/usr/bin/env python3
"""
Fetch and extract main article text from HarmonyOS docs.

Examples:
  python3 scripts/fetch_harmonyos_doc.py --preset intro --output /tmp/arkts_intro.txt
  python3 scripts/fetch_harmonyos_doc.py --preset style --output /tmp/arkts_style.txt
  python3 scripts/fetch_harmonyos_doc.py --url https://example.com --output /tmp/doc.txt
  python3 scripts/fetch_harmonyos_doc.py --html-file ./page.html --output /tmp/doc.txt
"""

from __future__ import annotations

import argparse
import html as html_lib
import re
import sys
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

PRESETS = {
    "intro": "https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/introduction-to-arkts",
    "style": "https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/arkts-coding-style-guide",
}

SKIP_TAGS = {"script", "style", "noscript"}
LINE_BREAK_TAGS = {"br"}
LINE_BREAK_END_TAGS = {
    "p",
    "li",
    "h1",
    "h2",
    "h3",
    "h4",
    "h5",
    "h6",
    "div",
    "section",
    "article",
    "main",
    "tr",
}
CANDIDATE_TAGS = {"article", "main", "section", "div", "body"}
KEYWORDS = {
    "article",
    "content",
    "main",
    "body",
    "doc",
    "text",
    "detail",
    "guide",
}


class ContentExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.skip_depth = 0
        self.candidates: list[list[str]] = []
        self.candidate_stack: list[tuple[str, int]] = []
        self.all_chunks: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        if tag in SKIP_TAGS:
            self.skip_depth += 1
            return
        if self.skip_depth > 0:
            return

        attr_map = {name: (value or "") for name, value in attrs}
        if tag in CANDIDATE_TAGS and self._is_candidate(tag, attr_map):
            idx = len(self.candidates)
            self.candidates.append([])
            self.candidate_stack.append((tag, idx))

        if tag in LINE_BREAK_TAGS:
            self._append_break()

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag in SKIP_TAGS:
            if self.skip_depth > 0:
                self.skip_depth -= 1
            return
        if self.skip_depth > 0:
            return

        if tag in LINE_BREAK_END_TAGS:
            self._append_break()

        if self.candidate_stack and self.candidate_stack[-1][0] == tag:
            self.candidate_stack.pop()

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)

    def handle_data(self, data: str) -> None:
        if self.skip_depth > 0:
            return
        if not data.strip():
            return
        self._append_text(data)

    def _is_candidate(self, tag: str, attr_map: dict[str, str]) -> bool:
        if tag in {"article", "main", "body"}:
            return True
        haystack = f"{attr_map.get('id', '')} {attr_map.get('class', '')}".lower()
        return any(key in haystack for key in KEYWORDS)

    def _append_text(self, text: str) -> None:
        if self.candidate_stack:
            idx = self.candidate_stack[-1][1]
            self.candidates[idx].append(text)
        self.all_chunks.append(text)

    def _append_break(self) -> None:
        if self.candidate_stack:
            idx = self.candidate_stack[-1][1]
            self.candidates[idx].append("\n")
        self.all_chunks.append("\n")


def normalize_text(text: str) -> str:
    text = html_lib.unescape(text)
    text = re.sub(r"\r\n?", "\n", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n\s*\n+", "\n\n", text)
    return text.strip()


def score_text(text: str) -> int:
    return len(re.sub(r"\s+", "", text))


def extract_text_stdlib(raw_html: str) -> str:
    parser = ContentExtractor()
    parser.feed(raw_html)
    parser.close()

    best_text = ""
    best_score = 0
    for chunks in parser.candidates:
        text = normalize_text("".join(chunks))
        text_score = score_text(text)
        if text_score > best_score:
            best_text = text
            best_score = text_score

    if best_score >= 200:
        return best_text

    return normalize_text("".join(parser.all_chunks))


def extract_text(raw_html: str) -> str:
    try:
        from bs4 import BeautifulSoup  # type: ignore
    except Exception:
        return extract_text_stdlib(raw_html)

    soup = BeautifulSoup(raw_html, "html.parser")
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()

    main = soup.find("article") or soup.find("main")
    if not main:
        pattern = re.compile("|".join(sorted(KEYWORDS)))
        main = soup.find(attrs={"id": pattern}) or soup.find(attrs={"class": pattern})

    if main:
        text = main.get_text("\n", strip=True)
    else:
        text = soup.get_text("\n", strip=True)
    return normalize_text(text)


def fetch_url(url: str) -> str:
    req = urllib.request.Request(
        url, headers={"User-Agent": "Mozilla/5.0 (codex fetch_harmonyos_doc)"}
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        charset = resp.headers.get_content_charset() or "utf-8"
        return resp.read().decode(charset, errors="replace")


def read_file(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Fetch and extract HarmonyOS doc content."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--url", help="URL to fetch.")
    group.add_argument("--html-file", type=Path, help="Local HTML file to parse.")
    group.add_argument(
        "--preset",
        choices=sorted(PRESETS.keys()),
        help="Shortcut for official HarmonyOS docs.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="Write extracted text to this file (defaults to stdout).",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    if args.preset:
        url = PRESETS[args.preset]
        raw_html = fetch_url(url)
    elif args.url:
        raw_html = fetch_url(args.url)
    else:
        raw_html = read_file(args.html_file)

    extracted = extract_text(raw_html)
    if not extracted:
        print("[ERROR] No content extracted.", file=sys.stderr)
        return 1

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(extracted, encoding="utf-8")
    else:
        print(extracted)
    return 0


if __name__ == "__main__":
    sys.exit(main())
