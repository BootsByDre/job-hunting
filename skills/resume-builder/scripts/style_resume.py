#!/usr/bin/env python3
"""Style a resume Google Doc so it reads well for people, not only for parsers.

The resume is first written as HTML (see ../templates/resume.md), which Drive
turns into a plain Google Doc. This script reads that doc, works out what each
paragraph is (name, contact line, section heading, company line, title line,
bullet, and so on), and prints the Docs API requests that style it. It only
changes formatting, never text, so it is also safe to run again on a resume
the user has edited.

Usage:
    style_resume.py doc.json [--tab-id t.0] > requests.json

doc.json is the output of the Docs connector's read_doc. Pass the JSON it
prints as the `requests` of one update_doc call, unchanged.
"""

import argparse
import json
import sys

FONT = "Lato"
BODY_PT = 10.5
SMALL_PT = 9.5
DESC_PT = 9
NAME_PT = 22
HEADING_PT = 13
COMPANY_PT = 11.5
MARGIN_PT = 43  # 0.6 inch
LINE_SPACING = 106  # percent
BULLET_GAP_PT = 1.5

INK = "#1f2328"
ACCENT = "#1f3a5f"
MUTED = "#5b6470"
LINK = "#1f5fa8"
RULE = "#b8c4d4"

SEPARATOR = " | "


def u16len(s: str) -> int:
    return len(s.encode("utf-16-le")) // 2


def rgb(hex_color: str) -> dict:
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return {"color": {"rgbColor": {"red": round(r, 4), "green": round(g, 4), "blue": round(b, 4)}}}


def pt(n) -> dict:
    return {"magnitude": n, "unit": "PT"}


def find_tab(data: dict):
    """Return (tab id, body content list) from read_doc output or a bare document."""
    doc = data.get("content", data)
    tabs = doc.get("tabs")
    if tabs:
        tab = tabs[0]
        return tab.get("tabProperties", {}).get("tabId"), tab["documentTab"]["body"]["content"]
    return None, doc["body"]["content"]


def read_paragraphs(body: list) -> list:
    paras = []
    for el in body:
        p = el.get("paragraph")
        if not p:
            continue
        runs = [e for e in p.get("elements", []) if "textRun" in e]
        text = "".join(r["textRun"]["content"] for r in runs)
        first = next((r for r in runs if r["textRun"]["content"].strip()), None)
        paras.append({
            "start": el["startIndex"],
            "end": el["endIndex"],
            "text": text.rstrip("\n"),
            "style": p.get("paragraphStyle", {}).get("namedStyleType", "NORMAL_TEXT"),
            "bullet": "bullet" in p,
            "bold_first": bool(first and first["textRun"].get("textStyle", {}).get("bold")),
            "links": [(r["startIndex"], r["endIndex"]) for r in runs
                      if r["textRun"].get("textStyle", {}).get("link")],
        })
    return paras


def classify(paras: list) -> list:
    """Give each non-empty paragraph a role. Empty paragraphs get None."""
    roles = [None] * len(paras)
    section = None
    seen = 0
    summary_first = True
    content = [i for i, p in enumerate(paras) if p["text"].strip()]
    for pos, i in enumerate(content):
        p = paras[i]
        nxt = paras[content[pos + 1]] if pos + 1 < len(content) else None
        if p["style"].startswith("HEADING"):
            roles[i] = "heading"
            section = p["text"].strip().lower()
            continue
        if section is None:
            roles[i] = "name" if seen == 0 else "contact"
            seen += 1
            continue
        if p["bullet"]:
            roles[i] = "bullet"
        elif section == "summary":
            roles[i] = "headline" if summary_first else "body"
            summary_first = False
        elif section == "experience":
            if p["bold_first"]:
                is_company = (nxt is not None and not nxt["bullet"] and not nxt["bold_first"]
                              and not nxt["style"].startswith("HEADING"))
                roles[i] = "company" if is_company else "title"
            else:
                roles[i] = "company_desc"
        elif section == "projects" and p["bold_first"]:
            roles[i] = "title"
        elif section == "skills" and ":" in p["text"]:
            roles[i] = "skill"
        else:
            roles[i] = "body"
    return roles


def text_style(start, end, tab, fields, **style):
    if end <= start:
        return None
    return {"updateTextStyle": {
        "range": {"startIndex": start, "endIndex": end, "tabId": tab},
        "textStyle": style, "fields": fields}}


def para_style(start, end, tab, fields, **style):
    return {"updateParagraphStyle": {
        "range": {"startIndex": start, "endIndex": end, "tabId": tab},
        "paragraphStyle": style, "fields": fields}}


