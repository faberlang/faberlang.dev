#!/usr/bin/env python3
"""Synchronize and validate the /examples/ reader-locale ledger, hreflang tags, and sitemap.

Zero external dependencies (stdlib Python 3.11+).

Usage:
  python3 scripts/sync-i18n.py          # Sync ledger + hreflang blocks across site/examples/
  python3 scripts/sync-i18n.py --check  # Verify all /examples/ pages and sitemap.xml are in sync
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
EXAMPLES_DIR = SITE_DIR / "examples"
I18N_DIR = EXAMPLES_DIR  # compatibility alias for sibling scripts/tests
SITEMAP_PATH = SITE_DIR / "sitemap.xml"

GRID_START = "<!-- i18n-grid:start -->"
GRID_END = "<!-- i18n-grid:end -->"
HREFLANG_START = "<!-- i18n-hreflang:start -->"
HREFLANG_END = "<!-- i18n-hreflang:end -->"

REGIONS: tuple[str, ...] = (
    "Europe & Americas",
    "Middle East & South Asia",
    "East & Southeast Asia",
)


@dataclass(frozen=True)
class LedgerStrings:
    title: str
    bundled_fmt: str
    live_fmt: str
    paper_label: str
    regions: dict[str, str]


LEDGER_STRINGS: dict[str, LedgerStrings] = {
    "en": LedgerStrings(
        title="Reader locales",
        bundled_fmt="{n} bundled",
        live_fmt="{live} of {total} live",
        paper_label="Paper 04 →",
        regions={
            "Europe & Americas": "Europe & Americas",
            "Middle East & South Asia": "Middle East & South Asia",
            "East & Southeast Asia": "East & Southeast Asia",
        },
    ),
    "de": LedgerStrings(
        title="Sprachumgebungen",
        bundled_fmt="{n} integriert",
        live_fmt="{live} von {total} aktiv",
        paper_label="Paper 04 →",
        regions={
            "Europe & Americas": "Europa & Amerika",
            "Middle East & South Asia": "Naher Osten & Südasien",
            "East & Southeast Asia": "Ost- & Südostasien",
        },
    ),
    "es": LedgerStrings(
        title="Locales de lectura",
        bundled_fmt="{n} integrados",
        live_fmt="{live} de {total} activos",
        paper_label="Artículo 04 →",
        regions={
            "Europe & Americas": "Europa y América",
            "Middle East & South Asia": "Medio Oriente y Sur de Asia",
            "East & Southeast Asia": "Asia Oriental y Sudeste",
        },
    ),
    "fr": LedgerStrings(
        title="Locales de lecture",
        bundled_fmt="{n} intégrées",
        live_fmt="{live} sur {total} actives",
        paper_label="Article 04 →",
        regions={
            "Europe & Americas": "Europe et Amériques",
            "Middle East & South Asia": "Moyen-Orient et Asie du Sud",
            "East & Southeast Asia": "Asie de l'Est et du Sud-Est",
        },
    ),
    "la": LedgerStrings(
        title="Sermones lectoris",
        bundled_fmt="{n} inclusi",
        live_fmt="{live} ex {total} vivi",
        paper_label="Commentarius 04 →",
        regions={
            "Europe & Americas": "Europa et America",
            "Middle East & South Asia": "Oriens Medius et Asia Australis",
            "East & Southeast Asia": "Asia Orientalis",
        },
    ),
    "pt-BR": LedgerStrings(
        title="Idiomas de leitura",
        bundled_fmt="{n} integrados",
        live_fmt="{live} de {total} ativos",
        paper_label="Artigo 04 →",
        regions={
            "Europe & Americas": "Europa e Américas",
            "Middle East & South Asia": "Oriente Médio e Sul da Ásia",
            "East & Southeast Asia": "Leste e Sudeste Asiático",
        },
    ),
    "ru": LedgerStrings(
        title="Языковые локали",
        bundled_fmt="{n} встроено",
        live_fmt="{live} из {total} доступно",
        paper_label="Статья 04 →",
        regions={
            "Europe & Americas": "Европа и Америка",
            "Middle East & South Asia": "Ближний Восток и Южная Азия",
            "East & Southeast Asia": "Восточная и Юго-Вост. Азия",
        },
    ),
    "ar": LedgerStrings(
        title="لغات القراءة",
        bundled_fmt="{n} مدمجة",
        live_fmt="{live} من {total} متاحة",
        paper_label="الورقة 04 ←",
        regions={
            "Europe & Americas": "أوروبا والأمريكتان",
            "Middle East & South Asia": "الشرق الأوسط وجنوب آسيا",
            "East & Southeast Asia": "شرق وجنوب شرق آسيا",
        },
    ),
    "he": LedgerStrings(
        title="שפות קריאה",
        bundled_fmt="{n} מובנות",
        live_fmt="{live} מתוך {total} זמינות",
        paper_label="מאמר 04 ←",
        regions={
            "Europe & Americas": "אירופה ואמריקה",
            "Middle East & South Asia": "המזרח התיכון ודרום אסיה",
            "East & Southeast Asia": "מזרח ודרום-מזרח אסיה",
        },
    ),
    "hi": LedgerStrings(
        title="पठन लोकेल",
        bundled_fmt="{n} अंतर्निहित",
        live_fmt="{total} में से {live} सक्रिय",
        paper_label="शोधपत्र 04 →",
        regions={
            "Europe & Americas": "यूरोप और अमेरिका",
            "Middle East & South Asia": "मध्य पूर्व और दक्षिण एशिया",
            "East & Southeast Asia": "पूर्व और दक्षिण-पूर्व एशिया",
        },
    ),
    "th-TH": LedgerStrings(
        title="ภาษาการอ่าน",
        bundled_fmt="ในตัว {n} ภาษา",
        live_fmt="พร้อมใช้ {live} จาก {total}",
        paper_label="เอกสาร 04 →",
        regions={
            "Europe & Americas": "ยุโรปและอเมริกา",
            "Middle East & South Asia": "ตะวันออกกลางและเอเชียใต้",
            "East & Southeast Asia": "เอเชียตะวันออกและอาเซียน",
        },
    ),
    "vi": LedgerStrings(
        title="Ngôn ngữ đọc",
        bundled_fmt="{n} tích hợp",
        live_fmt="{live}/{total} khả dụng",
        paper_label="Bài viết 04 →",
        regions={
            "Europe & Americas": "Châu Âu & Châu Mỹ",
            "Middle East & South Asia": "Trung Đông & Nam Á",
            "East & Southeast Asia": "Đông Á & Đông Nam Á",
        },
    ),
    "zh-Hans": LedgerStrings(
        title="阅读语言",
        bundled_fmt="内置 {n} 种",
        live_fmt="已上线 {live}/{total}",
        paper_label="论文 04 →",
        regions={
            "Europe & Americas": "欧洲与美洲",
            "Middle East & South Asia": "中东与南亚",
            "East & Southeast Asia": "东亚与东南亚",
        },
    ),
    "zh-Hant": LedgerStrings(
        title="閱讀語言",
        bundled_fmt="內建 {n} 種",
        live_fmt="已上線 {live}/{total}",
        paper_label="論文 04 →",
        regions={
            "Europe & Americas": "歐洲與美洲",
            "Middle East & South Asia": "中東與南亞",
            "East & Southeast Asia": "東亞與東南亞",
        },
    ),
}


@dataclass(frozen=True)
class LocaleSpec:
    code: str
    native_name: str
    english_name: str
    flag: str
    direction: str = "ltr"
    script_axis: str = ""
    region: str = "Europe & Americas"


# Canonical order for the /examples/ reader-locale ledger.
# Adding a new locale: append its LocaleSpec here, create site/examples/<code>/index.html,
# add its URL to site/sitemap.xml, and run `python3 scripts/sync-i18n.py`.
LOCALES: tuple[LocaleSpec, ...] = (
    LocaleSpec("en", "English", "English", "🇺🇸", "ltr", "Latin · base", "Europe & Americas"),
    LocaleSpec("de", "Deutsch", "German", "🇩🇪", "ltr", "Latin · compounds", "Europe & Americas"),
    LocaleSpec("es", "Español", "Spanish", "🇪🇸", "ltr", "Latin · diacritics", "Europe & Americas"),
    LocaleSpec("fr", "Français", "French", "🇫🇷", "ltr", "Latin · diacritics", "Europe & Americas"),
    LocaleSpec("la", "Latina", "Latin", "🏛️", "ltr", "Latin · canonical keys", "Europe & Americas"),
    LocaleSpec("pt-BR", "Português (BR)", "Portuguese (Brazil)", "🇧🇷", "ltr", "Latin · diacritics", "Europe & Americas"),
    LocaleSpec("ru", "Русский", "Russian", "🇷🇺", "ltr", "Cyrillic", "Europe & Americas"),
    LocaleSpec("ar", "العربية", "Arabic", "🌐", "rtl", "Arabic · RTL bidi", "Middle East & South Asia"),
    LocaleSpec("he", "עברית", "Hebrew", "🇮🇱", "rtl", "Hebrew · RTL bidi", "Middle East & South Asia"),
    LocaleSpec("hi", "हिन्दी", "Hindi", "🇮🇳", "ltr", "Devanagari · grapheme", "Middle East & South Asia"),
    LocaleSpec("th-TH", "ภาษาไทย", "Thai", "🇹🇭", "ltr", "Thai · unspaced", "East & Southeast Asia"),
    LocaleSpec("vi", "Tiếng Việt", "Vietnamese", "🇻🇳", "ltr", "Latin · stacked tones", "East & Southeast Asia"),
    LocaleSpec("zh-Hans", "简体中文", "Chinese (Simplified)", "🇨🇳", "ltr", "Simplified Han", "East & Southeast Asia"),
    LocaleSpec("zh-Hant", "繁體中文", "Chinese (Traditional)", "🇹🇼", "ltr", "Traditional Han", "East & Southeast Asia"),
)

LOCALE_BY_CODE: dict[str, LocaleSpec] = {loc.code: loc for loc in LOCALES}


def locale_href(code: str) -> str:
    """Site-relative URL for a locale showcase (English is canonical at /examples/)."""
    return "/examples/" if code == "en" else f"/examples/{code}/"


def locale_canonical(code: str) -> str:
    return f"{BASE_URL}{locale_href(code)}"


def locale_page_path(examples_dir: Path, code: str) -> Path:
    return (examples_dir / "index.html") if code == "en" else (examples_dir / code / "index.html")


def discover_live_locales(examples_dir: Path) -> set[str]:
    live: set[str] = set()
    for loc in LOCALES:
        if locale_page_path(examples_dir, loc.code).is_file():
            live.add(loc.code)
    return live


def render_hreflang_block(live_codes: set[str]) -> str:
    lines = [
        HREFLANG_START,
        f'<link rel="alternate" hreflang="x-default" href="{BASE_URL}/examples/">',
    ]
    for loc in LOCALES:
        if loc.code in live_codes:
            lines.append(
                f'<link rel="alternate" hreflang="{html.escape(loc.code, quote=True)}" '
                f'href="{html.escape(locale_canonical(loc.code), quote=True)}">'
            )
    lines.append(HREFLANG_END)
    return "\n".join(lines)


def render_grid_block(live_codes: set[str], active_code: str | None) -> str:
    live_count = len(live_codes)
    total_count = len(LOCALES)
    active_loc = LOCALE_BY_CODE.get(active_code or "en", LOCALE_BY_CODE["en"])
    strings = LEDGER_STRINGS.get(active_loc.code, LEDGER_STRINGS["en"])
    direction = active_loc.direction
    count_label = (
        strings.bundled_fmt.format(n=live_count)
        if live_count == total_count
        else strings.live_fmt.format(live=live_count, total=total_count)
    )

    lines = [
        GRID_START,
        f'  <nav class="locale-ledger" dir="{direction}" aria-label="{html.escape(strings.title, quote=True)}">',
        '    <div class="locale-ledger-head">',
        f'      <span class="locale-ledger-title">{html.escape(strings.title)}</span>',
        f'      <span class="locale-ledger-meta">{html.escape(count_label)} · <code>faber convert --to &lt;locale&gt;</code> · <a href="/papers/04-sealed-locales/">{html.escape(strings.paper_label)}</a></span>',
        '    </div>',
        '    <dl class="locale-ledger-rows">',
    ]

    for region in REGIONS:
        members = [loc for loc in LOCALES if loc.region == region]
        if not members:
            continue
        region_label = strings.regions.get(region, region)
        lines.append('      <div class="locale-ledger-row">')
        lines.append(f'        <dt class="locale-ledger-region">{html.escape(region_label)}</dt>')
        lines.append('        <dd class="locale-ledger-codes">')
        for idx, loc in enumerate(members):
            if idx > 0:
                lines.append('          <span class="locale-ledger-sep" aria-hidden="true">·</span>')
            code_esc = html.escape(loc.code, quote=True)
            href_esc = html.escape(locale_href(loc.code), quote=True)
            tooltip = f"{loc.native_name} — {loc.english_name} ({loc.code})"
            if loc.script_axis:
                tooltip += f" · {loc.script_axis}"
            if loc.code in live_codes:
                cur = ' aria-current="page"' if loc.code == active_code else ""
                lines.append(
                    f'          <a href="{href_esc}" hreflang="{code_esc}" '
                    f'title="{html.escape(tooltip, quote=True)}"{cur}>{code_esc}</a>'
                )
            else:
                lines.append(
                    f'          <span class="locale-ledger-pending" aria-disabled="true" '
                    f'title="{html.escape(tooltip + " — translation in progress", quote=True)}">{code_esc}</span>'
                )
        lines.append('        </dd>')
        lines.append('      </div>')

    lines.extend([
        '    </dl>',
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


def validate_page_metadata(path: Path, text: str, locale: LocaleSpec) -> list[str]:
    errors: list[str] = []
    expected_lang = locale.code
    if f'<html lang="{expected_lang}">' not in text:
        errors.append(f'{path}: expected <html lang="{expected_lang}">')

    expected_canonical = locale_canonical(locale.code)
    if f'<link rel="canonical" href="{expected_canonical}">' not in text:
        errors.append(f"{path}: expected canonical {expected_canonical}")

    if '<a href="/examples/" aria-current="page">Examples</a>' not in text:
        errors.append(f"{path}: expected active /examples/ link in topnav")

    if locale.direction == "rtl" and not re.search(
        r'<div\b[^>]*class="[^"]*\bi18n-localized\b[^"]*"[^>]*\bdir="rtl"', text
    ):
        errors.append(f'{path}: RTL locale {locale.code} must set dir="rtl" on localized content')

    return errors


def check_sitemap(sitemap_path: Path, live_codes: set[str]) -> list[str]:
    errors: list[str] = []
    if not sitemap_path.is_file():
        return [f"Missing sitemap: {sitemap_path}"]
    tree = ET.parse(sitemap_path)
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    locs = {el.text.strip() for el in tree.findall(".//sm:loc", ns) if el.text}
    required = [locale_canonical(loc.code) for loc in LOCALES if loc.code in live_codes]
    for url in required:
        if url not in locs:
            errors.append(f"{sitemap_path}: missing <loc>{url}</loc>")
    return errors


def sync_or_check(
    examples_dir: Path = EXAMPLES_DIR,
    sitemap_path: Path = SITEMAP_PATH,
    check_only: bool = False,
) -> tuple[list[Path], list[str]]:
    changed: list[Path] = []
    errors: list[str] = []

    if not examples_dir.is_dir():
        return changed, [f"Missing directory: {examples_dir}"]

    # Catch unknown locale directories not registered in LOCALES (en/ is an optional redirect stub).
    for child in sorted(examples_dir.iterdir()):
        if child.is_dir() and (child / "index.html").is_file() and child.name not in LOCALE_BY_CODE:
            errors.append(f"{child}: locale directory is not registered in scripts/sync-i18n.py LOCALES")

    live_codes = discover_live_locales(examples_dir)
    hreflang_block = render_hreflang_block(live_codes)

    targets: list[tuple[Path, LocaleSpec]] = [
        (locale_page_path(examples_dir, loc.code), loc)
        for loc in LOCALES
        if loc.code in live_codes
    ]

    for page_path, loc in targets:
        if not page_path.is_file():
            errors.append(f"Missing page: {page_path}")
            continue
        original = page_path.read_text(encoding="utf-8")
        try:
            updated = replace_marked_block(original, HREFLANG_START, HREFLANG_END, hreflang_block)
            grid_block = render_grid_block(live_codes, loc.code)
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
        help="Verify /examples/ pages and sitemap.xml without modifying files.",
    )
    args = parser.parse_args(argv)

    changed, errors = sync_or_check(check_only=args.check)
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    if args.check:
        live = sorted(discover_live_locales(EXAMPLES_DIR))
        print(f"OK: /examples/ in sync ({len(live)}/{len(LOCALES)} live: {', '.join(live)})")
    else:
        print(f"Synced /examples/ ({len(changed)} file(s) updated).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
