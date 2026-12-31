#!/usr/bin/env python3
"""Unit tests for scripts/update-releases.py."""

from __future__ import annotations

import importlib.util
import re
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT_PATH = Path(__file__).resolve().parent / "update-releases.py"
SPEC = importlib.util.spec_from_file_location("update_releases", SCRIPT_PATH)
assert SPEC and SPEC.loader
update_releases = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = update_releases
SPEC.loader.exec_module(update_releases)


def make_faber_release(
    minor: int,
    *,
    day: int = 1,
    body: str = "Faber release adds improvements across the compiler and runtime.",
    with_assets: bool = True,
) -> dict:
    tag = f"faber-v1.{minor}.0"
    assets = []
    if with_assets:
        assets = [
            {
                "name": f"{tag}-aarch64-apple-darwin.tar.gz",
                "browser_download_url": f"https://example.invalid/{tag}-darwin.tar.gz",
                "size": 46 * 1024 * 1024,
            },
            {
                "name": f"{tag}-aarch64-apple-darwin.tar.gz.sha256",
                "browser_download_url": f"https://example.invalid/{tag}-darwin.tar.gz.sha256",
                "size": 96,
            },
            {
                "name": f"{tag}-x86_64-unknown-linux-gnu.tar.gz",
                "browser_download_url": f"https://example.invalid/{tag}-linux.tar.gz",
                "size": 52 * 1024 * 1024,
            },
            {
                "name": f"{tag}-x86_64-unknown-linux-gnu.tar.gz.sha256",
                "browser_download_url": f"https://example.invalid/{tag}-linux.tar.gz.sha256",
                "size": 96,
            },
            {
                "name": f"{tag}-x86_64-pc-windows-msvc.tar.gz",
                "browser_download_url": f"https://example.invalid/{tag}-windows.tar.gz",
                "size": 54 * 1024 * 1024,
            },
            {
                "name": f"{tag}-x86_64-pc-windows-msvc.tar.gz.sha256",
                "browser_download_url": f"https://example.invalid/{tag}-windows.tar.gz.sha256",
                "size": 96,
            },
        ]
    return {
        "tag_name": tag,
        "html_url": f"https://github.com/faberlang/releases/releases/tag/{tag}",
        "published_at": f"2026-12-{day:02d}T12:00:00Z",
        "draft": False,
        "prerelease": False,
        "body": body,
        "assets": assets,
    }


def make_radix_release(minor: int, day: int = 16) -> dict:
    tag = f"radix-v0.{minor}.0"
    return {
        "tag_name": tag,
        "html_url": f"https://github.com/faberlang/releases/releases/tag/{tag}",
        "published_at": f"2026-07-{day:02d}T12:00:00Z",
        "draft": False,
        "prerelease": False,
        "body": "Historical radix release notes with plenty of words.",
        "assets": [],
    }


TEMPLATE_HTML = """<!DOCTYPE html>
<html lang="en">
<body>
<main>
<!-- BEGIN:LATEST_RELEASE -->
old latest
<!-- END:LATEST_RELEASE -->
<span><!-- BEGIN:HISTORY_COUNT -->0 releases<!-- END:HISTORY_COUNT --></span>
<!-- BEGIN:RELEASES_TABLE -->
old table
<!-- END:RELEASES_TABLE -->
<!-- BEGIN:ROLLING_AND_ARCHIVE -->
old rolling
<!-- END:ROLLING_AND_ARCHIVE -->
</main>
<footer><!-- BEGIN:FOOTER_VERSION -->faber 0.0.0<!-- END:FOOTER_VERSION --></footer>
</body>
</html>
"""


