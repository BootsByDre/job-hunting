"""Tests for skills/job-hunt/scripts/md_to_docs.py.

Run from the repo root:
    python3 -m unittest discover -s tests -v
"""

import importlib.util
import json
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "skills" / "job-hunt" / "scripts" / "md_to_docs.py"

_spec = importlib.util.spec_from_file_location("md_to_docs", SCRIPT)
md = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(md)

TAB = "t.test"


def of_type(requests, kind):
    return [r[kind] for r in requests if kind in r]


def inserted(requests):
    return of_type(requests, "insertText")[0]["text"]


def text_at(requests, rng, index=1):
    """The inserted text covered by a Docs range, sliced in UTF-16 units as the API does."""
    units = inserted(requests).encode("utf-16-le")
    start, end = (rng["startIndex"] - index) * 2, (rng["endIndex"] - index) * 2
    return units[start:end].decode("utf-16-le")


class TestUtf16Length(unittest.TestCase):
    def test_ascii(self):
        self.assertEqual(md.u16len("abc"), 3)

    def test_bmp_non_ascii_is_one_unit(self):
        self.assertEqual(md.u16len("—é’"), 3)

    def test_astral_char_is_two_units(self):
        self.assertEqual(md.u16len("🚀"), 2)

    def test_empty(self):
        self.assertEqual(md.u16len(""), 0)


class TestParseInline(unittest.TestCase):
    def test_no_markup(self):
        self.assertEqual(md.parse_inline("plain text"), ("plain text", []))

    def test_link(self):
        plain, spans = md.parse_inline("see [About](https://x.com/a) here")
        self.assertEqual(plain, "see About here")
        self.assertEqual(spans, [(4, 9, "link", "https://x.com/a")])

    def test_bold(self):
        plain, spans = md.parse_inline("**Conflicts:** none")
        self.assertEqual(plain, "Conflicts: none")
        self.assertEqual(spans, [(0, 10, "bold", None)])

    def test_multiple_spans_in_order(self):
        plain, spans = md.parse_inline("**a** [b](http://b) **c**")
        self.assertEqual(plain, "a b c")
        self.assertEqual([s[:3] for s in spans], [(0, 1, "bold"), (2, 3, "link"), (4, 5, "bold")])

    def test_offsets_count_astral_chars_as_two(self):
        _, spans = md.parse_inline("🚀 [x](https://x.com)")
        self.assertEqual(spans[0][:2], (3, 4))

    def test_link_inside_bold(self):
        # Found in a real run: "**Required skills ([Senior SDE](url)):** ..."
        plain, spans = md.parse_inline("**a ([b](http://b)):** c")
        self.assertEqual(plain, "a (b): c")
        self.assertEqual(spans, [(0, 6, "bold", None), (3, 4, "link", "http://b")])

    def test_link_inside_bold_after_astral_char(self):
        _, spans = md.parse_inline("🚀 **x [y](http://y)**")
        self.assertEqual(spans, [(3, 6, "bold", None), (5, 6, "link", "http://y")])

    def test_non_http_link_left_literal(self):
        self.assertEqual(md.parse_inline("[a](mailto:x@y.z)"), ("[a](mailto:x@y.z)", []))

    def test_unclosed_bold_left_literal(self):
        self.assertEqual(md.parse_inline("**open"), ("**open", []))


