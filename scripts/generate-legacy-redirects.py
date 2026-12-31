#!/usr/bin/env python3
"""Generate GitHub Pages redirect stubs for pre-Silicon faberlang.dev URLs.

The 2026-12-07 Silicon rebuild dropped the generated ``dist/`` tree (``/en-US/``,
``/porta/``, locale-prefixed docs, ``.html`` corpus pages). Cloudflare 301s
``faberlang.dev/<path>`` to ``faberlang.org/<path>`` unchanged, so those old
paths 404. GitHub Pages cannot emit HTTP 301s for a static site; a same-host
page with ``rel=canonical`` plus a zero-delay meta refresh is the mechanism
search engines treat as a redirect (matching the existing ``/i18n/`` stubs).

Usage:
    python3 scripts/generate-legacy-redirects.py --site site
    python3 scripts/generate-legacy-redirects.py --print-cloudflare
    python3 scripts/generate-legacy-redirects.py --print-mapping | head
"""

from __future__ import annotations

import argparse
import html
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SOURCES = Path(__file__).resolve().parent / "legacy-redirect-sources.json"
BASE_URL = "https://faberlang.org"

# Longest-prefix wins. Keep this list in sync with --print-cloudflare.
# Targets are current Silicon routes; Paper 10 is intentionally absent.
PREFIX_RULES: tuple[tuple[str, str], ...] = (
    ("/en-US/language/tensor-compute", "/domains/compute/"),
    ("/en-US/language/locales", "/examples/"),
    ("/en-US/language/reader-locales", "/examples/"),
    ("/en-US/libraries/gradus", "/domains/compute/"),
    ("/en-US/libraries/inferentia", "/domains/compute/"),
    ("/en-US/libraries/triga", "/domains/graphics/"),
    ("/en-US/libraries/tela", "/domains/graphics/"),
    ("/en-US/libraries/norma", "/reference/current/"),
    ("/en-US/libraries/corpus", "/reference/current/"),
    ("/en-US/libraries", "/domains/"),
    ("/en-US/open-source", "/about/"),
    ("/en-US/localization", "/examples/"),
    ("/en-US/language", "/language/"),
    ("/en-US/start", "/start/"),
    ("/en-US/releases", "/releases/"),
    ("/en-US/reference", "/reference/current/"),
    ("/en-US/references", "/reference/current/"),
    ("/en-US/corpus", "/reference/current/"),
    ("/en-US/cheatsheet", "/reference/current/"),
    ("/en-US/compiler", "/language/"),
    ("/en-US/toolchain", "/start/"),
    ("/en-US/tooling", "/start/"),
    ("/en-US/targets", "/domains/compute/"),
    ("/en-US/examples", "/examples/"),
    ("/en-US/ecosystem", "/domains/"),
    ("/en-US/features", "/language/"),
    ("/en-US/history/releases", "/releases/"),
    ("/en-US/history", "/history/"),
    ("/en-US/syntax", "/language/"),
    ("/en-US/tutorial", "/start/"),
    ("/language/tensor-compute", "/domains/compute/"),
    ("/language/locales", "/examples/"),
    ("/language/reader-locales", "/examples/"),
    ("/libraries/gradus", "/domains/compute/"),
    ("/libraries/inferentia", "/domains/compute/"),
    ("/libraries/triga", "/domains/graphics/"),
    ("/libraries/tela", "/domains/graphics/"),
    ("/libraries/norma", "/reference/current/"),
    ("/libraries/corpus", "/reference/current/"),
    ("/libraries", "/domains/"),
    ("/open-source", "/about/"),
    ("/localization", "/examples/"),
    ("/cheatsheet", "/reference/current/"),
    ("/compiler", "/language/"),
    ("/corpus", "/reference/current/"),
    ("/ecosystem", "/domains/"),
    ("/features", "/language/"),
    ("/history/releases", "/releases/"),
    ("/syntax", "/language/"),
    ("/targets", "/domains/compute/"),
    ("/toolchain", "/start/"),
    ("/tooling", "/start/"),
    ("/tutorial", "/start/"),
    ("/references", "/reference/current/"),
    ("/porta", "/examples/"),
    ("/ar", "/examples/ar/"),
    ("/hi", "/examples/hi/"),
    ("/th-TH", "/examples/th-TH/"),
    ("/vi", "/examples/vi/"),
    ("/zh-Hans", "/examples/zh-Hans/"),
    ("/zh-Hant", "/examples/zh-Hant/"),
    ("/en-US", "/"),
)

