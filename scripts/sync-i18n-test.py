#!/usr/bin/env python3
"""Unit tests for scripts/sync-i18n.py."""

from __future__ import annotations

import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT_PATH = Path(__file__).resolve().parent / "sync-i18n.py"
SPEC = importlib.util.spec_from_file_location("sync_i18n", SCRIPT_PATH)
assert SPEC and SPEC.loader
sync_i18n = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = sync_i18n
SPEC.loader.exec_module(sync_i18n)


def make_page(lang: str, canonical: str, rtl: bool = False) -> str:
    dir_attr = ' dir="rtl"' if rtl else ""
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<link rel="canonical" href="{canonical}">
{sync_i18n.HREFLANG_START}
{sync_i18n.HREFLANG_END}
</head>
<body>
<nav class="topnav" aria-label="Primary">
  <a href="/i18n/" aria-current="page">i18n</a>
</nav>
<main class="doc" id="main">
  {sync_i18n.GRID_START}
  {sync_i18n.GRID_END}
  <div class="i18n-localized"{dir_attr}></div>
</main>
</body>
</html>
"""


class SyncI18nTest(unittest.TestCase):
    def test_sync_and_check_roundtrip(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            i18n_dir = root / "i18n"
            (i18n_dir / "en").mkdir(parents=True)
            (i18n_dir / "pt-BR").mkdir(parents=True)
            (i18n_dir / "index.html").write_text(
                make_page("en", "https://faberlang.org/i18n/"), encoding="utf-8"
            )
            (i18n_dir / "en" / "index.html").write_text(
                make_page("en", "https://faberlang.org/i18n/en/"), encoding="utf-8"
            )
            (i18n_dir / "pt-BR" / "index.html").write_text(
                make_page("pt-BR", "https://faberlang.org/i18n/pt-BR/"), encoding="utf-8"
            )
            sitemap = root / "sitemap.xml"
            sitemap.write_text(
                '<?xml version="1.0" encoding="UTF-8"?>\n'
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                '  <url><loc>https://faberlang.org/i18n/</loc></url>\n'
                '  <url><loc>https://faberlang.org/i18n/en/</loc></url>\n'
                '  <url><loc>https://faberlang.org/i18n/pt-BR/</loc></url>\n'
                '</urlset>\n',
                encoding="utf-8",
            )

            changed, errors = sync_i18n.sync_or_check(i18n_dir, sitemap, check_only=False)
            self.assertEqual(errors, [])
            self.assertEqual(len(changed), 3)

            hub_html = (i18n_dir / "index.html").read_text(encoding="utf-8")
            self.assertIn('class="i18n-ledger"', hub_html)
            self.assertIn('class="i18n-ledger-row i18n-pending"', hub_html)
            self.assertIn('Latin · diacritics', hub_html)

            pt_html = (i18n_dir / "pt-BR" / "index.html").read_text(encoding="utf-8")
            self.assertIn('class="i18n-strip"', pt_html)
            self.assertIn('href="/i18n/pt-BR/" hreflang="pt-BR" title="Portuguese (Brazil) (pt-BR)" aria-current="page"', pt_html)
            self.assertIn('class="i18n-strip-pending"', pt_html)
            self.assertIn('hreflang="pt-BR" href="https://faberlang.org/i18n/pt-BR/"', pt_html)

            changed2, errors2 = sync_i18n.sync_or_check(i18n_dir, sitemap, check_only=True)
            self.assertEqual(changed2, [])
            self.assertEqual(errors2, [])

    def test_rtl_locale_requires_dir_rtl(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            i18n_dir = root / "i18n"
            (i18n_dir / "ar").mkdir(parents=True)
            (i18n_dir / "index.html").write_text(
                make_page("en", "https://faberlang.org/i18n/"), encoding="utf-8"
            )
            (i18n_dir / "ar" / "index.html").write_text(
                make_page("ar", "https://faberlang.org/i18n/ar/", rtl=False), encoding="utf-8"
            )
            sitemap = root / "sitemap.xml"
            sitemap.write_text(
                '<?xml version="1.0" encoding="UTF-8"?>\n'
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                '  <url><loc>https://faberlang.org/i18n/</loc></url>\n'
                '  <url><loc>https://faberlang.org/i18n/ar/</loc></url>\n'
                '</urlset>\n',
                encoding="utf-8",
            )
            _, errors = sync_i18n.sync_or_check(i18n_dir, sitemap, check_only=False)
            self.assertTrue(any('dir="rtl"' in e for e in errors), errors)


if __name__ == "__main__":
    unittest.main()