def build_requests(data: dict, tab_id: str = None) -> list:
    found_tab, body = find_tab(data)
    tab = tab_id or found_tab
    paras = read_paragraphs(body)
    if not paras:
        return []
    roles = classify(paras)
    reqs = [{"updateDocumentStyle": {
        "documentStyle": {k: pt(MARGIN_PT) for k in ("marginTop", "marginBottom", "marginLeft", "marginRight")},
        "fields": "marginTop,marginBottom,marginLeft,marginRight",
        "tabId": tab}}]

    first, last = paras[0]["start"], paras[-1]["end"]
    # Baseline: one font, body size and color, no stray bold or italics, even spacing.
    reqs.append(text_style(first, last - 1, tab,
                           "weightedFontFamily,fontSize,foregroundColor,bold,italic",
                           weightedFontFamily={"fontFamily": FONT, "weight": 400},
                           fontSize=pt(BODY_PT), foregroundColor=rgb(INK), bold=False, italic=False))
    reqs.append(para_style(first, last, tab, "lineSpacing,spaceAbove,spaceBelow",
                           lineSpacing=LINE_SPACING, spaceAbove=pt(0), spaceBelow=pt(0)))

    prev = None
    for p, role in zip(paras, roles):
        s, e = p["start"], p["end"]
        te = e - 1  # text styles stop before the paragraph's newline
        if role == "name":
            reqs.append(text_style(s, te, tab, "fontSize,bold,foregroundColor",
                                   fontSize=pt(NAME_PT), bold=True, foregroundColor=rgb(ACCENT)))
            reqs.append(para_style(s, e, tab, "spaceBelow", spaceBelow=pt(2)))
        elif role == "contact":
            reqs.append(text_style(s, te, tab, "fontSize,foregroundColor",
                                   fontSize=pt(SMALL_PT), foregroundColor=rgb(MUTED)))
        elif role == "heading":
            reqs.append(text_style(s, te, tab, "fontSize,bold,foregroundColor",
                                   fontSize=pt(HEADING_PT), bold=True, foregroundColor=rgb(ACCENT)))
            reqs.append(para_style(s, e, tab, "spaceAbove,spaceBelow,keepWithNext,borderBottom",
                                   spaceAbove=pt(12), spaceBelow=pt(5), keepWithNext=True,
                                   borderBottom={"color": rgb(RULE), "width": pt(0.75),
                                                 "padding": pt(2), "dashStyle": "SOLID"}))
        elif role == "headline":
            reqs.append(text_style(s, te, tab, "bold", bold=True))
            reqs.append(para_style(s, e, tab, "spaceBelow", spaceBelow=pt(3)))
        elif role in ("company", "title"):
            size = COMPANY_PT if role == "company" else BODY_PT
            reqs.append(text_style(s, te, tab, "fontSize,bold", fontSize=pt(size), bold=True))
            cut = p["text"].find(SEPARATOR)
            if cut >= 0:
                reqs.append(text_style(s + u16len(p["text"][:cut]), te, tab, "bold,foregroundColor",
                                       bold=False, foregroundColor=rgb(MUTED)))
            # A title stacked right under another title (a promotion with shared
            # bullets) sits tight against it.
            above = 10 if role == "company" else (0 if prev == "title" else 6)
            reqs.append(para_style(s, e, tab, "spaceAbove,keepWithNext",
                                   spaceAbove=pt(above), keepWithNext=True))
        elif role == "company_desc":
            # Not italic: Google Docs PDF export drops spaces from italic Lato text,
            # which breaks parsing.
            reqs.append(text_style(s, te, tab, "fontSize,foregroundColor",
                                   fontSize=pt(DESC_PT), foregroundColor=rgb(MUTED)))
            reqs.append(para_style(s, e, tab, "keepWithNext", keepWithNext=True))
        elif role == "bullet":
            reqs.append(para_style(s, e, tab, "spaceBelow", spaceBelow=pt(BULLET_GAP_PT)))
        elif role == "skill":
            label = p["text"][:p["text"].index(":") + 1]
            reqs.append(text_style(s, s + u16len(label), tab, "bold", bold=True))
            reqs.append(para_style(s, e, tab, "spaceBelow", spaceBelow=pt(2)))
        for ls, le in p["links"]:
            reqs.append(text_style(ls, min(le, te), tab, "foregroundColor,bold", foregroundColor=rgb(LINK),
                                   bold=False))
        if role:
            prev = role
    return [r for r in reqs if r]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("doc", help="read_doc output, as a JSON file")
    ap.add_argument("--tab-id", help="tab to style; defaults to the doc's first tab")
    args = ap.parse_args(argv)
    with open(args.doc, encoding="utf-8") as f:
        data = json.load(f)
    json.dump(build_requests(data, args.tab_id), sys.stdout, indent=1)
    print()


if __name__ == "__main__":
    main()
