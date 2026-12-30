#!/usr/bin/env python3
"""Checks for static-page meta descriptions, JSON-LD, and homepage SoftwareApplication."""

from __future__ import annotations

import html
import json
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
LD_RE = re.compile(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', re.S)


def index_pages() -> list[Path]:
    return sorted(SITE.rglob("index.html"))


class SiteMetadataTest(unittest.TestCase):
    def test_non_reference_descriptions_fit_serp(self) -> None:
        over: list[str] = []
        for path in index_pages():
            rel = path.relative_to(SITE).as_posix()
            if rel.startswith("reference/"):
                continue
            text = path.read_text(encoding="utf-8")
            if 'http-equiv="refresh"' in text:
                continue
            m = re.search(r'<meta name="description" content="([^"]*)"', text)
            self.assertIsNotNone(m, rel)
            decoded = html.unescape(m.group(1))
            if len(decoded) > 160:
                over.append(f"{len(decoded)} {rel}")
        self.assertEqual(over, [])

    def test_indexable_pages_have_parseable_json_ld(self) -> None:
        missing: list[str] = []
        for path in index_pages():
            rel = path.relative_to(SITE).as_posix()
            text = path.read_text(encoding="utf-8")
            if 'http-equiv="refresh"' in text or rel.startswith("playground/") or rel.startswith("reference/"):
                continue
            blocks = LD_RE.findall(text)
            if not blocks:
                missing.append(rel)
                continue
            for block in blocks:
                json.loads(block)
        self.assertEqual(missing, [])

    def test_homepage_software_application(self) -> None:
        text = (SITE / "index.html").read_text(encoding="utf-8")
        data = json.loads(LD_RE.search(text).group(1))
        software = next(node for node in data["@graph"] if node.get("@type") == "SoftwareApplication")
        footer = re.search(
            r"<!-- BEGIN:FOOTER_VERSION -->faber (\d+\.\d+\.\d+)<!-- END:FOOTER_VERSION -->",
            text,
        )
        self.assertIsNotNone(footer)
        self.assertEqual(software["softwareVersion"], footer.group(1))
        self.assertIn("Windows", software["operatingSystem"])
        licenses = software["license"]
        self.assertTrue(any("MIT" in item for item in licenses))
        self.assertTrue(any("Apache-2.0" in item for item in licenses))

    def test_feed_lists_1_37_and_1_36_between_1_38_and_1_35(self) -> None:
        ns = {"atom": "http://www.w3.org/2005/Atom"}
        root = ET.parse(SITE / "feed.xml").getroot()
        entries = [
            (
                entry.findtext("atom:title", namespaces=ns),
                entry.findtext("atom:id", namespaces=ns),
                entry.findtext("atom:updated", namespaces=ns),
                entry.findtext("atom:summary", namespaces=ns),
            )
            for entry in root.findall("atom:entry", ns)
        ]
        titles = [title for title, *_ in entries]
        i38 = titles.index("Faber 1.38.0")
        i37 = titles.index("Faber 1.37.0")
        i36 = titles.index("Faber 1.36.0")
        i35 = titles.index("Faber 1.35.0")
        self.assertLess(i38, i37)
        self.assertLess(i37, i36)
        self.assertLess(i36, i35)
        expected = {
            "Faber 1.37.0": (
                "https://github.com/faberlang/releases/releases/tag/faber-v1.37.0",
                "2026-12-12T23:00:56Z",
                "Compiler release (faber-v1.37.0) for macOS arm64 and Linux x64.",
            ),
            "Faber 1.36.0": (
                "https://github.com/faberlang/releases/releases/tag/faber-v1.36.0",
                "2026-12-11T22:41:43Z",
                "Compiler release (faber-v1.36.0) for macOS arm64 and Linux x64.",
            ),
        }
        by_title = {title: (ident, updated, summary) for title, ident, updated, summary in entries}
        for title, (ident, updated, summary_prefix) in expected.items():
            actual_id, actual_updated, actual_summary = by_title[title]
            self.assertEqual(actual_id, ident)
            self.assertEqual(actual_updated, updated)
            self.assertTrue(actual_summary.startswith(summary_prefix), title)
            self.assertGreater(len(actual_summary), len(summary_prefix))

    def test_security_txt_present(self) -> None:
        body = (SITE / ".well-known" / "security.txt").read_text(encoding="utf-8")
        self.assertIn("mailto:faber@faberlang.org", body)
        self.assertIn("Expires:", body)


if __name__ == "__main__":
    unittest.main()
