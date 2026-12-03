#!/usr/bin/env python3
"""Unit tests for generate-releases — no `gh` or release notes required."""

from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

MODULE_PATH = Path(__file__).resolve().parent / "generate-releases.py"
SPEC = importlib.util.spec_from_file_location("generate_releases", MODULE_PATH)
generate_releases = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = generate_releases
SPEC.loader.exec_module(generate_releases)


def row(tag: str) -> dict:
    return {
        "tag_name": tag,
        "published_at": "2026-12-01T00:00:00Z",
        "assets": [],
    }


class CollectTests(unittest.TestCase):
    def setUp(self) -> None:
        self._fetch = generate_releases.fetch_releases
        self._products = generate_releases.PRODUCTS
        self._tmp = TemporaryDirectory()
        root = Path(self._tmp.name)
        generate_releases.PRODUCTS = {
            product: {**meta, "notes_dir": root / product}
            for product, meta in self._products.items()
        }
        for meta in generate_releases.PRODUCTS.values():
            meta["notes_dir"].mkdir()

    def tearDown(self) -> None:
        generate_releases.fetch_releases = self._fetch
        generate_releases.PRODUCTS = self._products
        self._tmp.cleanup()

    def collect(self, *tags: str):
        generate_releases.fetch_releases = lambda: [row(tag) for tag in tags]
        return generate_releases.collect()

    def test_tagged_nightly_and_rc_are_dropped_but_release_is_kept(self) -> None:
        grouped = self.collect(
            "faber-v1.28.0",
            "faber-v1.29.0-nightly.20261202",
            "faber-v1.29.0-rc.1",
        )
        self.assertEqual([v.version for v in grouped["faber"]], ["1.28.0"])
        self.assertEqual(grouped["faber"][0].tag, "faber-v1.28.0")

    def test_radix_non_release_tags_are_dropped(self) -> None:
        grouped = self.collect(
            "radix-v0.84.0",
            "radix-v0.85.0-nightly.20261202",
        )
        self.assertEqual([v.version for v in grouped["radix"]], ["0.84.0"])


if __name__ == "__main__":
    unittest.main()