class TestBuild(unittest.TestCase):
    def test_empty_input_produces_no_requests(self):
        self.assertEqual(md.build("", TAB), [])
        self.assertEqual(md.build("\n  \n\n", TAB), [])

    def test_insert_is_first_and_only_insert(self):
        reqs = md.build("## A\n- b\ntext", TAB)
        self.assertIn("insertText", reqs[0])
        self.assertEqual(len(of_type(reqs, "insertText")), 1)

    def test_blank_lines_dropped_and_markers_stripped(self):
        reqs = md.build("## Head\n\n- one\n\n* two\n\nplain\n", TAB)
        self.assertEqual(inserted(reqs), "Head\none\ntwo\nplain\n")

    def test_every_range_targets_the_tab(self):
        reqs = md.build("## A\n- [b](http://b)\n**c**", TAB)
        for r in reqs[1:]:
            body = next(iter(r.values()))
            self.assertEqual(body["range"]["tabId"], TAB)
        self.assertEqual(reqs[0]["insertText"]["location"]["tabId"], TAB)

    def test_normal_text_reset_covers_whole_insert(self):
        reqs = md.build("## A\nbody", TAB)
        reset = of_type(reqs, "updateParagraphStyle")[0]
        self.assertEqual(reset["paragraphStyle"]["namedStyleType"], "NORMAL_TEXT")
        self.assertEqual(text_at(reqs, reset["range"]), "A\nbody\n")

    def test_heading_levels_and_ranges(self):
        reqs = md.build("## Two\n### Three\nbody", TAB)
        styles = of_type(reqs, "updateParagraphStyle")[1:]
        got = [(s["paragraphStyle"]["namedStyleType"], text_at(reqs, s["range"])) for s in styles]
        self.assertEqual(got, [("HEADING_2", "Two\n"), ("HEADING_3", "Three\n")])

    def test_consecutive_bullets_form_one_run(self):
        reqs = md.build("- a\n- b\n- c", TAB)
        runs = of_type(reqs, "createParagraphBullets")
        self.assertEqual([text_at(reqs, r["range"]) for r in runs], ["a\nb\nc\n"])

    def test_bullet_runs_split_by_other_paragraphs(self):
        reqs = md.build("## H\n- a\n- b\n## I\n- c\nplain\n- d", TAB)
        runs = of_type(reqs, "createParagraphBullets")
        self.assertEqual([text_at(reqs, r["range"]) for r in runs], ["a\nb\n", "c\n", "d\n"])

    def test_nested_bullets_are_flattened(self):
        reqs = md.build("- a\n  - b", TAB)
        self.assertEqual(inserted(reqs), "a\nb\n")
        self.assertEqual(len(of_type(reqs, "createParagraphBullets")), 1)

    def test_links_and_bold_cover_the_right_text(self):
        reqs = md.build(
            "## Run\n- Input: Acme 🚀\n- **Conflicts:** chose [About page](https://x.com/about)", TAB)
        got = []
        for s in of_type(reqs, "updateTextStyle"):
            style = s["textStyle"]
            got.append((text_at(reqs, s["range"]), style.get("link", {}).get("url"), style.get("bold")))
        self.assertEqual(got, [
            ("Conflicts:", None, True),
            ("About page", "https://x.com/about", None),
        ])

    def test_link_inside_bold_covers_right_text(self):
        reqs = md.build("- **Skills ([Senior SDE](https://x.com/j)):** C#", TAB)
        self.assertEqual(inserted(reqs), "Skills (Senior SDE): C#\n")
        got = [(text_at(reqs, s["range"]), s["fields"]) for s in of_type(reqs, "updateTextStyle")]
        self.assertEqual(got, [("Skills (Senior SDE):", "bold"), ("Senior SDE", "link")])

    def test_custom_start_index(self):
        reqs = md.build("## A\n[l](http://l)", TAB, index=40)
        self.assertEqual(reqs[0]["insertText"]["location"]["index"], 40)
        link = of_type(reqs, "updateTextStyle")[0]
        self.assertEqual(text_at(reqs, link["range"], index=40), "l")

    def test_style_requests_only_restyle(self):
        # Positions are only valid if nothing after the first request inserts or deletes text.
        reqs = md.build("## A\n- b\n**c** [d](http://d)", TAB)
        allowed = {"updateParagraphStyle", "createParagraphBullets", "updateTextStyle"}
        for r in reqs[1:]:
            self.assertTrue(set(r) <= allowed, r)


class TestGoldenAgainstLiveDoc(unittest.TestCase):
    """This input and output were applied to a real Google Doc on 2026-12-02 and
    checked by reading the doc back. If this test fails, the script's output has
    changed and needs checking against a real doc again."""

    MARKDOWN = (
        "## Run\n\n- Date: 2026-12-02\n- Input: Acme Robotics 🚀\n"
        "- Skill version: abc1234 + uncommitted changes\n\n## Assembly decisions\n\n"
        "- **Conflicts:** founding year 2015 vs 2016 — chose 2015 per [About page](https://example.com/about)\n\n"
        "## Company & history\n\n### Sources\n\n"
        "- [Crunchbase](https://example.com/cb) — used — funding rounds\n"
        "- [Blog post](https://example.com/blog) — not used — marketing language\n"
    )

    def test_ranges_match_verified_output(self):
        reqs = md.build(self.MARKDOWN, "t.m2vxfepv9fki")
        ranges = [(k, (v["range"]["startIndex"], v["range"]["endIndex"]))
                  for r in reqs[1:] for k, v in r.items()]
        self.assertEqual(ranges, [
            ("updateParagraphStyle", (1, 279)),
            ("updateParagraphStyle", (1, 5)),
            ("updateParagraphStyle", (91, 110)),
            ("updateParagraphStyle", (176, 194)),
            ("updateParagraphStyle", (194, 202)),
            ("createParagraphBullets", (5, 91)),
            ("createParagraphBullets", (110, 176)),
            ("createParagraphBullets", (202, 279)),
            ("updateTextStyle", (110, 120)),
            ("updateTextStyle", (165, 175)),
            ("updateTextStyle", (202, 212)),
            ("updateTextStyle", (237, 246)),
        ])


class TestCli(unittest.TestCase):
    def run_cli(self, stdin, *args):
        return subprocess.run([sys.executable, "-I", str(SCRIPT), *args],
                              input=stdin, capture_output=True, text=True)

    def test_outputs_json_matching_build(self):
        out = self.run_cli("## A\n- [b](http://b)", "--tab-id", TAB)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual(json.loads(out.stdout), md.build("## A\n- [b](http://b)", TAB))

    def test_index_flag(self):
        out = self.run_cli("x", "--tab-id", TAB, "--index", "7")
        self.assertEqual(json.loads(out.stdout)[0]["insertText"]["location"]["index"], 7)

    def test_tab_id_required(self):
        self.assertNotEqual(self.run_cli("x").returncode, 0)

    def test_utf8_stdin(self):
        out = self.run_cli("— 🚀 é", "--tab-id", TAB)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual(json.loads(out.stdout)[0]["insertText"]["text"], "— 🚀 é\n")


if __name__ == "__main__":
    unittest.main()
