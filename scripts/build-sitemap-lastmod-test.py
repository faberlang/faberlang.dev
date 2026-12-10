#!/usr/bin/env python3
"""Unit tests for scripts/build-sitemap-lastmod.py."""

from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from xml.etree import ElementTree as ET

SCRIPT_PATH = Path(__file__).resolve().parent / "build-sitemap-lastmod.py"
SPEC = importlib.util.spec_from_file_location("build_sitemap_lastmod", SCRIPT_PATH)
assert SPEC is not None and SPEC.loader is not None
MOD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)


class BuildSitemapLastmodTests(unittest.TestCase):
    def test_populates_git_and_generated_dates(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "site" / "papers" / "00-introducing-faber").mkdir(parents=True)
            (root / "site" / "index.html").write_text("<html></html>", encoding="utf-8")
            (root / "site" / "papers" / "00-introducing-faber" / "index.html").write_text("<html></html>", encoding="utf-8")

            sitemap = root / "sitemap.xml"
            sitemap.write_text(
                '<?xml version="1.0" encoding="UTF-8"?>\n'
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                "  <url><loc>https://faberlang.org/</loc></url>\n"
                "  <url><loc>https://faberlang.org/papers/00-introducing-faber/</loc></url>\n"
                "  <url><loc>https://faberlang.org/reference/current/</loc></url>\n"
                "</urlset>\n",
                encoding="utf-8",
            )

            fake_dates = {
                "site/index.html": "2026-12-08",
                "site/papers/00-introducing-faber/index.html": "2026-12-09",
            }
            with mock.patch.object(MOD, "git_lastmod", side_effect=lambda _r, rel: fake_dates.get(rel)):
                count = MOD.populate_lastmod(sitemap, root, generated_date="2026-12-10")

            self.assertEqual(count, 3)
            tree = ET.parse(sitemap)
            ns = {"s": MOD.SITEMAP_NS}
            got = {
                u.find("s:loc", ns).text: u.find("s:lastmod", ns).text
                for u in tree.findall("s:url", ns)
            }
            self.assertEqual(
                got,
                {
                    "https://faberlang.org/": "2026-12-08",
                    "https://faberlang.org/papers/00-introducing-faber/": "2026-12-09",
                    "https://faberlang.org/reference/current/": "2026-12-10",
                },
            )


if __name__ == "__main__":
    unittest.main()
