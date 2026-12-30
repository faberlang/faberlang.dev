#!/usr/bin/env python3
"""Unit tests for scripts/notify-indexnow.py."""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

SCRIPT_PATH = Path(__file__).resolve().parent / "notify-indexnow.py"
SPEC = importlib.util.spec_from_file_location("notify_indexnow", SCRIPT_PATH)
assert SPEC is not None and SPEC.loader is not None
MOD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)


class NotifyIndexNowTests(unittest.TestCase):
    def test_parses_and_filters_urls(self) -> None:
        xml = (
            b'<?xml version="1.0" encoding="UTF-8"?>\n'
            b'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            b"  <url><loc>https://faberlang.org/</loc></url>\n"
            b"  <url><loc>https://faberlang.org/papers/00-introducing-faber/</loc></url>\n"
            b"  <url><loc>https://faberlang.org/playground/</loc></url>\n"
            b"  <url><loc>https://faberlang.org/en-US/language/</loc></url>\n"
            b"  <url><loc>https://faberlang.org/porta/</loc></url>\n"
            b"  <url><loc>https://faberlang.org/404.html</loc></url>\n"
            b"  <url><loc>https://other.example/</loc></url>\n"
            b"  <url><loc>https://faberlang.org/</loc></url>\n"
            b"</urlset>\n"
        )
        urls = MOD.parse_sitemap_urls(xml, "faberlang.org")
        self.assertEqual(
            urls,
            [
                "https://faberlang.org/",
                "https://faberlang.org/papers/00-introducing-faber/",
            ],
        )

    def test_builds_spec_compliant_payload(self) -> None:
        payload = MOD.build_payload("faberlang.org", "abcd1234", ["https://faberlang.org/"])
        self.assertEqual(
            payload,
            {
                "host": "faberlang.org",
                "key": "abcd1234",
                "keyLocation": "https://faberlang.org/abcd1234.txt",
                "urlList": ["https://faberlang.org/"],
            },
        )


if __name__ == "__main__":
    unittest.main()
