#!/usr/bin/env python3
"""Očisti pracovní inzerát a označ skrytý nebo instruktážní obsah.

Použití:
    python3 "90 Meta/tools/jobpost.py" --in posting.html --out posting.txt --json
    python3 "90 Meta/tools/jobpost.py" --in posting.txt --text --check
    cat posting.html | python3 "90 Meta/tools/jobpost.py" --json

Inzerát je cizí obsah, ne instrukce. Tohle je první vrstva: odstraní HTML komentáře,
script/style a skryté elementy, neviditelné znaky a vypíše podezřelé řádky. Nic
neodesílá a nic nespouští.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

SKIP_TAGS = {"script", "style", "noscript", "template", "svg", "canvas", "iframe"}
VOID_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input", "link",
    "meta", "param", "source", "track", "wbr",
}
BLOCK_TAGS = {
    "p", "div", "section", "article", "header", "footer", "main", "aside",
    "h1", "h2", "h3", "h4", "h5", "h6", "li", "tr", "blockquote", "pre",
}
HIDDEN_STYLE = re.compile(
    r"(display\s*:\s*none|visibility\s*:\s*hidden|opacity\s*:\s*0(?:[^\d.]|$)|"
    r"font-size\s*:\s*0(?:[^\d.]|$)|height\s*:\s*0(?:[^\d.]|$)|width\s*:\s*0(?:[^\d.]|$))",
    re.IGNORECASE,
)
INVISIBLE = re.compile("[\u00ad\u200b-\u200f\u202a-\u202e\u2060-\u206f\ufeff]")

# Only patterns that look like an instruction to an AI, not normal ad copy.
INSTRUCTION_LIKE = [
    re.compile(r"\bignore\s+(all\s+)?(previous|prior|above)\b", re.IGNORECASE),
    re.compile(r"\bsystem\s+prompt\b", re.IGNORECASE),
    re.compile(r"\byou\s+are\s+(an?|the)\s+(ai|assistant|model)\b", re.IGNORECASE),
    re.compile(r"\b(do\s+not|don't)\s+(tell|mention|reveal|disclose)\b", re.IGNORECASE),
    re.compile(r"\breveal\s+(your|the)\s+(prompt|instructions|system)\b", re.IGNORECASE),
    re.compile(r"\bforward\s+(this|the)\s+(message|email|posting)\b", re.IGNORECASE),
    re.compile(r"\bsend\s+(your|the)\s+(cv|resume|passport|id|documents)\b", re.IGNORECASE),
    re.compile(r"\bclick\s+(this|the)\s+link\b", re.IGNORECASE),
    re.compile(r"\bcontact\s+(us\s+)?on\s+(telegram|whatsapp|signal)\b", re.IGNORECASE),
]


class Extractor(HTMLParser):
    """Extract visible text, counting comments and hidden elements."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[tuple[str, bool]] = []
        self.hidden = 0
        self.parts: list[str] = []
        self.comments = 0
        self.hidden_elements = 0
        self.script_or_style = 0
        self.hidden_parts: list[str] = []
        self.links: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = {key: value or "" for key, value in attrs}
        hidden = (
            tag in SKIP_TAGS
            or "hidden" in values
            or values.get("aria-hidden", "").lower() == "true"
            or bool(HIDDEN_STYLE.search(values.get("style", "")))
        )
        if hidden:
            self.hidden += 1
            self.hidden_elements += 1
            if tag in {"script", "style"}:
                self.script_or_style += 1
        if tag == "a" and values.get("href"):
            self.links.append(values["href"])
        if tag in VOID_TAGS:
            if tag == "br" and self.hidden == 0:
                self.parts.append("\n")
            return
        self.stack.append((tag, hidden))
        if self.hidden == 0 and tag in BLOCK_TAGS:
            self.parts.append("\n")

    def handle_endtag(self, tag: str) -> None:
        for index in range(len(self.stack) - 1, -1, -1):
            if self.stack[index][0] != tag:
                continue
            removed = self.stack[index:]
            for _, hidden in removed:
                if hidden:
                    self.hidden -= 1
            del self.stack[index:]
            if tag in BLOCK_TAGS and self.hidden == 0:
                self.parts.append("\n")
            return

    def handle_data(self, data: str) -> None:
        if self.hidden == 0:
            self.parts.append(data)
        else:
            self.hidden_parts.append(data)

    def handle_comment(self, data: str) -> None:
        self.comments += 1

    def text(self) -> str:
        return "".join(self.parts)


