"""Tests for skills/resume-builder/scripts/style_resume.py.

Run from the repo root:
    python3 -m unittest discover -s tests -v
"""

import importlib.util
import unittest
from pathlib import Path

SCRIPT = (Path(__file__).resolve().parent.parent
          / "skills" / "resume-builder" / "scripts" / "style_resume.py")

_spec = importlib.util.spec_from_file_location("style_resume", SCRIPT)
sr = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sr)

TAB = "t.test"

# (text, named style, bullet, bold first run, link on the part after " | ")
RESUME = [
    ("Jane Doe", "NORMAL_TEXT", False, True, False),
    ("Springfield, OR | jane@example.com", "NORMAL_TEXT", False, False, False),
    ("linkedin.com/in/janedoe | github.com/janedoe", "NORMAL_TEXT", False, False, True),
    ("Summary", "HEADING_2", False, False, False),
    ("Staff engineer who ships warehouse robots.", "NORMAL_TEXT", False, False, False),
    ("Ten years of robotics software.", "NORMAL_TEXT", False, False, False),
    ("Experience", "HEADING_2", False, False, False),
    ("Acme Robotics (acquired by Globex, 2022) | Portland, OR", "NORMAL_TEXT", False, True, False),
    ("Warehouse robotics software (SaaS), ~150 people, Series B.", "NORMAL_TEXT", False, False, False),
    ("Engineering Manager | Jan 2022 - Present", "NORMAL_TEXT", False, True, False),
    ("Led a team of 5 to rebuild checkout, cutting page load from 8s to 2s.", "NORMAL_TEXT", True, False, False),
    ("Senior Engineer | Mar 2019 - Jan 2022", "NORMAL_TEXT", False, True, False),
    ("Engineer | Jan 2017 - Mar 2019", "NORMAL_TEXT", False, True, False),
    ("Built the order router in Python.", "NORMAL_TEXT", True, False, False),
    ("Skills", "HEADING_2", False, False, False),
    ("Languages: Python, Go", "NORMAL_TEXT", False, False, False),
    ("Projects", "HEADING_2", False, False, False),
    ("robo-sim | github.com/janedoe/robo-sim", "NORMAL_TEXT", False, True, True),
    ("A warehouse simulator.", "NORMAL_TEXT", True, False, False),
    ("Education", "HEADING_2", False, False, False),
    ("B.S., Computer Science, State University, 2014", "NORMAL_TEXT", False, False, False),
]


def make_doc(rows=RESUME):
    """A read_doc-shaped document with real UTF-16 indices."""
    content, index = [{"sectionBreak": {}, "endIndex": 1}], 1
    for text, style, bullet, bold, link in rows:
        start = index
        parts = [text]
        if link and " | " in text:
            cut = text.rindex(" | ") + 3
            parts = [text[:cut], text[cut:]]
        parts[-1] += "\n"
        elements = []
        for n, part in enumerate(parts):
            ts = {}
            if bold and n == 0:
                ts["bold"] = True
            if link and n == 1:
                ts["link"] = {"url": "https://example.com"}
            end = index + sr.u16len(part)
            elements.append({"startIndex": index, "endIndex": end,
                             "textRun": {"content": part, "textStyle": ts}})
            index = end
        para = {"elements": elements, "paragraphStyle": {"namedStyleType": style}}
        if bullet:
            para["bullet"] = {"listId": "l1"}
        content.append({"startIndex": start, "endIndex": index, "paragraph": para})
    return {"content": {"tabs": [{"tabProperties": {"tabId": TAB},
                                  "documentTab": {"body": {"content": content}}}]}}


def roles_by_text(rows=RESUME):
    _, body = sr.find_tab(make_doc(rows))
    paras = sr.read_paragraphs(body)
    return {p["text"]: r for p, r in zip(paras, sr.classify(paras))}


