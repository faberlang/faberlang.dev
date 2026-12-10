#!/usr/bin/env python3
"""Populate accurate <lastmod> dates in a staged sitemap.xml using git history.

For every ``<url><loc>https://faberlang.org/...</loc></url>`` entry:
- Static pages under ``site/`` get their real ``git log -1 --format=%cs`` date
  (YYYY-MM-DD).
- Generated pages (such as ``/reference/current/...``) get ``--generated-date``
  (default: today's UTC date).
"""

from __future__ import annotations

import argparse
import datetime as dt
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse
from xml.etree import ElementTree as ET

SITEMAP_NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
ET.register_namespace("", SITEMAP_NS)


def git_lastmod(repo_root: Path, rel_path: str) -> str | None:
    res = subprocess.run(
        ["git", "-C", str(repo_root), "log", "-1", "--format=%cs", "--", rel_path],
        capture_output=True,
        text=True,
    )
    if res.returncode != 0:
        return None
    val = res.stdout.strip()
    return val if len(val) == 10 and val[4] == "-" and val[7] == "-" else None


def route_to_source_path(repo_root: Path, url_path: str) -> str | None:
    clean = url_path.lstrip("/")
    candidates: list[str] = []
    if not clean:
        candidates.append("site/index.html")
    elif clean.endswith("/"):
        candidates.append(f"site/{clean}index.html")
    else:
        candidates.append(f"site/{clean}")
        candidates.append(f"site/{clean}/index.html")
    for rel in candidates:
        if (repo_root / rel).is_file():
            return rel
    return None


def populate_lastmod(
    sitemap_path: Path,
    repo_root: Path,
    generated_date: str,
) -> int:
    tree = ET.parse(sitemap_path)
    root = tree.getroot()
    ns_tag = lambda name: f"{{{SITEMAP_NS}}}{name}"

    cache: dict[str, str | None] = {}
    updated = 0
    for url_el in root.findall(ns_tag("url")):
        loc_el = url_el.find(ns_tag("loc"))
        if loc_el is None or not loc_el.text:
            continue
        parsed = urlparse(loc_el.text.strip())
        src_rel = route_to_source_path(repo_root, parsed.path)
        lastmod: str | None = None
        if src_rel is not None:
            if src_rel not in cache:
                cache[src_rel] = git_lastmod(repo_root, src_rel)
            lastmod = cache[src_rel]
        if not lastmod:
            lastmod = generated_date

        lm_el = url_el.find(ns_tag("lastmod"))
        if lm_el is None:
            lm_el = ET.SubElement(url_el, ns_tag("lastmod"))
        lm_el.text = lastmod
        updated += 1

    ET.indent(tree, space="  ")
    tree.write(sitemap_path, encoding="utf-8", xml_declaration=True)
    # Ensure trailing newline
    text = sitemap_path.read_text(encoding="utf-8")
    if not text.endswith("\n"):
        sitemap_path.write_text(text + "\n", encoding="utf-8")
    return updated


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sitemap", type=Path, required=True, help="Path to staged sitemap.xml")
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument(
        "--generated-date",
        default=dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d"),
        help="Fallback YYYY-MM-DD date for build-generated routes",
    )
    args = parser.parse_args(argv)
    count = populate_lastmod(args.sitemap, args.repo_root, args.generated_date)
    print(f"Populated <lastmod> for {count} sitemap URL(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
