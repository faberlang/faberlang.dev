#!/usr/bin/env python3
"""Unit tests for generate-releases — no `gh` or release checkout required."""

from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import mock

MODULE_PATH = Path(__file__).resolve().parent / "generate-releases.py"
SPEC = importlib.util.spec_from_file_location("generate_releases", MODULE_PATH)
assert SPEC is not None and SPEC.loader is not None
generate_releases = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = generate_releases
SPEC.loader.exec_module(generate_releases)


def release(tag: str) -> dict:
    return {
        "tag_name": tag,
        "published_at": "2026-12-01T00:00:00Z",
        "assets": [
            {
                "name": f"{tag}.tar.gz",
                "size": 1,
                "browser_download_url": f"https://example.test/{tag}",
            }
        ],
    }


class CollectTests(unittest.TestCase):
    def test_only_xyz_tags_are_releases(self) -> None:
        with TemporaryDirectory() as tmp:
            notes = Path(tmp)
            products = {
                "faber": {"label": "Faber", "blurb": "", "notes_dir": notes},
                "radix": {"label": "Radix", "blurb": "", "notes_dir": notes},
            }
            releases = [
                release("faber-v1.28.0"),
                release("faber-v1.29.0-nightly.20261201"),
                release("faber-v1.29.0-rc.1"),
                release("radix-v0.85.0"),
                release("radix-v0.86.0-nightly.20261201"),
            ]
            with (
                mock.patch.object(
                    generate_releases, "fetch_releases", return_value=releases
                ),
                mock.patch.object(generate_releases, "PRODUCTS", products),
            ):
                grouped = generate_releases.collect()

        self.assertEqual([v.version for v in grouped["faber"]], ["1.28.0"])
        self.assertEqual([v.version for v in grouped["radix"]], ["0.85.0"])
        self.assertEqual(grouped["faber"][0].tag, "faber-v1.28.0")


if __name__ == "__main__":
    unittest.main()
