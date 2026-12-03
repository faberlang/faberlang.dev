#!/usr/bin/env python3
"""Unit tests for generate-releases — no `gh`, no radix checkout required."""

from __future__ import annotations

import importlib.util
import re
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import mock

_spec = importlib.util.spec_from_file_location(
    "generate_releases", Path(__file__).with_name("generate-releases.py")
)
gr = importlib.util.module_from_spec(_spec)
assert _spec.loader is not None
sys.modules["generate_releases"] = gr
_spec.loader.exec_module(gr)


def release(tag: str, *, prerelease: bool = False, assets: int = 1) -> dict:
    return {
        "tag_name": tag,
        "draft": False,
        "prerelease": prerelease,
        "published_at": "2026-11-24T23:07:00Z",
        "assets": [
            {
                "name": f"{tag}-x86_64-unknown-linux-gnu.tar.gz",
                "size": 44_000_000,
                "browser_download_url": f"https://example.invalid/{tag}.tar.gz",
            }
        ][:assets],
    }


class CollectTest(unittest.TestCase):
    """collect() over a synthetic release list, notes served from a temp tree."""

    def setUp(self) -> None:
        self.tmp = TemporaryDirectory()
        root = Path(self.tmp.name)
        notes = {
            "faber": ["v1.28.0.md", "v1.29.0.md", "v1.29.0-nightly.20261129.md",
                      "v1.30.0-rc.1.md"],
            "radix": ["v0.84.0.md"],
        }
        patched = {}
        for product, files in notes.items():
            notes_dir = root / product / "notes"
            notes_dir.mkdir(parents=True)
            for name in files:
                (notes_dir / name).write_text(f"# {name} notes\n", encoding="utf-8")
            patched[product] = {**gr.PRODUCTS[product], "notes_dir": notes_dir}
        patcher = mock.patch.dict(gr.PRODUCTS, patched)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.addCleanup(self.tmp.cleanup)

    def versions(self, product: str) -> set[str]:
        return {v.version for v in gr.collect(releases=RELEASES)[product]}

    def test_nightly_tag_is_not_a_release(self) -> None:
        # The nightly tag is pruned after a few days; a page for it would
        # become a dead link, so collect() drops it despite its tag.
        self.assertNotIn("1.29.0-nightly.20261129", self.versions("faber"))
        self.assertNotIn("0.85.0-nightly.20261130", self.versions("radix"))

    def test_tagged_release_candidate_stays(self) -> None:
        # A tagged prerelease was published on purpose; only nightlies go.
        self.assertIn("1.30.0-rc.1", self.versions("faber"))

    def test_stable_release_joins_its_notes(self) -> None:
        by_version = {v.version: v for v in gr.collect(releases=RELEASES)["faber"]}
        self.assertIn("1.29.0", by_version)
        v = by_version["1.29.0"]
        self.assertEqual(v.tag, "faber-v1.29.0")
        self.assertEqual(v.published, "2026-11-24")
        self.assertTrue(v.notes.endswith("notes\n"))

    def test_unrelated_tags_are_ignored(self) -> None:
        self.assertEqual(self.versions("faber"),
                         {"1.28.0", "1.29.0", "1.30.0", "1.30.0-rc.1"})

    def test_untagged_prerelease_notes_stay_hidden(self) -> None:
        # Notes exist for an untagged prerelease; the existing contract (an
        # internal candidate lock is not a version anyone can install) holds,
        # while notes without any tag still list the stable version.
        found = gr.collect(releases=[release("faber-v1.28.0")])["faber"]
        self.assertEqual({v.version for v in found}, {"1.28.0", "1.29.0"})

    def test_sort_keeps_release_above_its_candidate(self) -> None:
        order = [v.version for v in gr.collect(releases=RELEASES)["faber"]]
        self.assertLess(order.index("1.30.0"), order.index("1.30.0-rc.1"))


RELEASES = [
    release("faber-v1.28.0"),
    release("faber-v1.29.0-nightly.20261129", prerelease=True),
    release("faber-v1.29.0"),
    release("radix-v0.84.0"),
    release("radix-v0.85.0-nightly.20261130", prerelease=True),
    release("faber-v1.30.0-rc.1", prerelease=True),
    release("faber-v1.30.0"),
    release("other-v9.9.9", assets=0),
]

if __name__ == "__main__":
    unittest.main()
