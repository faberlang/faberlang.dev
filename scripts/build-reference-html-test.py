#!/usr/bin/env python3
"""Fixture tests for scripts/build-reference-html.py (no faber binary required)."""

from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

SCRIPT = Path(__file__).with_name("build-reference-html.py")
SPEC = importlib.util.spec_from_file_location("build_reference_html", SCRIPT)
gen = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = gen
SPEC.loader.exec_module(gen)


def sample_export() -> dict:
    return {
        "version": "1.35.0",
        "locale": "en",
        "entries": [
            {
                "slug": "trap",
                "term": "trap",
                "kind": "keyword",
                "category": "error",
                "canonical": True,
                "summary": "Reifies the error channel into `trapped<R, E>`.",
                "syntax": "trap { <statements> }",
                "aliases": ["catch-value"],
                "grammar_rules": [{"id": "capta_expr", "region": "rewrite", "rhs": "'trap' block_stmt"}],
                "related": ["coalesce-glyph", "ghost"],
                "explain_latex": (
                    "\\subsection*{Model}\n"
                    "A \\texttt{trap} block reifies exits:\n"
                    "\\[\n  (\\to R \\mid \\text{⇥ } E) \\leadsto R \\sqcup E\n\\]\n"
                    "For $a < b$, use \\texttt{a\\_b} and \\texttt{\\{x\\}}.\n\n"
                    "\\subsection*{Recommended Patterns}\n"
                    "\\begin{itemize}\n"
                    "  \\item \\textbf{Wrap one call (\\texttt{E0870}):} match the result.\n"
                    "\\end{itemize}\n"
                ),
                "body": "```fab\nmain {\n    let int x ← 1\n}\n```\n",
            },
            {
                "slug": "coalesce-glyph",
                "term": "⁇",
                "kind": "operator",
                "category": "logic",
                "canonical": True,
                "summary": "Optional coalescing glyph.",
                "syntax": "<expr> ⁇ <expr>",
                "grammar_rules": [{"id": "vel_expr", "region": "rewrite", "rhs": "cast_expr ('⁇' cast_expr)*"}],
                "related": ["trap"],
                "explain_latex": "\\subsection*{Model}\nDefaults \\texttt{null} with \\emph{short-circuit} evaluation.\n",
                "body": "```fab\nmain {}\n```\n",
            },
        ],
        "redirects": [
            {
                "term": "capta",
                "canonical_term": "trap",
                "canonical_slug": "trap",
                "summary": "Latin spelling of `trap`.",
            }
        ],
        "grammar": [
            {"id": "capta_expr", "region": "rewrite", "rhs": "'trap' block_stmt"},
            {"id": "block_stmt", "region": "rewrite", "rhs": "'{' statement* '}'"},
            {"id": "vel_expr", "region": "rewrite", "rhs": "cast_expr ('⁇' cast_expr)*"},
            {"id": "IDENTIFIER", "region": "lexicon", "rhs": ""},
        ],
    }


