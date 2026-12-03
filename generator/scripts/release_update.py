#!/usr/bin/env python3
"""release_update.py — rebuild the release pages when Faber publishes a release.

The compiler's release workflow no longer rebuilds this site. This script is
the site-side replacement, run by `.github/workflows/release-update.yml` on a
schedule (and on a `faber-release` repository dispatch), and runnable by hand
for a rehearsal:

    python3 generator/scripts/release_update.py              # newest release
    python3 generator/scripts/release_update.py 1.29.0       # a rehearsal
    python3 generator/scripts/release_update.py --push       # commit and push

It finds the newest published `faber-v<semver>` release in faberlang/releases
(drafts, prereleases and pruned `-nightly.` tags are not releases), stops when
`static/install.md` already shows it, then:

    1. downloads the Linux x86_64 binary from the release (checksum verified),
    2. reads the publish date and the bundled Radix version from the release
       body, falling back to the binary's own `--version` output,
    3. clones radix at the `faber/v<version>` tag beside this checkout,
    4. runs bump_release.py, generate-releases.py and
       build-site.sh --refresh-upstream faber/v<version> --faber <binary> --full,
    5. commits, and with --push pushes main and the `v<version>` tag that
       triggers the Pages deploy.

Without --push nothing is committed; a rehearsal stops after the build.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
LOBBY = REPO / "static" / "install.md"
RELEASES_REPO = "faberlang/releases"
RADIX_REPO = "faberlang/radix"

SHOWN_RE = re.compile(r"^Current release: Faber (\S+?)\.$", re.M)
TAG_RE = re.compile(r"^faber-v(\d+\.\d+\.\d+)$")
VERSION_RE = re.compile(r"^\d+\.\d+\.\d+$")
RADIX_RE = re.compile(r"[Rr]adix v?(\d+\.\d+\.\d+)")
LINUX_ASSET = "x86_64-unknown-linux-gnu"


def _generate_releases():
    """The hyphen-named generator, loaded for `fetch_releases`."""
    spec = importlib.util.spec_from_file_location(
        "generate-releases", Path(__file__).with_name("generate-releases.py")
    )
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules["generate-releases"] = module
    spec.loader.exec_module(module)
    return module


def shown_release(lobby_text: str) -> str | None:
    """The version `static/install.md` names as current, or None."""
    m = SHOWN_RE.search(lobby_text)
    return m.group(1) if m else None


def is_release(rel: dict) -> bool:
    """A published `faber-v<semver>` release: no drafts, no rcs, no nightlies.

    A `-nightly.` tag is pruned from the releases repository after a few
    days, so a page for one would become a dead link; it is not a release.
    """
    if rel.get("draft") or rel.get("prerelease"):
        return False
    return TAG_RE.match(rel.get("tag_name", "")) is not None


def latest_release(releases: list[dict]) -> dict | None:
    """The newest published faber release, by version."""

    def key(rel: dict) -> tuple:
        version = TAG_RE.match(rel["tag_name"]).group(1)
        return tuple(int(p) for p in version.split("."))

    published = [rel for rel in releases if is_release(rel)]
    return max(published, key=key) if published else None


def linux_asset(rel: dict) -> dict | None:
    """The Linux x86_64 archive of a release (its .sha256 companion aside)."""
    for asset in rel.get("assets", []):
        name = asset.get("name", "")
        if name.endswith(".tar.gz") and LINUX_ASSET in name:
            return asset
    return None


def radix_version(*texts: str) -> str | None:
    """The bundled Radix version, from a release body or `faber --version`."""
    for text in texts:
        m = RADIX_RE.search(text)
        if m:
            return m.group(1)
    return None


def run(argv: list[str], *, cwd: Path | None = None) -> None:
    result = subprocess.run([str(a) for a in argv], cwd=cwd, text=True)
    if result.returncode != 0:
        sys.exit(f"release-update: {' '.join(str(a) for a in argv)} failed "
                 f"(exit {result.returncode})")


def gh_json(*argv: str) -> dict:
    out = subprocess.run(["gh", *argv], capture_output=True, text=True,
                         check=False)
    if out.returncode != 0:
        sys.exit(f"release-update: gh {' '.join(argv)} failed: "
                 f"{out.stderr.strip()[:300]}")
    return json.loads(out.stdout)


def uncommitted(repo: Path = REPO) -> str:
    """Uncommitted changes inside the trees a release build may write."""
    return subprocess.run(
        ["git", "status", "--porcelain", "--", "src", "dist", "static",
         "generator"],
        capture_output=True, text=True, cwd=repo, check=True,
    ).stdout.strip()


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Rebuild the release pages for a new Faber release.")
    ap.add_argument("version", nargs="?", default=None,
                    help="release to publish (default: the newest faber-v*)")
    ap.add_argument("--push", action="store_true",
                    help="commit, push main and push the v<version> deploy tag")
    ap.add_argument("--force", action="store_true",
                    help="build even with uncommitted changes in the site trees")
    ap.add_argument("--radix-dir", type=Path, default=REPO.parent / "radix",
                    help="where to clone radix (default: the sibling checkout)")
    args = ap.parse_args()

    if args.version is not None and not VERSION_RE.match(args.version):
        sys.exit(f"release-update: {args.version!r} is not a semver release")
    target = args.version
    if target is None:
        newest = latest_release(_generate_releases().fetch_releases())
        if newest is None:
            sys.exit("release-update: no published faber-v* release found")
        target = TAG_RE.match(newest["tag_name"]).group(1)

    shown = shown_release(LOBBY.read_text(encoding="utf-8"))
    if shown == target:
        print(f"release-update: install.md already shows Faber {target}; "
              "nothing to do")
        return 0
    if not args.push:
        print(f"release-update: Faber {shown} → {target} "
              "(rehearsal: nothing is committed; pass --push to publish)")

    dirty = uncommitted(REPO)
    if dirty and not args.force:
        sys.exit("release-update: uncommitted changes in src/ dist/ static/ "
                 "generator/; commit or stash them first, or pass --force")

    rel = gh_json("api", f"repos/{RELEASES_REPO}/releases/tags/faber-v{target}")
    if not is_release(rel):
        sys.exit(f"release-update: faber-v{target} is not a published release")
    published = (rel.get("published_at") or "")[:10]
    if not published:
        sys.exit(f"release-update: faber-v{target} has no publish date")
    asset = linux_asset(rel)
    if asset is None:
        sys.exit(f"release-update: no Linux x86_64 archive on faber-v{target}")
    checksum = next((a for a in rel.get("assets", [])
                     if a["name"] == asset["name"] + ".sha256"), None)
    bundled = radix_version(rel.get("body") or "")

    work = Path(tempfile.mkdtemp(prefix="release-update."))
    run(["gh", "release", "download", f"faber-v{target}", "--repo",
         RELEASES_REPO, "--dir", work,
         "--pattern", f"{asset['name']}*"])
    if checksum is not None:
        run(["sha256sum", "--check", "--status", checksum["name"]], cwd=work)
    run(["tar", "-xzf", work / asset["name"], "-C", work])
    binaries = sorted(p for p in work.rglob("faber") if p.is_file())
    if not binaries:
        sys.exit(f"release-update: no faber binary inside {asset['name']}")
    faber = binaries[0]
    faber.chmod(0o755)

    if bundled is None:
        out = subprocess.run([faber, "--version"], capture_output=True,
                             text=True, check=False)
        if out.returncode == 0:
            bundled = radix_version(out.stdout)
    if bundled is None:
        sys.exit(f"release-update: neither the faber-v{target} release body "
                 "nor `faber --version` names a Radix version; pass one in "
                 "the release body as 'Bundled compiler: Radix x.y.z'")

    if not args.radix_dir.exists():
        run(["gh", "repo", "clone", RADIX_REPO, args.radix_dir, "--",
             "--depth", "1", "--branch", f"faber/v{target}"])
    else:
        run(["git", "-C", args.radix_dir, "fetch", "--depth", "1", "origin",
             f"refs/tags/faber/v{target}"])
        run(["git", "-C", args.radix_dir, "checkout", "--force", "--detach",
             f"faber/v{target}"])

    scripts = REPO / "generator" / "scripts"
    run([sys.executable, scripts / "bump_release.py", target,
         "--published", published, "--radix", bundled])
    run([sys.executable, scripts / "generate-releases.py",
         "--radix", args.radix_dir])
    run(["bash", scripts / "build-site.sh",
         "--refresh-upstream", f"faber/v{target}",
         "--faber", faber, "--full"])
    shutil.rmtree(work, ignore_errors=True)

    if not args.push:
        print(f"release-update: built Faber {target}; rehearsal only "
              "(pass --push to commit and publish)")
        return 0

    run(["git", "-C", REPO, "add", "-A", "--", "src", "dist", "static",
         "generator"])
    cached = subprocess.run(["git", "-C", REPO, "diff", "--cached", "--quiet"],
                            capture_output=True, check=False).returncode
    if cached != 0:
        run(["git", "-C", REPO, "commit", "-m", f"site: release v{target}",
             "-m", f"Pin the generated pages to the Faber {target} release "
             f"(published {published}, radix {bundled}) and rebuild with it."])
    else:
        print("release-update: build produced no changes")
    tagged = subprocess.run(["git", "-C", REPO, "rev-parse", "-q", "--verify",
                             f"refs/tags/v{target}"], capture_output=True,
                            check=False).returncode
    if tagged != 0:
        run(["git", "-C", REPO, "tag", f"v{target}"])
    else:
        print(f"release-update: tag v{target} already exists")
    run(["git", "-C", REPO, "push", "origin", "HEAD:refs/heads/main",
         f"refs/tags/v{target}"])
    print(f"release-update: published Faber {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