# Compact Cloudflare bulk-redirect prefixes for faberlang.dev (longest first).
CLOUDFLARE_PREFIXES: tuple[tuple[str, str], ...] = (
    ("/en-US/language/tensor-compute", "/domains/compute/"),
    ("/en-US/language/locales", "/examples/"),
    ("/en-US/libraries/gradus", "/domains/compute/"),
    ("/en-US/libraries/inferentia", "/domains/compute/"),
    ("/en-US/libraries/triga", "/domains/graphics/"),
    ("/en-US/libraries/tela", "/domains/graphics/"),
    ("/en-US/libraries", "/domains/"),
    ("/en-US/open-source", "/about/"),
    ("/en-US/language", "/language/"),
    ("/en-US/start", "/start/"),
    ("/en-US/releases", "/releases/"),
    ("/en-US/reference", "/reference/current/"),
    ("/en-US/references", "/reference/current/"),
    ("/en-US/corpus", "/reference/current/"),
    ("/en-US/cheatsheet", "/reference/current/"),
    ("/en-US/compiler", "/language/"),
    ("/en-US/toolchain", "/start/"),
    ("/en-US/tooling", "/start/"),
    ("/en-US/targets", "/domains/compute/"),
    ("/en-US/examples", "/examples/"),
    ("/en-US/ecosystem", "/domains/"),
    ("/en-US/features", "/language/"),
    ("/en-US/history/releases", "/releases/"),
    ("/en-US/history", "/history/"),
    ("/en-US/syntax", "/language/"),
    ("/en-US/tutorial", "/start/"),
    ("/en-US/localization", "/examples/"),
    ("/en-US", "/"),
    ("/porta", "/examples/"),
    ("/open-source", "/about/"),
    ("/cheatsheet", "/reference/current/"),
    ("/compiler", "/language/"),
    ("/corpus", "/reference/current/"),
    ("/libraries", "/domains/"),
    ("/targets", "/domains/compute/"),
    ("/toolchain", "/start/"),
    ("/tooling", "/start/"),
    ("/tutorial", "/start/"),
    ("/syntax", "/language/"),
    ("/features", "/language/"),
    ("/history/releases", "/releases/"),
    ("/ecosystem", "/domains/"),
    ("/localization", "/examples/"),
    ("/references", "/reference/current/"),
    ("/ar", "/examples/ar/"),
    ("/hi", "/examples/hi/"),
    ("/th-TH", "/examples/th-TH/"),
    ("/vi", "/examples/vi/"),
    ("/zh-Hans", "/examples/zh-Hans/"),
    ("/zh-Hant", "/examples/zh-Hant/"),
)

REDIRECT_SITEMAP_PREFIXES: tuple[str, ...] = (
    "/en-US",
    "/porta",
    "/open-source",
    "/localization",
    "/cheatsheet",
    "/compiler",
    "/corpus",
    "/ecosystem",
    "/features",
    "/history/releases",
    "/libraries",
    "/syntax",
    "/targets",
    "/toolchain",
    "/tooling",
    "/tutorial",
    "/references",
    "/ar/",
    "/hi/",
    "/th-TH/",
    "/vi/",
    "/zh-Hans/",
    "/zh-Hant/",
)

STUB = """\
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title} — Faber</title>
<link rel="canonical" href="{canonical}">
<meta http-equiv="refresh" content="0; url={target}">
</head>
<body>
<p>Redirecting to <a href="{target}">{target}</a>…</p>
</body>
</html>
"""

REFRESH_MARK = 'http-equiv="refresh"'


def html_rel_to_url(rel: str) -> str:
    if rel == "index.html":
        return "/"
    if rel.endswith("/index.html"):
        return "/" + rel[: -len("index.html")]
    return "/" + rel


def map_target(url_path: str) -> str:
    """Map an old URL path to the closest current page."""
    path = url_path.split("?", 1)[0].split("#", 1)[0]
    if not path.startswith("/"):
        path = "/" + path
    lowered = path
    if "/papers/10" in lowered or "/10-" in lowered:
        raise ValueError(f"refusing to redirect retired Paper 10 path: {url_path}")
    for prefix, dest in PREFIX_RULES:
        if path == prefix or path.startswith(prefix + "/") or path.startswith(prefix + ".") or path == prefix + ".html":
            return dest
        # "/en-US" should match "/en-US/" and "/en-US" and "/en-US/foo"
        if prefix.rstrip("/") == path.rstrip("/") and prefix.rstrip("/"):
            return dest
    if path in ("/", "/index.html"):
        return "/"
    # Unprefixed current-tree leftovers such as /releases/faber-1.14.0.html
    if path.startswith("/releases"):
        return "/releases/"
    if path in ("/history", "/history/", "/history.html", "/history/index.html"):
        return "/history/"
    if path.startswith("/language"):
        return "/language/"
    if path.startswith("/start"):
        return "/start/"
    if path.startswith("/examples"):
        return "/examples/"
    if path.startswith("/reference"):
        return "/reference/current/"
    return "/"