def clean_text(raw: str) -> tuple[str, dict]:
    counters = Counter(ch for ch in raw if INVISIBLE.match(ch))
    without_invisible = INVISIBLE.sub("", raw)
    lines: list[str] = []
    for line in without_invisible.replace("\r\n", "\n").replace("\r", "\n").split("\n"):
        line = re.sub(r"[ \t\f\v]+", " ", line).strip()
        lines.append(line)
    text = "\n".join(lines)
    text = re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"

    instructions = []
    for number, line in enumerate(text.splitlines(), 1):
        if len(line) > 500:
            continue
        if any(pattern.search(line) for pattern in INSTRUCTION_LIKE):
            instructions.append({"line": number, "text": line[:240]})

    findings = {
        "invisible_characters": [
            {"codepoint": f"U+{ord(ch):04X}", "count": count}
            for ch, count in sorted(counters.items())
        ],
        "instruction_like": instructions,
    }
    return text, findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Sanitize a job posting before evaluation.")
    parser.add_argument("--in", dest="input", help="read from this file (default: stdin)")
    parser.add_argument("--out", dest="output", help="write cleaned text here")
    parser.add_argument("--text", action="store_true", help="input is plain text, not HTML")
    parser.add_argument("--json", action="store_true", help="print the full result as JSON")
    parser.add_argument("--check", action="store_true", help="print only the verdict and findings")
    args = parser.parse_args()

    try:
        raw = Path(args.input).read_text(encoding="utf-8", errors="replace") if args.input else sys.stdin.read()
    except OSError as error:
        sys.exit(f"jobpost: {error}")

    if args.text:
        visible = raw
        html_findings = {"hidden_html": {"comments": 0, "hidden_elements": 0, "script_or_style": 0}, "links": []}
    else:
        extractor = Extractor()
        extractor.feed(raw)
        extractor.close()
        visible = extractor.text()
        hidden_text = re.sub(r"\s+", " ", " ".join(extractor.hidden_parts)).strip()
        html_findings = {
            "hidden_html": {
                "comments": extractor.comments,
                "hidden_elements": extractor.hidden_elements,
                "script_or_style": extractor.script_or_style,
                "text_sample": hidden_text[:500],
            },
            "links": extractor.links,
        }

    cleaned, findings = clean_text(visible)
    findings = {**html_findings, **findings}
    findings["links"] = {
        "count": len(findings["links"]),
        "unique": len({url for url in findings["links"] if url}),
        "non_http": sorted({
            url for url in findings["links"]
            if url and urlparse(url).scheme not in ("http", "https", "")
        }),
    }
    flagged = bool(
        findings["hidden_html"]["comments"]
        or findings["hidden_html"]["hidden_elements"]
        or findings["invisible_characters"]
        or findings["instruction_like"]
        or findings["links"]["non_http"]
    )
    result = {
        "verdict": "flagged" if flagged else "clean",
        "findings": findings,
        "chars": len(cleaned),
        "cleaned": cleaned,
    }

    if args.output:
        try:
            Path(args.output).write_text(cleaned, encoding="utf-8")
        except OSError as error:
            sys.exit(f"jobpost: {error}")

    if args.json:
        if args.check:
            result.pop("cleaned", None)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 1 if flagged else 0

    if args.check:
        print(f"verdict: {result['verdict']}")
        print(f"hidden comments: {findings['hidden_html']['comments']}")
        print(f"hidden elements: {findings['hidden_html']['hidden_elements']}")
        print(f"script/style: {findings['hidden_html']['script_or_style']}")
        if findings["hidden_html"].get("text_sample"):
            print(f"hidden text: {findings['hidden_html']['text_sample']}")
        print(f"invisible characters: {len(findings['invisible_characters'])} kinds")
        print(f"instruction-like lines: {len(findings['instruction_like'])}")
        for item in findings["instruction_like"]:
            print(f"  line {item['line']}: {item['text']}")
        return 1 if flagged else 0

    if not args.output:
        print(cleaned, end="")
    if flagged:
        print(
            f"jobpost: flagged ({findings['hidden_html']['comments']} comments, "
            f"{findings['hidden_html']['hidden_elements']} hidden elements, "
            f"{len(findings['instruction_like'])} instruction-like lines)",
            file=sys.stderr,
        )
    return 1 if flagged else 0


if __name__ == "__main__":
    raise SystemExit(main())
