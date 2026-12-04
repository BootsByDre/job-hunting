#!/usr/bin/env python3
"""Convert restricted Markdown into Google Docs API batchUpdate requests.

The Docs API places text and formatting by character position (UTF-16 code
units), which is error-prone to compute by hand. This script does it: write
the content as Markdown, run the script, and pass the JSON it prints as the
`requests` of a single Docs `update_doc` call.

Supported Markdown, one construct per line:
    ## Heading            -> Heading 2
    ### Heading           -> Heading 3
    - item  /  * item     -> bulleted list item (nesting is flattened)
    any other line        -> normal paragraph
    blank lines           -> ignored (paragraph spacing comes from styles)
Inline, anywhere in a line:
    [text](https://url)   -> link
    **text**              -> bold

Usage:
    md_to_docs.py --tab-id TAB_ID [--index 1] < audit.md > requests.json

The content is inserted at --index (default 1, the start of an empty tab's
body). The output is a JSON array: one insertText, then paragraph and text
styles. The insert comes first and all later requests only restyle, so the
positions stay valid.
"""

import argparse
import json
import re
import sys

INLINE = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)|\*\*(.+?)\*\*")


def u16len(s: str) -> int:
    return len(s.encode("utf-16-le")) // 2


def parse_inline(line: str):
    """Return (plain_text, [(start, end, kind, value)]) with offsets in UTF-16 units."""
    out, spans, pos, cursor = [], [], 0, 0
    for m in INLINE.finditer(line):
        before = line[cursor:m.start()]
        out.append(before)
        pos += u16len(before)
        if m.group(1) is not None:
            text, inner = m.group(1), []
            spans.append((pos, pos + u16len(text), "link", m.group(2)))
        else:
            # Bold text may contain links, so parse its contents too.
            text, inner = parse_inline(m.group(3))
            spans.append((pos, pos + u16len(text), "bold", None))
        spans.extend((pos + s, pos + e, k, v) for s, e, k, v in inner)
        out.append(text)
        pos += u16len(text)
        cursor = m.end()
    out.append(line[cursor:])
    return "".join(out), spans


def build(markdown: str, tab_id: str, index: int = 1):
    paragraphs = []  # (kind, plain, spans)
    for raw in markdown.splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith("### "):
            kind, line = "HEADING_3", line[4:]
        elif line.startswith("## "):
            kind, line = "HEADING_2", line[3:]
        elif line.startswith(("- ", "* ")):
            kind, line = "BULLET", line[2:]
        else:
            kind = "NORMAL_TEXT"
        plain, spans = parse_inline(line)
        paragraphs.append((kind, plain, spans))

    if not paragraphs:
        return []

    def rng(start, end):
        return {"startIndex": start, "endIndex": end, "tabId": tab_id}

    text = "".join(p + "\n" for _, p, _ in paragraphs)
    requests = [{"insertText": {"location": {"index": index, "tabId": tab_id}, "text": text}}]
    total_end = index + u16len(text)

    # Reset everything to normal text first, so nothing inherits a heading style.
    requests.append({"updateParagraphStyle": {
        "range": rng(index, total_end),
        "paragraphStyle": {"namedStyleType": "NORMAL_TEXT"},
        "fields": "namedStyleType"}})

    text_styles, bullet_runs = [], []
    pos, run_start = index, None
    for kind, plain, spans in paragraphs:
        start, end = pos, pos + u16len(plain) + 1  # +1 for the newline
        if kind.startswith("HEADING"):
            requests.append({"updateParagraphStyle": {
                "range": rng(start, end),
                "paragraphStyle": {"namedStyleType": kind},
                "fields": "namedStyleType"}})
        if kind == "BULLET":
            run_start = start if run_start is None else run_start
        elif run_start is not None:
            bullet_runs.append((run_start, start))
            run_start = None
        for s, e, skind, value in spans:
            style, fields = ({"link": {"url": value}}, "link") if skind == "link" else ({"bold": True}, "bold")
            text_styles.append({"updateTextStyle": {
                "range": rng(start + s, start + e), "textStyle": style, "fields": fields}})
        pos = end
    if run_start is not None:
        bullet_runs.append((run_start, pos))

    for s, e in bullet_runs:
        requests.append({"createParagraphBullets": {
            "range": rng(s, e), "bulletPreset": "BULLET_DISC_CIRCLE_SQUARE"}})
    requests.extend(text_styles)
    return requests


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--tab-id", required=True)
    ap.add_argument("--index", type=int, default=1)
    args = ap.parse_args()
    json.dump(build(sys.stdin.read(), args.tab_id, args.index), sys.stdout, indent=1)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