def text_of(rng, doc):
    """The doc text covered by a Docs range."""
    out = []
    for el in doc["content"]["tabs"][0]["documentTab"]["body"]["content"]:
        for e in el.get("paragraph", {}).get("elements", []):
            units = e["textRun"]["content"].encode("utf-16-le")
            for i in range(len(units) // 2):
                if rng["startIndex"] <= e["startIndex"] + i < rng["endIndex"]:
                    out.append(units[i * 2:i * 2 + 2].decode("utf-16-le"))
    return "".join(out)


class TestClassify(unittest.TestCase):
    def setUp(self):
        self.roles = roles_by_text()

    def test_header(self):
        self.assertEqual(self.roles["Jane Doe"], "name")
        self.assertEqual(self.roles[RESUME[1][0]], "contact")
        self.assertEqual(self.roles[RESUME[2][0]], "contact")

    def test_headings(self):
        for h in ("Summary", "Experience", "Skills", "Projects", "Education"):
            self.assertEqual(self.roles[h], "heading")

    def test_summary(self):
        self.assertEqual(self.roles["Staff engineer who ships warehouse robots."], "headline")
        self.assertEqual(self.roles["Ten years of robotics software."], "body")

    def test_company_has_description_after_it(self):
        self.assertEqual(self.roles["Acme Robotics (acquired by Globex, 2022) | Portland, OR"], "company")
        self.assertEqual(self.roles["Warehouse robotics software (SaaS), ~150 people, Series B."],
                         "company_desc")

    def test_stacked_titles(self):
        self.assertEqual(self.roles["Engineering Manager | Jan 2022 - Present"], "title")
        self.assertEqual(self.roles["Senior Engineer | Mar 2019 - Jan 2022"], "title")
        self.assertEqual(self.roles["Engineer | Jan 2017 - Mar 2019"], "title")

    def test_other_sections(self):
        self.assertEqual(self.roles["Languages: Python, Go"], "skill")
        self.assertEqual(self.roles["robo-sim | github.com/janedoe/robo-sim"], "title")
        self.assertEqual(self.roles["A warehouse simulator."], "bullet")
        self.assertEqual(self.roles["B.S., Computer Science, State University, 2014"], "body")


class TestRequests(unittest.TestCase):
    def setUp(self):
        self.doc = make_doc()
        self.reqs = sr.build_requests(self.doc)

    def styles(self, kind):
        return [r[kind] for r in self.reqs if kind in r]

    def test_only_formatting(self):
        for r in self.reqs:
            self.assertEqual(len(r), 1)
            self.assertIn(next(iter(r)),
                          {"updateDocumentStyle", "updateTextStyle", "updateParagraphStyle"})

    def test_tab_everywhere(self):
        for r in self.reqs:
            body = next(iter(r.values()))
            self.assertEqual(body.get("tabId", body.get("range", {}).get("tabId")), TAB)

    def test_margins(self):
        ds = self.styles("updateDocumentStyle")[0]["documentStyle"]
        self.assertEqual(ds["marginLeft"], {"magnitude": sr.MARGIN_PT, "unit": "PT"})

    def test_dates_after_separator_are_muted(self):
        muted = [t for t in self.styles("updateTextStyle")
                 if "foregroundColor" in t["fields"] and t["textStyle"].get("bold") is False
                 and t["textStyle"]["foregroundColor"] == sr.rgb(sr.MUTED)]
        texts = {text_of(t["range"], self.doc) for t in muted}
        self.assertIn(" | Jan 2022 - Present", texts)
        self.assertIn(" | Portland, OR", texts)

    def test_skill_label_bold(self):
        bold = {text_of(t["range"], self.doc) for t in self.styles("updateTextStyle")
                if t["fields"] == "bold" and t["textStyle"]["bold"]}
        self.assertIn("Languages:", bold)

    def test_links_blue(self):
        blue = {text_of(t["range"], self.doc) for t in self.styles("updateTextStyle")
                if t["textStyle"].get("foregroundColor") == sr.rgb(sr.LINK)}
        self.assertEqual(blue, {"github.com/janedoe", "github.com/janedoe/robo-sim"})

    def test_heading_rule(self):
        ruled = [p for p in self.styles("updateParagraphStyle") if "borderBottom" in p["paragraphStyle"]]
        self.assertEqual({text_of(p["range"], self.doc).strip() for p in ruled},
                         {"Summary", "Experience", "Skills", "Projects", "Education"})

    def test_text_styles_skip_newlines(self):
        # The first text style is the whole-body baseline; the rest stay within one line.
        for t in self.styles("updateTextStyle")[1:]:
            self.assertNotIn("\n", text_of(t["range"], self.doc))

    def test_stacked_title_sits_tight(self):
        above = {text_of(p["range"], self.doc).strip(): p["paragraphStyle"]["spaceAbove"]["magnitude"]
                 for p in self.styles("updateParagraphStyle")
                 if p["fields"] == "spaceAbove,keepWithNext"}
        self.assertEqual(above["Senior Engineer | Mar 2019 - Jan 2022"], 6)
        self.assertEqual(above["Engineer | Jan 2017 - Mar 2019"], 0)
        self.assertEqual(above["Acme Robotics (acquired by Globex, 2022) | Portland, OR"], 10)

    def test_no_italics(self):
        # Italic Lato loses spaces in Google Docs PDF export, so nothing is italic.
        for t in self.styles("updateTextStyle"):
            self.assertFalse(t["textStyle"].get("italic"))

    def test_empty_doc(self):
        self.assertEqual(sr.build_requests({"body": {"content": []}}, "t.0"), [])


if __name__ == "__main__":
    unittest.main()
