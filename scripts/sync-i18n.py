#!/usr/bin/env python3
"""Synchronize and validate the /i18n/ locale selector grid, hreflang tags, and sitemap.

Zero external dependencies (stdlib Python 3.11+).

Usage:
  python3 scripts/sync-i18n.py          # Sync grid + hreflang blocks across site/i18n/
  python3 scripts/sync-i18n.py --check  # Verify all /i18n/ pages and sitemap.xml are in sync
"""

from __future__ import annotations

import argparse
import html
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from xml.etree import ElementTree as ET

BASE_URL = "https://faberlang.org"
REPO_ROOT = Path(__file__).resolve().parent.parent
SITE_DIR = REPO_ROOT / "site"
I18N_DIR = SITE_DIR / "i18n"
SITEMAP_PATH = SITE_DIR / "sitemap.xml"

GRID_START = "<!-- i18n-grid:start -->"
GRID_END = "<!-- i18n-grid:end -->"
HREFLANG_START = "<!-- i18n-hreflang:start -->"
HREFLANG_END = "<!-- i18n-hreflang:end -->"


@dataclass(frozen=True)
class LocaleSpec:
    code: str
    native_name: str
    english_name: str
    flag: str
    direction: str = "ltr"
    script_axis: str = ""


# Canonical order for the /i18n/ locale selector grid.
# Adding a new locale: append its LocaleSpec here, create site/i18n/<code>/index.html,
# add its URL to site/sitemap.xml, and run `python3 scripts/sync-i18n.py`.
LOCALES: tuple[LocaleSpec, ...] = (
    LocaleSpec("en", "English", "English", "🇺🇸", "ltr", "Latin · base"),
    LocaleSpec("ar", "العربية", "Arabic", "🌐", "rtl", "Arabic · RTL bidi"),
    LocaleSpec("de", "Deutsch", "German", "🇩🇪", "ltr", "Latin · compounds"),
    LocaleSpec("es", "Español", "Spanish", "🇪🇸", "ltr", "Latin · diacritics"),
    LocaleSpec("fr", "Français", "French", "🇫🇷", "ltr", "Latin · diacritics"),
    LocaleSpec("he", "עברית", "Hebrew", "🇮🇱", "rtl", "Hebrew · RTL bidi"),
    LocaleSpec("hi", "हिन्दी", "Hindi", "🇮🇳", "ltr", "Devanagari · grapheme"),
    LocaleSpec("la", "Latina", "Latin", "🏛️", "ltr", "Latin · canonical keys"),
    LocaleSpec("pt-BR", "Português (BR)", "Portuguese (Brazil)", "🇧🇷", "ltr", "Latin · diacritics"),
    LocaleSpec("ru", "Русский", "Russian", "🇷🇺", "ltr", "Cyrillic"),
    LocaleSpec("th-TH", "ภาษาไทย", "Thai", "🇹🇭", "ltr", "Thai · unspaced"),
    LocaleSpec("vi", "Tiếng Việt", "Vietnamese", "🇻🇳", "ltr", "Latin · stacked tones"),
    LocaleSpec("zh-Hans", "简体中文", "Chinese (Simplified)", "🇨🇳", "ltr", "Simplified Han"),
    LocaleSpec("zh-Hant", "繁體中文", "Chinese (Traditional)", "🇹🇼", "ltr", "Traditional Han"),
)

LOCALE_BY_CODE: dict[str, LocaleSpec] = {loc.code: loc for loc in LOCALES}


def discover_live_locales(i18n_dir: Path) -> set[str]:
    live: set[str] = set()
    for loc in LOCALES:
        if (i18n_dir / loc.code / "index.html").is_file():
            live.add(loc.code)
    return live


