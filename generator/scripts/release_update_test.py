#!/usr/bin/env python3
"""Unit tests for release_update — no `gh`, no network, no build."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import mock

import release_update as ru


def release(tag: str, *, draft=False, prerelease=False, assets=()) -> dict:
    names = assets or (f"{tag}-x86_64-unknown-linux-gnu.tar.gz",)
    return {
        "tag_name": tag,
        "draft": draft,
        "prerelease": prerelease,
        "published_at": "2026-12-01T23:07:00Z",
        "body": "Bundled compiler: Radix 0.84.0",
        "assets": [
            {"name": n, "size": 1, "browser_download_url": f"u/{n}"}
            for n in names
        ],
    }


class LatestReleaseTest(unittest.TestCase):
    def test_newest_semver_wins_across_minor_and_patch(self) -> None:
        newest = ru.latest_release([
            release("faber-v1.9.0"), release("faber-v1.10.0"),
            release("faber-v1.28.0"),
        ])
        self.assertEqual(newest["tag_name"], "faber-v1.28.0")

    def test_nightly_draft_and_rc_are_not_releases(self) -> None:
        self.assertFalse(ru.is_release(release("faber-v1.29.0-nightly.20261129",
                                              prerelease=True)))
        self.assertFalse(ru.is_release(release("faber-v1.30.0-rc.1",
                                               prerelease=True)))
        self.assertFalse(ru.is_release(release("faber-v1.29.0", draft=True)))
        self.assertFalse(ru.is_release(release("radix-v0.85.0")))

    def test_nightly_is_skipped_even_when_it_is_newest(self) -> None:
        newest = ru.latest_release([
            release("faber-v1.28.0"),
            release("faber-v1.29.0-nightly.20261129", prerelease=True),
        ])
        self.assertEqual(newest["tag_name"], "faber-v1.28.0")

    def test_no_release_at_all(self) -> None:
        self.assertIsNone(ru.latest_release([release("radix-v0.85.0")]))
        self.assertIsNone(ru.latest_release([]))


class LinuxAssetTest(unittest.TestCase):
    def test_picks_the_linux_archive_not_its_checksum(self) -> None:
        rel = release("faber-v1.28.0", assets=(
            "faber-v1.28.0-aarch64-apple-darwin.tar.gz",
            "faber-v1.28.0-x86_64-unknown-linux-gnu.tar.gz",
            "faber-v1.28.0-x86_64-unknown-linux-gnu.tar.gz.sha256",
        ))
        asset = ru.linux_asset(rel)
        self.assertEqual(asset["name"],
                         "faber-v1.28.0-x86_64-unknown-linux-gnu.tar.gz")

    def test_missing_archive_is_none(self) -> None:
        rel = release("faber-v1.28.0", assets=("notes.md",))
        self.assertIsNone(ru.linux_asset(rel))


class RadixVersionTest(unittest.TestCase):
    def test_from_release_body(self) -> None:
        self.assertEqual(ru.radix_version("Bundled compiler: Radix 0.85.0"),
                         "0.85.0")
        self.assertEqual(ru.radix_version("ships radix v0.84.0 today"),
                         "0.84.0")

    def test_falls_back_to_the_binary_output(self) -> None:
        self.assertEqual(ru.radix_version("", "faber 1.29.0 (radix 0.85.0)"),
                         "0.85.0")

    def test_absent_everywhere_is_none(self) -> None:
        self.assertIsNone(ru.radix_version("", "faber 1.29.0"))


class ShownReleaseTest(unittest.TestCase):
    def test_reads_the_lobby_line(self) -> None:
        self.assertEqual(ru.shown_release("# Install\n\nCurrent release: "
                                          "Faber 1.28.0.\n"), "1.28.0")

    def test_missing_line_is_none(self) -> None:
        self.assertIsNone(ru.shown_release("no release facts here"))


class SkipGuardTest(unittest.TestCase):
    """A run for a version the site already shows stops before anything else."""

    def setUp(self) -> None:
        self.tmp = TemporaryDirectory()
        lobby = Path(self.tmp.name) / "install.md"
        lobby.write_text("Current release: Faber 1.29.0.\n", encoding="utf-8")
        patchers = [
            mock.patch.object(ru, "LOBBY", lobby),
            mock.patch.object(ru, "gh_json",
                              side_effect=AssertionError("network reached")),
            mock.patch.object(ru, "_generate_releases",
                              side_effect=AssertionError("network reached")),
            mock.patch.object(ru, "run",
                              side_effect=AssertionError("build reached")),
            mock.patch.object(ru, "uncommitted", return_value=""),
            mock.patch.object(sys, "argv", ["release_update.py", "1.29.0"]),
        ]
        for patcher in patchers:
            patcher.start()
            self.addCleanup(patcher.stop)
        self.addCleanup(self.tmp.cleanup)

    def test_already_shown_changes_nothing(self) -> None:
        self.assertEqual(ru.main(), 0)

    def test_other_version_proceeds_past_the_guard(self) -> None:
        # The guard only stops the shown version: 1.30.0 must reach the next
        # step (the dirty-tree check, stubbed to pass) and then fail on the
        # stubbed network calls — anything but a silent skip.
        with mock.patch.object(sys, "argv", ["release_update.py", "1.30.0"]):
            with self.assertRaises(AssertionError):
                ru.main()


if __name__ == "__main__":
    unittest.main()
