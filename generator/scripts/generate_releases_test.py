#!/usr/bin/env python3
"""Release page generation regression tests."""

import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location(
    "generate_releases", Path(__file__).with_name("generate-releases.py")
)
releases = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = releases
spec.loader.exec_module(releases)


class ReleasePagesTest(unittest.TestCase):
    def test_nightlies_are_not_published_but_other_prereleases_are(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            faber_notes = root / "radix" / "packaging" / "release" / "notes"
            radix_notes = root / "radix-notes"
            faber_notes.mkdir(parents=True)
            radix_notes.mkdir()
            (faber_notes / "v1.24.0-nightly.1.md").write_text("nightly notes")
            (faber_notes / "v1.24.0.md").write_text("stable notes")
            output = root / "out"
            output.mkdir()
            (output / "faber-1.24.0-nightly.1.md").write_text("stale")
            tags = [
                {"tag_name": tag, "published_at": "2026-11-24T23:07:00Z"}
                for tag in (
                    "faber-v1.24.0-nightly.1", "radix-v0.84.0-nightly.2",
                    "faber-v1.24.0-rc.1", "faber-v1.24.0",
                )
            ]
            products = {key: dict(value) for key, value in releases.PRODUCTS.items()}
            products["radix"]["notes_dir"] = radix_notes
            with patch.object(releases, "PRODUCTS", products), \
                 patch.object(releases, "fetch_releases", return_value=tags), \
                 patch.object(sys, "argv", ["generate-releases.py", "--radix", str(root / "radix"),
                                            "--output-dir", str(output)]):
                self.assertEqual(releases.main(), 0)
            index = (output / "index.md").read_text()
            self.assertNotIn("nightly", index)
            self.assertFalse(list(output.glob("*nightly*")))
            self.assertTrue((output / "faber-1.24.0-rc.1.md").is_file())
            self.assertIn("stable notes", (output / "faber-1.24.0.md").read_text())


if __name__ == "__main__":
    unittest.main()
