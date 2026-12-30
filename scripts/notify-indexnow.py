#!/usr/bin/env python3
"""Submit live faberlang.org sitemap URLs to IndexNow after GitHub Pages deploy."""

from __future__ import annotations

import argparse
import importlib.util
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlparse
from xml.etree import ElementTree as ET

SITEMAP_NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
INDEXNOW_ENDPOINT = "https://api.indexnow.org/indexnow"
MAX_URLS_PER_BATCH = 10000


_LEGACY_REDIRECTS = None


def _legacy_redirects():
    global _LEGACY_REDIRECTS
    if _LEGACY_REDIRECTS is None:
        spec = importlib.util.spec_from_file_location(
            "generate_legacy_redirects",
            Path(__file__).resolve().parent / "generate-legacy-redirects.py",
        )
        assert spec is not None and spec.loader is not None
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _LEGACY_REDIRECTS = mod
    return _LEGACY_REDIRECTS


def _is_legacy_redirect_path(path: str) -> bool:
    return bool(_legacy_redirects().is_redirect_url_path(path))


def parse_sitemap_urls(xml_bytes: bytes, expected_host: str) -> list[str]:
    root = ET.fromstring(xml_bytes)
    urls: list[str] = []
    seen: set[str] = set()
    for url_el in root.findall(f"{SITEMAP_NS}url"):
        loc_el = url_el.find(f"{SITEMAP_NS}loc")
        if loc_el is None or not loc_el.text:
            continue
        url = loc_el.text.strip()
        parsed = urlparse(url)
        if parsed.scheme != "https" or parsed.netloc != expected_host:
            continue
        if parsed.path in ("/404.html", "/playground", "/playground/"):
            continue
        if _is_legacy_redirect_path(parsed.path):
            continue
        if url not in seen:
            seen.add(url)
            urls.append(url)
    return urls[:MAX_URLS_PER_BATCH]


def build_payload(host: str, key: str, urls: list[str]) -> dict:
    return {
        "host": host,
        "key": key,
        "keyLocation": f"https://{host}/{key}.txt",
        "urlList": urls,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="faberlang.org")
    parser.add_argument("--key", required=True, help="32-char IndexNow verification key")
    parser.add_argument("--sitemap-url", default="https://faberlang.org/sitemap.xml")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    key = args.key.strip()
    key_url = f"https://{args.host}/{key}.txt"

    with urllib.request.urlopen(key_url, timeout=15) as resp:
        live_key = resp.read().decode("utf-8").strip()
    if live_key != key:
        raise SystemExit(f"IndexNow key verification mismatch at {key_url}")

    with urllib.request.urlopen(args.sitemap_url, timeout=15) as resp:
        xml_bytes = resp.read()
    urls = parse_sitemap_urls(xml_bytes, args.host)
    if not urls:
        print("No eligible URLs found in sitemap; skipping IndexNow push.")
        return 0

    payload = build_payload(args.host, key, urls)
    if args.dry_run:
        print(f"DRY RUN: would submit {len(urls)} URL(s) to {INDEXNOW_ENDPOINT}")
        return 0

    req = urllib.request.Request(
        INDEXNOW_ENDPOINT,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            print(f"IndexNow accepted {len(urls)} URL(s) (HTTP {resp.status})")
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")[:300]
        print(f"IndexNow HTTP {exc.code}: {body}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
