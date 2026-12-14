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
  <a href="/examples/" aria-current="page">Examples</a>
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
            examples_dir = root / "examples"
            (examples_dir / "pt-BR").mkdir(parents=True)
            (examples_dir / "index.html").write_text(
                make_page("en", "https://faberlang.org/examples/"), encoding="utf-8"
            )
            (examples_dir / "pt-BR" / "index.html").write_text(
                make_page("pt-BR", "https://faberlang.org/examples/pt-BR/"), encoding="utf-8"
            )
            sitemap = root / "sitemap.xml"
            sitemap.write_text(
                '<?xml version="1.0" encoding="UTF-8"?>\n'
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                '  <url><loc>https://faberlang.org/examples/</loc></url>\n'
                '  <url><loc>https://faberlang.org/examples/pt-BR/</loc></url>\n'
                '</urlset>\n',
                encoding="utf-8",
            )

            changed, errors = sync_i18n.sync_or_check(examples_dir, sitemap, check_only=False)
            self.assertEqual(errors, [])
            self.assertEqual(len(changed), 2)

            en_html = (examples_dir / "index.html").read_text(encoding="utf-8")
            self.assertIn('class="locale-ledger"', en_html)
            self.assertIn('Europe &amp; Americas', en_html)
            self.assertIn('Middle East &amp; South Asia', en_html)
            self.assertIn('East &amp; Southeast Asia', en_html)
            self.assertIn('href="/examples/" hreflang="en"', en_html)
            self.assertIn('aria-current="page">en</a>', en_html)
            self.assertIn('class="locale-ledger-pending"', en_html)

            pt_html = (examples_dir / "pt-BR" / "index.html").read_text(encoding="utf-8")
            self.assertIn('class="locale-ledger"', pt_html)
            self.assertIn('Idiomas de leitura', pt_html)
            self.assertIn('Europa e Américas', pt_html)
            self.assertIn('Oriente Médio e Sul da Ásia', pt_html)
            self.assertIn('Leste e Sudeste Asiático', pt_html)
            self.assertIn('Artigo 04 →', pt_html)
            self.assertIn('href="/examples/pt-BR/" hreflang="pt-BR"', pt_html)
            self.assertIn('aria-current="page">pt-BR</a>', pt_html)
            self.assertIn('hreflang="pt-BR" href="https://faberlang.org/examples/pt-BR/"', pt_html)

            changed2, errors2 = sync_i18n.sync_or_check(examples_dir, sitemap, check_only=True)
            self.assertEqual(changed2, [])
            self.assertEqual(errors2, [])

    def test_every_registered_locale_has_ledger_translations_and_rtl_dir(self) -> None:
        for loc in sync_i18n.LOCALES:
            self.assertIn(loc.code, sync_i18n.LEDGER_STRINGS)
            strings = sync_i18n.LEDGER_STRINGS[loc.code]
            for region in sync_i18n.REGIONS:
                self.assertIn(region, strings.regions)
        ar_block = sync_i18n.render_grid_block({"en", "ar"}, "ar")
        self.assertIn('<nav class="locale-ledger" dir="rtl"', ar_block)
        self.assertIn("لغات القراءة", ar_block)
        self.assertIn("أوروبا والأمريكتان", ar_block)
        self.assertIn("الورقة 04 ←", ar_block)

    def test_rtl_locale_requires_dir_rtl(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            examples_dir = root / "examples"
            (examples_dir / "ar").mkdir(parents=True)
            (examples_dir / "index.html").write_text(
                make_page("en", "https://faberlang.org/examples/"), encoding="utf-8"
            )
            (examples_dir / "ar" / "index.html").write_text(
                make_page("ar", "https://faberlang.org/examples/ar/", rtl=False), encoding="utf-8"
            )
            sitemap = root / "sitemap.xml"
            sitemap.write_text(
                '<?xml version="1.0" encoding="UTF-8"?>\n'
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                '  <url><loc>https://faberlang.org/examples/</loc></url>\n'
                '  <url><loc>https://faberlang.org/examples/ar/</loc></url>\n'
                '</urlset>\n',
                encoding="utf-8",
            )
            _, errors = sync_i18n.sync_or_check(examples_dir, sitemap, check_only=False)
            self.assertTrue(any('dir="rtl"' in e for e in errors), errors)


if __name__ == "__main__":
    unittest.main()