class UpdateReleasesTest(unittest.TestCase):
    def test_truncate_sentences_prefers_sentence_boundary_up_to_soft_cap(self) -> None:
        s1 = (
            "Faber 1.35 updates logical, bitwise, and type satisfaction operators, "
            "replaces dotted optional and force member access with dotless forms, "
            "preserves inline policy domain members as declared across lowering and exports, "
            "and extends cluster support for GPU workers, environment-based rendezvous, "
            "and more robust multi-node transport."
        )
        s2 = "This round adds bidirectional-text rejection and broader flow-range proofs."
        out = update_releases.truncate_sentences(f"{s1} {s2}", max_chars=240, soft_cap=340)
        self.assertEqual(out, s1)
        self.assertFalse(out.endswith("…"))

    def test_truncate_sentences_falls_back_cleanly_without_unclosed_backtick(self) -> None:
        long_single = (
            "Faber adds "
            + ", ".join(f"`feature_{i}`" for i in range(40))
            + " across every compilation lane."
        )
        out = update_releases.truncate_sentences(long_single, max_chars=120, soft_cap=160)
        self.assertTrue(out.endswith("…"))
        self.assertEqual(out.count("`") % 2, 0)
        self.assertLessEqual(len(out), 120)

    def test_render_latest_is_quiet_and_has_no_install_box_or_word_counts(self) -> None:
        rel = make_faber_release(
            35,
            day=10,
            body=(
                "Faber 1.35 updates operators and extends cluster support for GPU workers, "
                "environment-based rendezvous, and more robust multi-node transport. "
                "Additional details follow in the sections below."
            ),
        )
        rendered_namespaced = update_releases.render_latest(rel, "2026-12-10", source_tags={"faber/v1.35.0"})
        self.assertIn("faberlang/faber@faber/v1.35.0", rendered_namespaced)
        self.assertIn("https://github.com/faberlang/faber/tree/faber/v1.35.0", rendered_namespaced)
        rendered = update_releases.render_latest(rel, "2026-12-10", source_tags={"v1.35.0"})
        self.assertIn('<div class="rel-latest">', rendered)
        self.assertIn("faber v1.35.0", rendered)
        self.assertIn("December 10, 2026", rendered)
        self.assertIn('href="/start/"', rendered)
        self.assertIn("Release notes ↗", rendered)
        self.assertIn("macOS arm64", rendered)
        self.assertIn("Linux x64", rendered)
        self.assertIn("Windows x64", rendered)
        self.assertIn("SHA-256", rendered)
        self.assertIn("faberlang/faber@v1.35.0", rendered)
        self.assertNotIn("badge-living", rendered)
        self.assertNotIn("btn-primary", rendered)
        self.assertNotIn("code-block", rendered)
        self.assertNotIn("data-tab-group", rendered)
        self.assertNotIn("words", rendered)

    def test_render_faber_table_caps_at_ten_and_folds_older_releases(self) -> None:
        releases = [make_faber_release(m, day=min(m, 28)) for m in range(13, 0, -1)]
        rendered = update_releases.render_faber_table(releases, source_tags={"v1.12.0", "v1.2.0"})

        self.assertNotIn('class="highlight"', rendered)
        self.assertNotIn("td-accent", rendered)
        self.assertNotIn("words", rendered)

        primary, details = rendered.split('<details class="archive-details">', 1)
        primary_versions = re.findall(r">v1\.\d+\.0</a>", primary)
        older_versions = re.findall(r">v1\.\d+\.0</a>", details)
        self.assertEqual(len(primary_versions), 10)
        self.assertEqual(len(older_versions), 3)
        self.assertIn(
            "Earlier 1.x releases — 3 releases (<code>v1.3.0</code> – <code>v1.1.0</code>)",
            details,
        )
        self.assertIn(">Notes</a> · <a href=", primary)
        self.assertIn(">macOS</a> · <a href=", primary)
        self.assertIn(">Linux</a> · <a href=", primary)
        self.assertIn(">Windows</a>", primary)

    def test_render_faber_table_omits_details_when_ten_or_fewer(self) -> None:
        releases = [make_faber_release(m, day=m) for m in range(10, 0, -1)]
        rendered = update_releases.render_faber_table(releases, source_tags=set())
        self.assertNotIn('<details class="archive-details">', rendered)
        self.assertEqual(len(re.findall(r">v1\.\d+\.0</a>", rendered)), 10)

    def test_render_faber_table_singular_earlier_release_summary(self) -> None:
        releases = [make_faber_release(m, day=m) for m in range(11, 0, -1)]
        rendered = update_releases.render_faber_table(releases, source_tags=set())
        self.assertIn(
            "Earlier 1.x releases — 1 release (<code>v1.1.0</code>)",
            rendered,
        )

    def test_render_rolling_and_archive_drops_word_count_column(self) -> None:
        edge = {
            "tag_name": "faber-edge",
            "html_url": "https://github.com/faberlang/releases/releases/tag/faber-edge",
        }
        nightly = {
            "tag_name": "faber-v1.24.0-nightly.20261127",
            "html_url": "https://github.com/faberlang/releases/releases/tag/faber-v1.24.0-nightly.20261127",
        }
        radixes = [make_radix_release(81), make_radix_release(32)]
        rendered = update_releases.render_rolling_and_archive(edge, [nightly], radixes)
        self.assertIn("faber-edge", rendered)
        self.assertIn("faber-v1.24.0-nightly.20261127", rendered)
        self.assertIn('<details class="archive-details">', rendered)
        self.assertIn("radix v0.81.0", rendered)
        self.assertNotIn("<th>Notes</th>", rendered)
        self.assertNotIn("words", rendered)

    def test_build_updated_html_has_no_metrics_marker_and_updates_all_blocks(self) -> None:
        snapshot = {
            "releases": [
                *(make_faber_release(m, day=min(m, 28)) for m in range(12, 0, -1)),
                make_radix_release(81),
                {
                    "tag_name": "faber-edge",
                    "html_url": "https://github.com/faberlang/releases/releases/tag/faber-edge",
                    "draft": False,
                    "prerelease": False,
                },
            ],
            "source_tags": ["v1.12.0"],
            "source_main_sha": "deadbeef" * 5,
        }
        updated, meta = update_releases.build_updated_html(TEMPLATE_HTML, snapshot)
        self.assertEqual(meta["latest_version"], "1.12.0")
        self.assertEqual(meta["faber_count"], 12)
        self.assertEqual(meta["radix_count"], 1)
        self.assertFalse(hasattr(update_releases, "render_metrics"))
        self.assertNotIn("metric-strip", updated)
        self.assertIn("faber v1.12.0", updated)
        self.assertIn("<!-- BEGIN:HISTORY_COUNT -->12 releases<!-- END:HISTORY_COUNT -->", updated)
        self.assertIn("<!-- BEGIN:FOOTER_VERSION -->faber 1.12.0<!-- END:FOOTER_VERSION -->", updated)
        self.assertIn("Earlier 1.x releases — 2 releases", updated)

    def test_live_releases_page_matches_quiet_layout_invariants(self) -> None:
        page = (Path(__file__).resolve().parent.parent / "site" / "releases" / "index.html").read_text(
            encoding="utf-8"
        )
        self.assertNotIn("BEGIN:METRICS", page)
        self.assertNotIn("metric-strip", page)
        self.assertNotIn('class="highlight"', page)
        self.assertNotIn("data-tab-group", page)
        self.assertNotRegex(page, r"\b\d[\d,]*\s+words\b")
        self.assertIn("Earlier 1.x releases —", page)

    def test_sync_install_surfaces_updates_endpoints(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            site = Path(td)
            (site / "start").mkdir()
            (site / "start" / "index.html").write_text(
                "Install <code>faber 1.34.0</code>\n"
                "https://raw.githubusercontent.com/faberlang/faber/0123456789abcdef/install.sh \\\n"
                "  | sh -s -- --version 1.34.0\n"
                "<span>faberlang.org/start · MIT OR Apache-2.0</span>\n    <span>faber 1.34.0</span>\n",
                encoding="utf-8",
            )
            (site / "index.html").write_text(
                '<meta name="msvalidate.01" content="299744C8FBB5C16F90C936A864E651D2">\n'
                '<script type="application/ld+json">{"softwareVersion": "1.34.0"}</script>\n'
                "<span><!-- BEGIN:FOOTER_VERSION -->faber 1.34.0<!-- END:FOOTER_VERSION --></span>\n",
                encoding="utf-8",
            )
            (site / "install.md").write_text("Current release: Faber 1.34.0.\n", encoding="utf-8")
            (site / "llms.txt").write_text("current release: `faber 1.34.0`\n", encoding="utf-8")
            changes = update_releases.sync_install_surfaces(site, "1.35.0", "2026-12-10", "abcdef0123456789")
            by_rel = {p.relative_to(site).as_posix(): nxt for p, _, nxt in changes}
            self.assertIn("faber 1.35.0", by_rel["start/index.html"])
            self.assertIn("https://raw.githubusercontent.com/faberlang/faber/main/install.sh", by_rel["start/index.html"])
            self.assertNotIn("0123456789abcdef", by_rel["start/index.html"])
            self.assertNotIn("abcdef0123456789", by_rel["start/index.html"])
            self.assertIn('"softwareVersion": "1.35.0"', by_rel["index.html"])
            self.assertIn("<!-- BEGIN:FOOTER_VERSION -->faber 1.35.0<!-- END:FOOTER_VERSION -->", by_rel["index.html"])
            self.assertIn('name="msvalidate.01"', by_rel["index.html"])
            self.assertIn("299744C8FBB5C16F90C936A864E651D2", by_rel["index.html"])
            self.assertNotIn("1.34.0", by_rel["index.html"])
            self.assertIn("Faber 1.35.0.", by_rel["install.md"])
            self.assertIn("`faber 1.35.0`", by_rel["llms.txt"])

    def test_sync_install_surfaces_updates_start_lede_sizes_from_latest_assets(self) -> None:
        def with_asset_sizes(rel: dict, macos_mib: float, linux_mib: float, windows_mib: float) -> dict:
            sizes = {
                "aarch64-apple-darwin": macos_mib,
                "x86_64-unknown-linux-gnu": linux_mib,
                "x86_64-pc-windows-msvc": windows_mib,
            }
            for asset in rel["assets"]:
                for triple, mib in sizes.items():
                    if asset["name"].endswith(f"{triple}.tar.gz"):
                        asset["size"] = int(round(mib * 1024 * 1024))
            return rel

        def meta_for(rel: dict) -> dict:
            snapshot = {"releases": [rel], "source_tags": [], "source_main_sha": "main"}
            _, meta = update_releases.build_updated_html(TEMPLATE_HTML, snapshot)
            return meta

        stale_lede = (
            "Faber ships as a SHA-256-verified binary (<code>78.8 MiB</code> macOS arm64 /\n"
            "<code>81.6 MiB</code> Linux x64 / <code>77.6 MiB</code> Windows x64 compressed archive)\n"
        )

        with tempfile.TemporaryDirectory() as td:
            site = Path(td)
            (site / "start").mkdir()
            start_path = site / "start" / "index.html"
            start_path.write_text(stale_lede, encoding="utf-8")

            meta = meta_for(with_asset_sizes(make_faber_release(46), 82.34, 83.46, 79.92))
            self.assertEqual(
                {key: f"{value:.1f}" for key, value in meta["latest_asset_mib"].items()},
                {"macos": "82.3", "linux": "83.5", "windows": "79.9"},
            )
            changes = update_releases.sync_install_surfaces(
                site,
                meta["latest_version"],
                meta["latest_date"],
                meta["source_main_sha"],
                meta["latest_asset_mib"],
            )
            start = next(nxt for p, _, nxt in changes if p == start_path)
            self.assertIn("<code>82.3 MiB</code> macOS arm64", start)
            self.assertIn("<code>83.5 MiB</code> Linux x64", start)
            self.assertIn("<code>79.9 MiB</code> Windows x64", start)
            self.assertNotIn("78.8 MiB", start)
            self.assertNotIn("81.6 MiB", start)
            self.assertNotIn("77.6 MiB", start)

            # A newer latest release with different asset sizes rewrites the lede again.
            start_path.write_text(start, encoding="utf-8")
            meta = meta_for(with_asset_sizes(make_faber_release(47), 90.14, 91.26, 88.38))
            changes = update_releases.sync_install_surfaces(
                site,
                meta["latest_version"],
                meta["latest_date"],
                meta["source_main_sha"],
                meta["latest_asset_mib"],
            )
            start = next(nxt for p, _, nxt in changes if p == start_path)
            self.assertIn("<code>90.1 MiB</code> macOS arm64", start)
            self.assertIn("<code>91.3 MiB</code> Linux x64", start)
            self.assertIn("<code>88.4 MiB</code> Windows x64", start)
            self.assertNotIn("82.3 MiB", start)
            self.assertNotIn("83.5 MiB", start)
            self.assertNotIn("79.9 MiB", start)

    def test_sync_install_surfaces_keeps_start_lede_size_when_asset_missing(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            site = Path(td)
            (site / "start").mkdir()
            (site / "start" / "index.html").write_text(
                "<code>78.8 MiB</code> macOS arm64 / <code>81.6 MiB</code> Linux x64 / "
                "<code>77.6 MiB</code> Windows x64\n",
                encoding="utf-8",
            )
            changes = update_releases.sync_install_surfaces(
                site, "1.35.0", "2026-12-10", "abcdef", {"macos": 46.0}
            )
            start = next(nxt for p, _, nxt in changes if p.name == "index.html")
            self.assertIn("<code>46.0 MiB</code> macOS arm64", start)
            self.assertIn("<code>81.6 MiB</code> Linux x64", start)
            self.assertIn("<code>77.6 MiB</code> Windows x64", start)

    def test_sync_skill_adds_windows_archive_row(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            site = Path(td)
            skill_dir = site / ".well-known" / "agent-skills" / "install"
            skill_dir.mkdir(parents=True)
            skill_dir.joinpath("SKILL.md").write_text(
                "- **Version:** 1.34.0\n"
                "- **Tag:** `faber-v1.34.0`\n"
                "- **Published:** 2026-12-01\n"
                "- **Release page:** https://github.com/faberlang/releases/releases/tag/faber-v1.34.0\n"
                "| macOS arm64 | https://github.com/faberlang/releases/releases/download/faber-v1.34.0/faber-v1.34.0-aarch64-apple-darwin.tar.gz | https://github.com/faberlang/releases/releases/download/faber-v1.34.0/faber-v1.34.0-aarch64-apple-darwin.tar.gz.sha256 |\n"
                "| Linux x64 | https://github.com/faberlang/releases/releases/download/faber-v1.34.0/faber-v1.34.0-x86_64-unknown-linux-gnu.tar.gz | https://github.com/faberlang/releases/releases/download/faber-v1.34.0/faber-v1.34.0-x86_64-unknown-linux-gnu.tar.gz.sha256 |\n"
                "These are the only two platforms\npublished.\n",
                encoding="utf-8",
            )
            changes = update_releases.sync_install_surfaces(site, "1.35.0", "2026-12-10", "abcdef")
            skill = next(nxt for p, _, nxt in changes if p.name == "SKILL.md")
            self.assertIn("faber-v1.35.0-x86_64-pc-windows-msvc.tar.gz", skill)
            self.assertIn("Windows x64", skill)
            self.assertIn("only three platforms", skill)

    def test_skill_manual_install_has_windows_block(self) -> None:
        skill = (
            Path(__file__).resolve().parent.parent
            / "site"
            / ".well-known"
            / "agent-skills"
            / "install"
            / "SKILL.md"
        ).read_text(encoding="utf-8")
        manual = skill.split("### Manual install", 1)[1].split("## First program check", 1)[0]
        self.assertIn("### Windows x64", manual)
        version = re.search(r"- \*\*Version:\*\* (\d+\.\d+\.\d+)", skill)
        self.assertIsNotNone(version)
        archive = f"faber-v{version.group(1)}-x86_64-pc-windows-msvc.tar.gz"
        self.assertIn(archive, manual)
        self.assertIn(f"{archive}.sha256", manual)
        self.assertIn("Get-FileHash", manual)
        self.assertIn("tar.exe -xzf", manual)
        self.assertIn("faber --version", manual)
        step4 = next(line for line in manual.splitlines() if line.startswith("4."))
        self.assertIn("copies on Windows", step4)


if __name__ == "__main__":
    unittest.main()