def render_hreflang_block(live_codes: set[str]) -> str:
    lines = [
        HREFLANG_START,
        f'<link rel="alternate" hreflang="x-default" href="{BASE_URL}/i18n/">',
    ]
    for loc in LOCALES:
        if loc.code in live_codes:
            lines.append(
                f'<link rel="alternate" hreflang="{html.escape(loc.code, quote=True)}" '
                f'href="{BASE_URL}/i18n/{html.escape(loc.code, quote=True)}/">'
            )
    lines.append(HREFLANG_END)
    return "\n".join(lines)


def render_grid_block(live_codes: set[str], active_code: str | None) -> str:
    live_count = len(live_codes)
    total_count = len(LOCALES)
    count_label = (
        f"{live_count} locales"
        if live_count == total_count
        else f"{live_count} of {total_count} live"
    )

    if active_code is not None:
        lines = [
            GRID_START,
            '  <nav class="i18n-strip" aria-label="Localized showcase pages">',
            f'    <a class="i18n-strip-all" href="/i18n/">← All {live_count} locales</a>',
            '    <ul class="i18n-strip-codes">',
        ]
        for loc in LOCALES:
            code_esc = html.escape(loc.code, quote=True)
            en_esc = html.escape(loc.english_name, quote=True)
            if loc.code in live_codes:
                cur = ' aria-current="page"' if loc.code == active_code else ""
                lines.append(
                    f'      <li><a href="/i18n/{code_esc}/" hreflang="{code_esc}" '
                    f'title="{en_esc} ({code_esc})"{cur}>{code_esc}</a></li>'
                )
            else:
                lines.append(
                    f'      <li><span class="i18n-strip-pending" aria-disabled="true" '
                    f'title="{en_esc} ({code_esc}) — translation in progress">{code_esc}</span></li>'
                )
        lines.extend([
            '    </ul>',
            '  </nav>',
            f'  {GRID_END}',
        ])
        return "\n".join(lines)

    lines = [
        GRID_START,
        '  <nav class="i18n-ledger" aria-label="Localized showcase pages">',
        '    <div class="i18n-ledger-head">',
        '      <h2 class="i18n-ledger-title">Reader locales</h2>',
        f'      <span class="i18n-ledger-meta">{count_label} · <code>faber convert --to &lt;locale&gt;</code></span>',
        '    </div>',
        '    <div class="i18n-ledger-grid">',
    ]
    for loc in LOCALES:
        code_esc = html.escape(loc.code, quote=True)
        native_esc = html.escape(loc.native_name, quote=True)
        en_esc = html.escape(loc.english_name, quote=True)
        axis_esc = html.escape(loc.script_axis, quote=True)
        if loc.code in live_codes:
            lines.append(
                f'      <a class="i18n-ledger-row" href="/i18n/{code_esc}/" hreflang="{code_esc}" '
                f'title="{en_esc} ({code_esc})">'
                f'<span class="i18n-ledger-code">{code_esc}</span>'
                f'<span class="i18n-ledger-name" lang="{code_esc}">{native_esc}</span>'
                f'<span class="i18n-ledger-axis">{axis_esc}</span>'
                f'</a>'
            )
        else:
            lines.append(
                f'      <span class="i18n-ledger-row i18n-pending" aria-disabled="true" '
                f'title="{en_esc} ({code_esc}) — translation in progress">'
                f'<span class="i18n-ledger-code">{code_esc}</span>'
                f'<span class="i18n-ledger-name" lang="{code_esc}">{native_esc}</span>'
                f'<span class="i18n-ledger-axis">Soon</span>'
                f'</span>'
            )
    lines.extend([
        '    </div>',
        '  </nav>',
        f'  {GRID_END}',
    ])
    return "\n".join(lines)


def replace_marked_block(text: str, start_marker: str, end_marker: str, replacement: str) -> str:
    pattern = re.compile(
        rf"[ \t]*{re.escape(start_marker)}.*?{re.escape(end_marker)}",
        re.S,
    )
    if not pattern.search(text):
        raise ValueError(f"Missing markers {start_marker} .. {end_marker}")
    return pattern.sub(lambda _: replacement, text, count=1)