class ReleaseReferenceTest(unittest.TestCase):
    def test_current_examples_and_syntax(self):
        from reference_edits import apply_reference_edits

        entries = [{"term": slug, "slug": slug} for slug in ("call", "let", "protected")]
        apply_reference_edits({"version": "1.45.0", "locale": "en", "entries": entries})
        call, binding, protected = entries
        self.assertIn("receives the reply directly", call["usage_md"])
        self.assertIn("let string reply ← call", call["body"])
        self.assertIn("<type|_>", binding["syntax"])
        self.assertIn("Expected rejection E1483", protected["body"])

    def test_edits_are_release_and_locale_specific(self):
        from reference_edits import apply_reference_edits

        for version, locale in (("1.46.0", "en"), ("1.45.0", "la")):
            entry = {"slug": "call", "term": "call"}
            apply_reference_edits({"version": version, "locale": locale, "entries": [entry]})
            self.assertEqual(entry, {"slug": "call", "term": "call"})

    def test_malformed_input_stops_publication(self):
        from reference_edits import apply_reference_edits

        with tempfile.TemporaryDirectory() as folder:
            entry = {"slug": "call", "term": "call"}
            Path(folder, "call.md").write_text("# call\n\nNo example.\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                apply_reference_edits({"version": "1.45.0", "locale": "en", "entries": [entry]}, Path(folder))


class MarkdownConversionTest(unittest.TestCase):
    def test_inline_markdown_handles_code_math_emphasis_and_links(self):
        out = gen.inline_md_to_html("Use `a < b`, **bold**, *em*, $x < y$, and [docs](/start/).")
        self.assertIn("<code>a &lt; b</code>", out)
        self.assertIn("<strong>bold</strong>", out)
        self.assertIn("<em>em</em>", out)
        self.assertIn('<span class="ref-math">$x &lt; y$</span>', out)
        self.assertIn('<a href="/start/">docs</a>', out)

    def test_block_markdown_renders_headings_tables_and_fences(self):
        md = (
            "# Language Overview\n\n"
            "Intro paragraph.\n\n"
            "## First Section\n\n"
            "| A | B |\n| --- | --- |\n| `1` | `2` |\n\n"
            "```fab reject=E0288\nmain {\n    let x ← 1\n}\n```\n"
        )
        headings: list[tuple[int, str, str]] = []
        out = gen.markdown_to_html(md, headings=headings, seen_ids={}, strip_h1=True)
        self.assertNotIn("<h1>", out)
        self.assertIn('<h2 id="first-section">First Section</h2>', out)
        self.assertIn('<table class="booktabs">', out)
        self.assertIn("rejected with E0288", out)
        self.assertEqual(headings, [(2, "first-section", "First Section")])


class LatexExplainConversionTest(unittest.TestCase):
    def test_latex_explain_renders_subsections_lists_math_and_escapes(self):
        src = sample_export()["entries"][0]["explain_latex"]
        out = gen.latex_explain_to_html(src)
        self.assertIn('<h3 id="model">Model</h3>', out)
        self.assertIn('<h3 id="recommended-patterns">Recommended Patterns</h3>', out)
        self.assertIn('<div class="ref-math-block">\\[', out)
        self.assertIn("<code>a_b</code>", out)
        self.assertIn("<code>{x}</code>", out)
        self.assertIn('<span class="ref-math">$a &lt; b$</span>', out)
        self.assertIn("<strong>Wrap one call (<code>E0870</code>):</strong>", out)
        self.assertIn("<ul>", out)

    def test_latex_explain_renders_verbatim_and_tabular_environments(self):
        src = (
            "\\begin{verbatim}\n[package]\nname = \"app\"\n\\end{verbatim}\n"
            "\\begin{center}\n\\begin{tabular}{ll}\n"
            "\\texttt{print x} & \\texttt{console.out ⇇ \"§\"(x)} \\\\\n"
            "\\end{tabular}\n\\end{center}\n"
        )
        out = gen.latex_explain_to_html(src)
        self.assertNotIn("\\begin", out)
        self.assertIn("[package]", out)
        self.assertIn('<table class="booktabs">', out)
        self.assertIn("<code>print x</code>", out)


class SiteGenerationTest(unittest.TestCase):
    def test_generate_site_writes_full_tree_search_index_and_sitemap(self):
        chapters = [
            ("language-overview", "Language Overview", "# Language Overview\n\nWelcome to Faber.\n\n## Basics\n\nHello.\n"),
            ("canonical-idioms", "Canonical Idioms & Style", "# Canonical Idioms & Style\n\nWrite directly.\n"),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sitemap = root / "sitemap.xml"
            sitemap.write_text(
                '<?xml version="1.0" encoding="UTF-8"?>\n'
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                "  <url><loc>https://faberlang.org/</loc></url>\n"
                "</urlset>\n",
                encoding="utf-8",
            )
            urls = gen.generate_site(
                out_dir=root,
                version="1.35.0",
                date="2026-12-09",
                chapters_raw=chapters,
                export=sample_export(),
                sitemap_path=sitemap,
            )

            # Landing & redirect
            self.assertTrue((root / "reference" / "index.html").is_file())
            landing = (root / "reference" / "current" / "index.html").read_text(encoding="utf-8")
            landing_ld = json.loads(
                landing.split('<script type="application/ld+json">', 1)[1].split("</script>", 1)[0]
            )
            self.assertEqual(landing_ld["@graph"][0]["@type"], "CollectionPage")
            self.assertIn('href="/history/">History</a>', landing)
            self.assertIn('href="/reference/current/faber-language-reference.pdf"', landing)
            self.assertIn('download="faber-language-reference.pdf"', landing)
            self.assertIn('href="/reference/current/guide/language-overview/"', landing)
            self.assertIn('href="/reference/current/trap/"', landing)
            self.assertIn('href="/reference/current/coalesce-glyph/"', landing)
            self.assertIn('href="/reference/current/legacy/"', landing)
            self.assertIn('href="/reference/current/grammar/#syntactic-productions"', landing)

            # Chapter page structure: numbered outline + unified header
            ch_html = (root / "reference" / "current" / "guide" / "language-overview" / "index.html").read_text(
                encoding="utf-8"
            )
            self.assertIn('<header class="doc-head ref-page-head">', ch_html)
            self.assertIn('<ol class="ref-outline-list">', ch_html)
            self.assertIn('<span class="ref-outline-num">01</span>', ch_html)

            # Entry page cross-links grammar & related terms
            trap_html = (root / "reference" / "current" / "trap" / "index.html").read_text(encoding="utf-8")
            trap_ld = json.loads(
                trap_html.split('<script type="application/ld+json">', 1)[1].split("</script>", 1)[0]
            )
            self.assertEqual(trap_ld["@graph"][0]["@type"], "TechArticle")
            self.assertEqual(trap_ld["@graph"][1]["@type"], "BreadcrumbList")
            self.assertIn('href="/reference/current/grammar/#capta_expr"', trap_html)
            self.assertIn('href="/reference/current/grammar/#block_stmt"', trap_html)
            self.assertIn('href="/reference/current/coalesce-glyph/"', trap_html)
            self.assertIn('<div class="ref-article">', trap_html)

            # Grammar appendix anchors
            grammar_html = (root / "reference" / "current" / "grammar" / "index.html").read_text(encoding="utf-8")
            self.assertIn('id="capta_expr"', grammar_html)
            self.assertIn('href="#block_stmt"', grammar_html)

            # Search index
            search = json.loads((root / "reference" / "current" / "search-index.json").read_text(encoding="utf-8"))
            terms = {item["t"] for item in search}
            self.assertTrue({"Language Overview", "trap", "⁇", "capta", "capta_expr"} <= terms)

            # Sitemap updated with valid XML
            tree = ET.parse(sitemap)
            locs = {
                el.text
                for el in tree.getroot().findall("{http://www.sitemaps.org/schemas/sitemap/0.9}url/{http://www.sitemaps.org/schemas/sitemap/0.9}loc")
            }
            self.assertIn("https://faberlang.org/", locs)
            for u in urls:
                self.assertIn(u, locs)

    def test_highlighter_highlights_fab_blocks_only(self) -> None:
        class FakeHighlighter:
            def __init__(self) -> None:
                self.calls: list[str] = []

            def highlight(self, source: str, *, name: str = "reference.fab") -> str:
                self.calls.append(source)
                return f'<span class="tok-kw">{gen.h(source)}</span>'

        fake = FakeHighlighter()
        chapter_md = "# Language Overview\n\n```fab\nlet int x ← 1\n```\n\n```text\nplain output\n```\n"
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            gen.generate_site(
                out_dir=root,
                version="1.15.1",
                date="2026-04-06",
                chapters_raw=[("language-overview", "Language Overview", chapter_md)],
                export=sample_export(),
                highlighter=fake,
            )
            guide_html = (root / "reference" / "current" / "guide" / "language-overview" / "index.html").read_text(
                encoding="utf-8"
            )
            self.assertIn('<span class="tok-kw">let int x ← 1</span>', guide_html)
            self.assertIn('<code class="language-text">plain output</code>', guide_html)
            self.assertNotIn("plain output", fake.calls)
            self.assertIn("let int x ← 1", fake.calls)


class ReferenceSeoTest(unittest.TestCase):
    def test_expand_reference_description_lengthens_stubs(self) -> None:
        out = gen.expand_reference_description("Optional coalescing glyph.", "Reference entry for ⁇", "1.35.0")
        self.assertGreaterEqual(len(out), 70)
        self.assertLessEqual(len(out), 160)
        self.assertIn("Language Reference", out)

    def test_expand_reference_description_keeps_long_text(self) -> None:
        long = "A" * 80
        self.assertEqual(gen.expand_reference_description(long, "ctx", "1.35.0"), long)


if __name__ == "__main__":
    unittest.main()
