#!/usr/bin/env python3
"""Unit tests for scripts/generate-legacy-redirects.py."""

from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

SCRIPT_PATH = Path(__file__).resolve().parent / "generate-legacy-redirects.py"
SPEC = importlib.util.spec_from_file_location("generate_legacy_redirects", SCRIPT_PATH)
assert SPEC is not None and SPEC.loader is not None
MOD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)

SAMPLE_OLD_PATHS = [
    "/en-US/",
    "/en-US/corpus/",
    "/en-US/language",
    "/en-US/language/",
    "/en-US/language/behavior/packages.html",
    "/en-US/language/overview.html",
    "/en-US/language/tensor-compute.html",
    "/en-US/language/types.html",
    "/en-US/libraries/corpus.html",
    "/en-US/open-source.html",
    "/en-US/reference",
    "/en-US/reference/",
    "/en-US/reference/design.html",
    "/en-US/releases/",
    "/en-US/releases/faber-1.14.0.html",
    "/en-US/releases/faber-1.17.0.html",
    "/en-US/start",
    "/en-US/start/",
    "/en-US/start/hello.html",
    "/en-US/targets/",
    "/en-US/toolchain",
    "/en-US/toolchain/",
    "/porta/",
]


class MapTargetTests(unittest.TestCase):
    def test_sample_search_paths_map_to_current_pages(self) -> None:
        expected = {
            "/en-US/": "/",
            "/en-US/corpus/": "/reference/current/",
            "/en-US/language": "/language/",
            "/en-US/language/": "/language/",
            "/en-US/language/behavior/packages.html": "/language/",
            "/en-US/language/overview.html": "/language/",
            "/en-US/language/tensor-compute.html": "/domains/compute/",
            "/en-US/language/types.html": "/language/",
            "/en-US/libraries/corpus.html": "/reference/current/",
            "/en-US/open-source.html": "/about/",
            "/en-US/reference": "/reference/current/",
            "/en-US/reference/": "/reference/current/",
            "/en-US/reference/design.html": "/reference/current/",
            "/en-US/releases/": "/releases/",
            "/en-US/releases/faber-1.14.0.html": "/releases/",
            "/en-US/releases/faber-1.17.0.html": "/releases/",
            "/en-US/start": "/start/",
            "/en-US/start/": "/start/",
            "/en-US/start/hello.html": "/start/",
            "/en-US/targets/": "/domains/compute/",
            "/en-US/toolchain": "/start/",
            "/en-US/toolchain/": "/start/",
            "/porta/": "/examples/",
        }
        for path in SAMPLE_OLD_PATHS:
            self.assertEqual(MOD.map_target(path), expected[path], path)

    def test_locale_and_unprefixed_fallbacks(self) -> None:
        self.assertEqual(MOD.map_target("/ar/corpus/and.html"), "/examples/ar/")
        self.assertEqual(MOD.map_target("/zh-Hans/"), "/examples/zh-Hans/")
        self.assertEqual(MOD.map_target("/open-source.html"), "/about/")
        self.assertEqual(MOD.map_target("/toolchain/"), "/start/")
        self.assertEqual(MOD.map_target("/libraries/triga.html"), "/domains/graphics/")
        self.assertEqual(MOD.map_target("/libraries/gradus.html"), "/domains/compute/")

    def test_paper_10_is_refused(self) -> None:
        with self.assertRaises(ValueError):
            MOD.map_target("/papers/10-something/")


