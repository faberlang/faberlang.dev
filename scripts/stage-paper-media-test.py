#!/usr/bin/env python3
"""Unit tests for scripts/stage-paper-media.py."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT_PATH = Path(__file__).resolve().parent / "stage-paper-media.py"
SPEC = importlib.util.spec_from_file_location("stage_paper_media", SCRIPT_PATH)
assert SPEC is not None and SPEC.loader is not None
MOD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)


def _write_asset(directory: Path, name: str, payload: bytes) -> dict:
    path = directory / name
    path.write_bytes(payload)
    digest = hashlib.sha256(payload).hexdigest()
    return {
        "asset": name,
        "sha256": digest,
        "sha": digest[:8],
        "bytes": len(payload),
    }


class StagePaperMediaTests(unittest.TestCase):
    def test_stages_canonical_and_hashed_copies_and_rewrites_html(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            media_dir = root / "media"
            site_dir = root / "site"
            media_dir.mkdir()
            paper_dir = site_dir / "papers" / "00-introducing-faber"
            paper_dir.mkdir(parents=True)

            brief_meta = _write_asset(media_dir, "00-introducing-faber-brief.pdf", b"%PDF-1.7 test brief")
            reel_meta = _write_asset(media_dir, "00-introducing-faber-reel.mp4", b"\x00\x00\x00\x18ftypmp42test")
            poster_meta = _write_asset(media_dir, "00-introducing-faber-poster.png", b"\x89PNG\r\n\x1a\ntest")

            manifest = {
                "schema_version": 1,
                "papers": {
                    "00-introducing-faber": {
                        "brief": brief_meta,
                        "reel": reel_meta,
                        "poster": poster_meta,
                    }
                },
            }
            (media_dir / "media-manifest.json").write_text(json.dumps(manifest), encoding="utf-8")

            html = (
                '<a href="/papers/00-introducing-faber/brief.pdf">Brief</a>\n'
                '<video poster="/papers/00-introducing-faber/reel-poster.png">'
                '<source src="/papers/00-introducing-faber/reel.mp4" type="video/mp4">'
                "</video>\n"
                "<p>Canonical URL in prose: /papers/00-introducing-faber/brief.pdf</p>\n"
            )
            index_path = paper_dir / "index.html"
            index_path.write_text(html, encoding="utf-8")
            home_path = site_dir / "index.html"
            home_path.write_text(
                '<video poster="/papers/00-introducing-faber/reel-poster.png">'
                '<source src="/papers/00-introducing-faber/reel.mp4" type="video/mp4">'
                "</video>\n",
                encoding="utf-8",
            )

            rewrites = MOD.stage_paper_media(media_dir, site_dir)

            self.assertEqual(
                rewrites["/papers/00-introducing-faber/brief.pdf"],
                f"/papers/00-introducing-faber/brief-{brief_meta['sha']}.pdf",
            )
            self.assertEqual(
                rewrites["/papers/00-introducing-faber/reel.mp4"],
                f"/papers/00-introducing-faber/reel-{reel_meta['sha']}.mp4",
            )
            self.assertEqual(
                rewrites["/papers/00-introducing-faber/reel-poster.png"],
                f"/papers/00-introducing-faber/reel-poster-{poster_meta['sha']}.png",
            )

            # Both canonical and hashed files exist with exact content.
            self.assertEqual((paper_dir / "brief.pdf").read_bytes(), b"%PDF-1.7 test brief")
            self.assertEqual(
                (paper_dir / f"brief-{brief_meta['sha']}.pdf").read_bytes(),
                b"%PDF-1.7 test brief",
            )
            self.assertEqual((paper_dir / "reel.mp4").read_bytes(), b"\x00\x00\x00\x18ftypmp42test")
            self.assertEqual(
                (paper_dir / f"reel-{reel_meta['sha']}.mp4").read_bytes(),
                b"\x00\x00\x00\x18ftypmp42test",
            )
            self.assertEqual((paper_dir / "reel-poster.png").read_bytes(), b"\x89PNG\r\n\x1a\ntest")
            self.assertEqual(
                (paper_dir / f"reel-poster-{poster_meta['sha']}.png").read_bytes(),
                b"\x89PNG\r\n\x1a\ntest",
            )

            # Attribute URLs rewritten on both paper page and homepage; plain prose untouched.
            updated = index_path.read_text(encoding="utf-8")
            self.assertIn(f'href="/papers/00-introducing-faber/brief-{brief_meta["sha"]}.pdf"', updated)
            self.assertIn(f'poster="/papers/00-introducing-faber/reel-poster-{poster_meta["sha"]}.png"', updated)
            self.assertIn(f'src="/papers/00-introducing-faber/reel-{reel_meta["sha"]}.mp4"', updated)
            self.assertIn("Canonical URL in prose: /papers/00-introducing-faber/brief.pdf", updated)

            updated_home = home_path.read_text(encoding="utf-8")
            self.assertIn(f'poster="/papers/00-introducing-faber/reel-poster-{poster_meta["sha"]}.png"', updated_home)
            self.assertIn(f'src="/papers/00-introducing-faber/reel-{reel_meta["sha"]}.mp4"', updated_home)

    def test_rejects_corrupt_checksum(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            media_dir = root / "media"
            site_dir = root / "site"
            media_dir.mkdir()
            site_dir.mkdir()

            brief_meta = _write_asset(media_dir, "00-introducing-faber-brief.pdf", b"%PDF-1.7 original")
            (media_dir / "00-introducing-faber-brief.pdf").write_bytes(b"%PDF-1.7 tampered")
            manifest = {
                "schema_version": 1,
                "papers": {"00-introducing-faber": {"brief": brief_meta}},
            }
            (media_dir / "media-manifest.json").write_text(json.dumps(manifest), encoding="utf-8")

            with self.assertRaises(ValueError):
                MOD.stage_paper_media(media_dir, site_dir)


if __name__ == "__main__":
    unittest.main()