def validate_page_metadata(path: Path, text: str, locale: LocaleSpec | None) -> list[str]:
    errors: list[str] = []
    expected_lang = locale.code if locale else "en"
    if f'<html lang="{expected_lang}">' not in text:
        errors.append(f"{path}: expected <html lang=\"{expected_lang}\">")

    expected_canonical = (
        f'{BASE_URL}/i18n/{locale.code}/' if locale else f'{BASE_URL}/i18n/'
    )
    if f'<link rel="canonical" href="{expected_canonical}">' not in text:
        errors.append(f"{path}: expected canonical {expected_canonical}")

    if '<a href="/i18n/" aria-current="page">i18n</a>' not in text:
        errors.append(f"{path}: expected active /i18n/ link in topnav")

    if locale and locale.direction == "rtl":
        if 'dir="rtl"' not in text:
            errors.append(f"{path}: RTL locale {locale.code} must set dir=\"rtl\" on localized content")

    return errors


def check_sitemap(sitemap_path: Path, live_codes: set[str]) -> list[str]:
    errors: list[str] = []
    if not sitemap_path.is_file():
        return [f"Missing sitemap: {sitemap_path}"]
    tree = ET.parse(sitemap_path)
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    locs = {el.text.strip() for el in tree.findall(".//sm:loc", ns) if el.text}
    required = [f"{BASE_URL}/i18n/"] + [
        f"{BASE_URL}/i18n/{loc.code}/" for loc in LOCALES if loc.code in live_codes
    ]
    for url in required:
        if url not in locs:
            errors.append(f"{sitemap_path}: missing <loc>{url}</loc>")
    return errors


def sync_or_check(
    i18n_dir: Path = I18N_DIR,
    sitemap_path: Path = SITEMAP_PATH,
    check_only: bool = False,
) -> tuple[list[Path], list[str]]:
    changed: list[Path] = []
    errors: list[str] = []

    if not i18n_dir.is_dir():
        return changed, [f"Missing directory: {i18n_dir}"]

    # Catch unknown locale directories not registered in LOCALES.
    for child in sorted(i18n_dir.iterdir()):
        if child.is_dir() and (child / "index.html").is_file() and child.name not in LOCALE_BY_CODE:
            errors.append(f"{child}: locale directory is not registered in scripts/sync-i18n.py LOCALES")

    live_codes = discover_live_locales(i18n_dir)
    hreflang_block = render_hreflang_block(live_codes)

    targets: list[tuple[Path, LocaleSpec | None]] = [(i18n_dir / "index.html", None)]
    for loc in LOCALES:
        if loc.code in live_codes:
            targets.append((i18n_dir / loc.code / "index.html", loc))

    for page_path, loc in targets:
        if not page_path.is_file():
            errors.append(f"Missing page: {page_path}")
            continue
        original = page_path.read_text(encoding="utf-8")
        try:
            updated = replace_marked_block(original, HREFLANG_START, HREFLANG_END, hreflang_block)
            grid_block = render_grid_block(live_codes, loc.code if loc else None)
            updated = replace_marked_block(updated, GRID_START, GRID_END, grid_block)
        except ValueError as exc:
            errors.append(f"{page_path}: {exc}")
            continue

        errors.extend(validate_page_metadata(page_path, updated, loc))

        if updated != original:
            if check_only:
                errors.append(f"{page_path}: out of sync (run `python3 scripts/sync-i18n.py`)")
            else:
                page_path.write_text(updated, encoding="utf-8")
                changed.append(page_path)

    errors.extend(check_sitemap(sitemap_path, live_codes))
    return changed, errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify /i18n/ pages and sitemap.xml without modifying files.",
    )
    args = parser.parse_args(argv)

    changed, errors = sync_or_check(check_only=args.check)
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    if args.check:
        live = sorted(discover_live_locales(I18N_DIR))
        print(f"OK: /i18n/ in sync ({len(live)}/{len(LOCALES)} live: {', '.join(live)})")
    else:
        print(f"Synced /i18n/ ({len(changed)} file(s) updated).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