def expand_write_rels(rel: str) -> list[str]:
    """Cover both trailing-slash (index.html) and .html forms."""
    outs: set[str] = set()
    if rel.endswith("/index.html"):
        stem = rel[: -len("/index.html")]
        outs.add(rel)
        outs.add(stem + ".html")
    elif rel == "index.html":
        outs.add(rel)
    elif rel.endswith(".html"):
        stem = rel[: -len(".html")]
        outs.add(rel)
        outs.add(stem + "/index.html")
    else:
        outs.add(rel)
    return sorted(outs)


def is_stub_html(text: str) -> bool:
    head = text[:2048]
    return REFRESH_MARK in head and 'rel="canonical"' in head


def is_owned_file(path: Path) -> bool:
    if not path.is_file():
        return False
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return True
    return not is_stub_html(text)


def sibling_dir_index(rel: str) -> str | None:
    if rel.endswith(".html") and not rel.endswith("/index.html") and rel != "index.html":
        return rel[: -len(".html")] + "/index.html"
    return None


def load_source_rels(sources_path: Path) -> list[str]:
    payload = json.loads(sources_path.read_text(encoding="utf-8"))
    files = payload.get("html_files")
    if not isinstance(files, list) or not files:
        raise SystemExit(f"{sources_path} has no html_files list")
    return [str(item) for item in files]


def stub_html(target: str) -> str:
    canonical = BASE_URL + target
    title = "Faber"
    return STUB.format(
        title=html.escape(title, quote=True),
        canonical=html.escape(canonical, quote=True),
        target=html.escape(target, quote=True),
    )


def is_redirect_url_path(path: str) -> bool:
    """True for legacy stub URLs that must stay out of the sitemap and IndexNow."""
    if not path.startswith("/"):
        path = "/" + path
    for prefix in REDIRECT_SITEMAP_PREFIXES:
        if prefix.endswith("/"):
            if path == prefix.rstrip("/") or path.startswith(prefix) or path == prefix.rstrip("/") + ".html":
                return True
        elif path == prefix or path.startswith(prefix + "/") or path == prefix + ".html":
            return True
    return False


def should_skip_rel(rel: str) -> bool:
    if rel in ("history/index.html", "history.html"):
        return True
    if rel == "index.html":
        return True
    if rel == "404.html" or rel.endswith("/404.html"):
        return True
    parts = rel.split("/")
    if parts[0] in {
        "assets",
        "papers",
        "agents",
        "domains",
        "i18n",
        "for-agents",
        "about",
        "merch",
        "playground",
        ".well-known",
    }:
        return True
    if rel.startswith("reference/current/"):
        return True
    if "/papers/10" in rel:
        return True
    return False


def generate(
    site_dir: Path,
    source_rels: list[str],
) -> dict[str, str]:
    """Write stubs into site_dir. Returns {site-relative file: target}."""
    written: dict[str, str] = {}
    for rel in source_rels:
        if should_skip_rel(rel):
            continue
        url = html_rel_to_url(rel)
        try:
            target = map_target(url)
        except ValueError:
            continue
        for write_rel in expand_write_rels(rel):
            if should_skip_rel(write_rel):
                continue
            dest = site_dir / write_rel
            # Never steal /language, /start, … from a real directory page.
            index_rel = sibling_dir_index(write_rel)
            if index_rel and is_owned_file(site_dir / index_rel):
                continue
            if write_rel.endswith("/index.html"):
                html_twin = write_rel[: -len("/index.html")] + ".html"
                if is_owned_file(site_dir / html_twin):
                    continue
            if is_owned_file(dest):
                continue
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(stub_html(target), encoding="utf-8")
            written[write_rel] = target
    return written


def print_cloudflare() -> None:
    print("# Compact Cloudflare 301 prefixes for faberlang.dev → faberlang.org")
    print("# Apply longest-prefix-first. Source host: faberlang.dev; dest host: faberlang.org.")
    print("# Do not add a rule for retired Paper 10 paths.")
    print("# source_path_prefix\tdestination")
    for src, dest in sorted(CLOUDFLARE_PREFIXES, key=lambda item: (-len(item[0]), item[0])):
        print(f"{src}\t{BASE_URL}{dest}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", type=Path, help="Site root to write stubs into")
    parser.add_argument("--sources", type=Path, default=DEFAULT_SOURCES)
    parser.add_argument("--print-cloudflare", action="store_true")
    parser.add_argument("--print-mapping", action="store_true", help="Print url -> target for recovered paths")
    args = parser.parse_args(argv)

    if args.print_cloudflare:
        print_cloudflare()
        return 0

    source_rels = load_source_rels(args.sources)

    if args.print_mapping:
        for rel in source_rels:
            if should_skip_rel(rel):
                continue
            url = html_rel_to_url(rel)
            print(f"{url}\t{map_target(url)}")
        return 0

    if args.site is None:
        parser.error("--site is required unless --print-cloudflare / --print-mapping")

    written = generate(args.site, source_rels)
    print(f"Wrote {len(written)} redirect stub(s) under {args.site}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
