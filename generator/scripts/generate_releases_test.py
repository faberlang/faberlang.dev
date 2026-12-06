from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parent / "generate-releases.py"
SPEC = importlib.util.spec_from_file_location("generate_releases", SCRIPT)
assert SPEC and SPEC.loader
MOD = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MOD
SPEC.loader.exec_module(MOD)


class CollectReleasesTests(unittest.TestCase):
    def test_drops_nightlies_and_prereleases_keeps_stable_versions(self) -> None:
        synthetic_releases = [
            {
                "tag_name": "faber-v1.32.0",
                "published_at": "2026-12-06T13:08:28Z",
                "assets": [],
                "body": "# Faber v1.32.0\n\nStable release notes.",
            },
            {
                "tag_name": "faber-v1.24.0-nightly.20261127",
                "published_at": "2026-11-27T01:00:00Z",
                "assets": [],
                "body": "Nightly build.",
            },
            {
                "tag_name": "faber-v1.28.0-rc.1",
                "published_at": "2026-12-01T01:00:00Z",
                "assets": [],
                "body": "Release candidate.",
            },
            {
                "tag_name": "faber-v1.28.0",
                "published_at": "2026-12-02T04:00:00Z",
                "assets": [],
                "body": "# Faber v1.28.0\n\nEarlier release.",
            },
        ]
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            radix_notes = root / "radix-notes"
            radix_notes.mkdir()
            (radix_notes / "v0.84.0.md").write_text("# Radix v0.84.0\n", encoding="utf-8")
            products = {
                "faber": {
                    "label": "Faber",
                    "blurb": "CLI",
                    "notes_dir": root / "missing-faber-notes",
                },
                "radix": {
                    "label": "Radix",
                    "blurb": "Compiler",
                    "notes_dir": radix_notes,
                },
            }
            with patch.object(MOD, "fetch_releases", return_value=synthetic_releases), patch.dict(
                MOD.PRODUCTS, products, clear=True
            ):
                grouped = MOD.collect()

        faber_versions = [v.version for v in grouped["faber"]]
        self.assertEqual(faber_versions, ["1.32.0", "1.28.0"])
        self.assertIn("Stable release notes.", grouped["faber"][0].notes)
        self.assertEqual([v.version for v in grouped["radix"]], ["0.84.0"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