class ExpandAndGenerateTests(unittest.TestCase):
    def test_history_is_live_and_release_aliases_still_redirect(self) -> None:
        for path in ("/history/", "/history/latin/", "/history/gpu/"):
            self.assertFalse(MOD.is_redirect_url_path(path))
        self.assertNotIn("/history", dict(MOD.CLOUDFLARE_PREFIXES))
        self.assertTrue(MOD.is_redirect_url_path("/history/releases.html"))
        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp)
            index = site / "history/index.html"
            index.parent.mkdir()
            index.write_text("Live timeline", encoding="utf-8")
            sources = MOD.load_source_rels(MOD.DEFAULT_SOURCES)
            written = MOD.generate(site, [rel for rel in sources if "history/" in rel])
            self.assertEqual(index.read_text(encoding="utf-8"), "Live timeline")
            self.assertNotIn("history/index.html", written)
            self.assertEqual(written["en-US/history/index.html"], "/history/")
            self.assertEqual(written["en-US/history/releases.html"], "/releases/")
            self.assertEqual(written["history/releases.html"], "/releases/")

    def test_expands_slash_and_html_forms(self) -> None:
        self.assertEqual(
            MOD.expand_write_rels("en-US/language/index.html"),
            ["en-US/language.html", "en-US/language/index.html"],
        )
        self.assertEqual(
            MOD.expand_write_rels("en-US/language/overview.html"),
            ["en-US/language/overview.html", "en-US/language/overview/index.html"],
        )

    def test_generate_writes_stubs_and_skips_owned_pages(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            site = Path(td)
            (site / "language").mkdir()
            (site / "language" / "index.html").write_text(
                "<html><head><link rel='stylesheet' href='/assets/silicon.css'></head><body><header class='topbar'></header></body></html>\n",
                encoding="utf-8",
            )
            (site / "start").mkdir()
            (site / "start" / "index.html").write_text(
                "<html><head><link rel='stylesheet' href='/x.css'></head><body>start</body></html>\n",
                encoding="utf-8",
            )
            sources = [
                "index.html",
                "en-US/index.html",
                "en-US/language/overview.html",
                "en-US/open-source.html",
                "porta/index.html",
                "language/index.html",
                "start/hello.html",
            ]
            written = MOD.generate(site, sources)
            self.assertIn("en-US/index.html", written)
            self.assertIn("en-US.html", written)
            self.assertEqual(written["en-US/index.html"], "/")
            overview = (site / "en-US/language/overview.html").read_text(encoding="utf-8")
            self.assertIn('rel="canonical" href="https://faberlang.org/language/"', overview)
            self.assertIn('http-equiv="refresh" content="0; url=/language/"', overview)
            self.assertTrue((site / "en-US/language/overview/index.html").is_file())
            self.assertTrue((site / "en-US/open-source.html").is_file())
            self.assertTrue((site / "en-US/open-source/index.html").is_file())
            self.assertTrue((site / "porta/index.html").is_file())
            self.assertTrue((site / "porta.html").is_file())
            self.assertFalse((site / "language.html").exists())
            self.assertIn("class='topbar'", (site / "language" / "index.html").read_text(encoding="utf-8"))
            self.assertTrue((site / "start/hello.html").is_file())
            self.assertFalse((site / "start.html").exists())

    def test_inventory_covers_sample_paths(self) -> None:
        rels = set(MOD.load_source_rels(MOD.DEFAULT_SOURCES))
        required = {
            "en-US/index.html",
            "en-US/corpus/index.html",
            "en-US/language/index.html",
            "en-US/language/behavior/packages.html",
            "en-US/language/overview.html",
            "en-US/language/tensor-compute.html",
            "en-US/language/types.html",
            "en-US/libraries/corpus.html",
            "en-US/open-source.html",
            "en-US/reference/index.html",
            "en-US/reference/design.html",
            "en-US/releases/index.html",
            "en-US/releases/faber-1.14.0.html",
            "en-US/releases/faber-1.17.0.html",
            "en-US/start/index.html",
            "en-US/start/hello.html",
            "en-US/targets/index.html",
            "en-US/toolchain/index.html",
            "porta/index.html",
        }
        missing = required - rels
        self.assertEqual(missing, set())
        self.assertFalse(any("papers/10" in rel for rel in rels))

    def test_committed_sitemap_has_no_legacy_redirect_urls(self) -> None:
        sitemap = Path(__file__).resolve().parent.parent / "site" / "sitemap.xml"
        tree = ET.parse(sitemap)
        ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
        locs = [el.text or "" for el in tree.getroot().findall(f"{ns}url/{ns}loc")]
        for loc in locs:
            path = loc.removeprefix("https://faberlang.org")
            for prefix in MOD.REDIRECT_SITEMAP_PREFIXES:
                self.assertFalse(
                    path == prefix or path.startswith(prefix if prefix.endswith("/") else prefix + "/"),
                    f"sitemap lists redirect URL {loc}",
                )


class CloudflareListTests(unittest.TestCase):
    def test_cloudflare_prefixes_cover_every_prefix_rule(self) -> None:
        cloudflare = dict(MOD.CLOUDFLARE_PREFIXES)
        for prefix, dest in MOD.PREFIX_RULES:
            self.assertIn(prefix, cloudflare, prefix)
            self.assertEqual(cloudflare[prefix], dest, prefix)
        # Prefixes missing from the former hand-maintained table.
        for prefix in (
            "/en-US/language/reader-locales",
            "/en-US/libraries/corpus",
            "/en-US/libraries/norma",
            "/language/locales",
            "/language/reader-locales",
            "/language/tensor-compute",
            "/libraries/corpus",
            "/libraries/gradus",
            "/libraries/inferentia",
            "/libraries/norma",
            "/libraries/tela",
            "/libraries/triga",
        ):
            self.assertIn(prefix, cloudflare, prefix)

    def test_print_cloudflare_covers_every_prefix_rule(self) -> None:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            MOD.print_cloudflare()
        rows = []
        for line in out.getvalue().splitlines():
            if not line or line.startswith("#"):
                continue
            src, dest = line.split("\t", 1)
            rows.append((src, dest))
        printed = dict(rows)
        for prefix, dest in MOD.PREFIX_RULES:
            self.assertEqual(printed.get(prefix), MOD.BASE_URL + dest, prefix)
        # Longest-prefix-first, as the header instructs operators to apply.
        lengths = [len(src) for src, _ in rows]
        self.assertEqual(lengths, sorted(lengths, reverse=True))
        self.assertEqual(printed["/language/tensor-compute"], "https://faberlang.org/domains/compute/")
        self.assertEqual(printed["/language/reader-locales"], "https://faberlang.org/examples/")
        self.assertEqual(printed["/en-US/libraries/norma"], "https://faberlang.org/reference/current/")
        self.assertEqual(printed["/en-US/libraries/corpus"], "https://faberlang.org/reference/current/")
        self.assertEqual(printed["/en-US/language/reader-locales"], "https://faberlang.org/examples/")

    def test_cloudflare_prefixes_are_unique_and_skip_paper_10(self) -> None:
        prefixes = [src for src, _ in MOD.CLOUDFLARE_PREFIXES]
        self.assertEqual(len(prefixes), len(set(prefixes)))
        self.assertIn("/en-US/language", prefixes)
        self.assertIn("/porta", prefixes)
        blob = json.dumps(MOD.CLOUDFLARE_PREFIXES)
        self.assertNotIn("paper 10", blob.lower())
        self.assertNotIn("/papers/10", blob)


if __name__ == "__main__":
    unittest.main()
