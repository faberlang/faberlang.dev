#!/usr/bin/env python3
"""Stage paper media (brief PDFs, overview MP4 reels, poster images) into a built Pages site.

Reads ``media-manifest.json`` from ``--media-dir`` (downloaded from the repository's
``paper-media`` GitHub Release), verifies every asset's SHA-256 digest and byte size,
copies both canonical filenames (for stable external links/bookmarks) and content-hashed
filenames (for instant CDN/browser cache busting) into ``<site-dir>/papers/<slug>/``,
and rewrites matching attribute URLs in ``<site-dir>/papers/**/*.html`` to the hashed
filenames.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
SHA_SHORT_RE = re.compile(r"^[0-9a-f]{8}$")

# kind -> (canonical filename stem, extension)
KIND_LAYOUT: dict[str, tuple[str, str]] = {
    "brief": ("brief", ".pdf"),
    "reel": ("reel", ".mp4"),
    "poster": ("reel-poster", ".png"),
}


def sha256_file(path: Path) -> tuple[str, int]:
    h = hashlib.sha256()
    total = 0
    with path.open("rb") as f:
        while chunk := f.read(1 << 20):
            h.update(chunk)
            total += len(chunk)
    return h.hexdigest(), total


def load_manifest(media_dir: Path) -> dict:
    manifest_path = media_dir / "media-manifest.json"
    if not manifest_path.is_file():
        raise FileNotFoundError(f"missing manifest: {manifest_path}")
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("schema_version") != 1:
        raise ValueError("media-manifest.json must have schema_version == 1")
    papers = data.get("papers")
    if not isinstance(papers, dict):
        raise ValueError("media-manifest.json 'papers' must be an object")
    return data


def stage_paper_media(media_dir: Path, site_dir: Path) -> dict[str, str]:
    """Copy verified assets into site_dir and rewrite HTML references.

    Returns a mapping of canonical site-root URL -> hashed site-root URL.
    """
    manifest = load_manifest(media_dir)
    rewrites: dict[str, str] = {}

    for slug, entry in sorted(manifest["papers"].items()):
        if not SLUG_RE.match(slug):
            raise ValueError(f"invalid paper slug in manifest: {slug!r}")
        if not isinstance(entry, dict):
            raise ValueError(f"manifest entry for {slug!r} must be an object")

        paper_out = site_dir / "papers" / slug
        paper_out.mkdir(parents=True, exist_ok=True)

        for kind, (stem, ext) in KIND_LAYOUT.items():
            item = entry.get(kind)
            if item is None:
                continue
            if not isinstance(item, dict):
                raise ValueError(f"{slug}.{kind} must be an object")

            asset_name = item.get("asset")
            expected_sha256 = item.get("sha256")
            expected_sha = item.get("sha")
            expected_bytes = item.get("bytes")

            if not isinstance(asset_name, str) or "/" in asset_name or "\\" in asset_name:
                raise ValueError(f"{slug}.{kind}.asset must be a plain filename: {asset_name!r}")
            if not isinstance(expected_sha256, str) or not SHA256_RE.match(expected_sha256):
                raise ValueError(f"{slug}.{kind}.sha256 must be 64 lowercase hex chars")
            if not isinstance(expected_sha, str) or not SHA_SHORT_RE.match(expected_sha):
                raise ValueError(f"{slug}.{kind}.sha must be 8 lowercase hex chars")
            if not expected_sha256.startswith(expected_sha):
                raise ValueError(f"{slug}.{kind}.sha ({expected_sha}) does not prefix sha256")
            if not isinstance(expected_bytes, int) or expected_bytes <= 0:
                raise ValueError(f"{slug}.{kind}.bytes must be a positive integer")

            src = media_dir / asset_name
            if not src.is_file():
                raise FileNotFoundError(f"missing release asset for {slug}.{kind}: {src}")

            actual_sha256, actual_bytes = sha256_file(src)
            if actual_bytes != expected_bytes:
                raise ValueError(
                    f"{slug}.{kind} size mismatch: expected {expected_bytes}, got {actual_bytes}"
                )
            if actual_sha256 != expected_sha256:
                raise ValueError(
                    f"{slug}.{kind} sha256 mismatch: expected {expected_sha256}, got {actual_sha256}"
                )

            canonical_name = f"{stem}{ext}"
            hashed_name = f"{stem}-{expected_sha}{ext}"

            shutil.copyfile(src, paper_out / canonical_name)
            shutil.copyfile(src, paper_out / hashed_name)

            rewrites[f"/papers/{slug}/{canonical_name}"] = f"/papers/{slug}/{hashed_name}"

    if rewrites:
        papers_root = site_dir / "papers"
        if papers_root.is_dir():
            # Rewrite only exact HTML attribute values (href, src, poster) so prose/BibTeX is untouched.
            pattern = re.compile(
                r"""\b(href|src|poster)=(["'])(/papers/[a-z0-9-]+/(?:brief\.pdf|reel\.mp4|reel-poster\.png))\2"""
            )

            def _sub(match: re.Match[str]) -> str:
                attr, quote, url = match.group(1), match.group(2), match.group(3)
                target = rewrites.get(url, url)
                return f"{attr}={quote}{target}{quote}"

            for html_path in sorted(papers_root.rglob("*.html")):
                original = html_path.read_text(encoding="utf-8")
                updated = pattern.sub(_sub, original)
                if updated != original:
                    html_path.write_text(updated, encoding="utf-8")

    return rewrites


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--media-dir", type=Path, required=True, help="Directory with paper-media release assets")
    parser.add_argument("--site-dir", type=Path, required=True, help="Staged site directory ($STAGE)")
    args = parser.parse_args(argv)

    rewrites = stage_paper_media(args.media_dir, args.site_dir)
    for canonical, hashed in sorted(rewrites.items()):
        print(f"staged {canonical} -> {hashed}")
    print(f"staged {len(rewrites)} paper media asset(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
