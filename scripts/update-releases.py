#!/usr/bin/env python3
"""Regenerate the dynamic sections of site/releases/index.html from GitHub Releases.

Zero external dependencies (Python 3 stdlib only).

Usage:
    python3 scripts/update-releases.py            # fetch live data & update site/releases/index.html
    python3 scripts/update-releases.py --check    # exit 1 if site/releases/index.html is out of date
    python3 scripts/update-releases.py --dump-json /tmp/releases.json
    python3 scripts/update-releases.py --from-json /tmp/releases.json
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request
from datetime import datetime
from pathlib import Path
from typing import Any

RELEASES_REPO = "faberlang/releases"
SOURCE_REPO = "faberlang/faber"
DEFAULT_TARGET = Path(__file__).resolve().parent.parent / "site" / "releases" / "index.html"
RECENT_RELEASE_LIMIT = 10

SEMVER_FABER_RE = re.compile(r"^faber-v(\d+)\.(\d+)\.(\d+)$")
SEMVER_RADIX_RE = re.compile(r"^radix-v(\d+)\.(\d+)\.(\d+)$")
NIGHTLY_RE = re.compile(r"^faber-v[\d.]+-nightly\.(\d{8})$")
TAGGED_DATE_RE = re.compile(r"tagged\s+`?faber/v[\d.]+`?\s+on\s+(\d{4}-\d{2}-\d{2})")
RANGE_DATE_RE = re.compile(r"\((?:\d{4}-\d{2}-\d{2}[→\-–]+)?(\d{4}-\d{2}-\d{2})\)")


def _gh_available() -> bool:
    if not shutil.which("gh"):
        return False
    res = subprocess.run(
        ["gh", "auth", "status"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=False,
    )
    return res.returncode == 0


def _github_get_urllib(path: str, paginate: bool = False) -> Any:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "faberlang.dev-update-releases",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    url = f"https://api.github.com/{path.lstrip('/')}"
    items: list[Any] = []
    while url:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=30) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
            if not paginate:
                return payload
            if isinstance(payload, list):
                items.extend(payload)
            else:
                return payload
            link = resp.headers.get("Link", "")
            next_match = re.search(r'<([^>]+)>;\s*rel="next"', link)
            url = next_match.group(1) if next_match else ""
    return items


def github_get(path: str, paginate: bool = False) -> Any:
    if _gh_available():
        cmd = ["gh", "api"]
        if paginate:
            cmd.extend(["--paginate", "--slurp"])
        cmd.append(path)
        raw = subprocess.check_output(cmd, text=True)
        parsed = json.loads(raw)
        if paginate and isinstance(parsed, list) and parsed and isinstance(parsed[0], list):
            return [item for page in parsed for item in page]
        return parsed
    return _github_get_urllib(path, paginate=paginate)


def fetch_snapshot() -> dict[str, Any]:
    releases = github_get(f"repos/{RELEASES_REPO}/releases?per_page=100", paginate=True)
    tags_raw = github_get(f"repos/{SOURCE_REPO}/git/refs/tags", paginate=True)
    main_commit = github_get(f"repos/{SOURCE_REPO}/commits/main", paginate=False)
    source_tags = sorted(
        t["ref"].removeprefix("refs/tags/")
        for t in tags_raw
        if isinstance(t, dict) and str(t.get("ref", "")).startswith("refs/tags/")
    )
    return {
        "releases": releases,
        "source_tags": source_tags,
        "source_main_sha": main_commit["sha"],
    }


def semver_tuple(match: re.Match[str]) -> tuple[int, int, int]:
    return (int(match.group(1)), int(match.group(2)), int(match.group(3)))


def extract_date(rel: dict[str, Any], is_radix: bool = False) -> str:
    body = rel.get("body") or ""
    m = TAGGED_DATE_RE.search(body)
    if m:
        return m.group(1)
    if is_radix:
        head = "\n".join(body.splitlines()[:10])
        m2 = RANGE_DATE_RE.search(head)
        if m2:
            return m2.group(1)
    published = rel.get("published_at") or rel.get("created_at") or ""
    return published[:10]


def format_date_human(iso_date: str) -> str:
    try:
        dt = datetime.strptime(iso_date, "%Y-%m-%d")
        return f"{dt.strftime('%B')} {dt.day}, {dt.year}"
    except ValueError:
        return iso_date


def render_inline_md(text: str) -> str:
    """Safely convert inline backtick code spans to HTML <code>, escaping everything else."""
    parts = re.split(r"(`[^`]+`)", text)
    out: list[str] = []
    for part in parts:
        if part.startswith("`") and part.endswith("`") and len(part) >= 2:
            out.append(f"<code>{html.escape(part[1:-1])}</code>")
        else:
            out.append(html.escape(part))
    return "".join(out)


def truncate_sentences(text: str, max_chars: int = 235, soft_cap: int | None = None) -> str:
    clean = re.sub(r"\s+", " ", text).strip()
    if len(clean) <= max_chars:
        return clean
    cap = soft_cap if soft_cap is not None else max_chars
    # Try splitting on sentence boundaries (. ! ?) followed by space + uppercase or backtick
    sentences = re.split(r"(?<=[.!?])\s+(?=[A-Z`\"'])", clean)
    acc = ""
    for sent in sentences:
        candidate = f"{acc} {sent}".strip() if acc else sent
        if len(candidate) <= max_chars:
            acc = candidate
        else:
            if (not acc or len(acc) < 60) and len(candidate) <= cap:
                acc = candidate
            break
    if acc and len(acc) >= 60:
        return acc
    if acc and len(sentences) == 1:
        return acc
    cut = clean[: max_chars - 1].rsplit(" ", 1)[0].rstrip(",;:")
    if cut.count("`") % 2 == 1:
        cut = cut.rsplit("`", 1)[0].rstrip(" ,;:-—")
    return f"{cut}…"


def extract_summary_md(body: str, max_chars: int = 235, soft_cap: int | None = None) -> str:
    if not body:
        return "Prebuilt compiler binaries and release notes."
    # Normalize line endings and split into blank-line-separated blocks
    blocks = re.split(r"\r?\n\s*\r?\n", body.strip())
    prose_blocks: list[str] = []
    for block in blocks:
        lines = [ln.strip() for ln in block.splitlines() if ln.strip()]
        if not lines:
            continue
        first = lines[0]
        if first.startswith("## "):
            break
        if first.startswith("# ") or first.startswith(">") or first.startswith("|") or first.startswith("*Era note:"):
            continue
        joined = " ".join(lines)
        prose_blocks.append(joined)

    if not prose_blocks:
        return "Prebuilt compiler binaries and release notes."

    chosen = prose_blocks[0]
    if "is the first published" in chosen and len(prose_blocks) > 1:
        chosen = prose_blocks[1]

    headline_idx = chosen.find("Headline:")
    if headline_idx != -1:
        chosen = chosen[headline_idx + len("Headline:") :].strip()

    # Strip markdown links and bold/italic markers for uniform, safe table typography
    chosen = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", chosen)
    chosen = chosen.replace("**", "")
    if chosen and chosen[0].islower():
        chosen = chosen[0].upper() + chosen[1:]

    # Strip noisy trailing "Several changes are breaking..." / "Many of these are breaking..." filler if already long
    chosen = re.sub(r"\s+(?:Several|Many) of these are breaking.*$", "", chosen)
    chosen = re.sub(r"\s+Several changes are breaking.*$", "", chosen)
    return truncate_sentences(chosen, max_chars=max_chars, soft_cap=soft_cap)


PLATFORM_TRIPLES: tuple[tuple[str, str, str], ...] = (
    ("macos", "aarch64-apple-darwin", "macOS arm64"),
    ("linux", "x86_64-unknown-linux-gnu", "Linux x64"),
    ("windows", "x86_64-pc-windows-msvc", "Windows x64"),
)


def find_platform_assets(rel: dict[str, Any]) -> dict[str, dict[str, Any]]:
    assets = rel.get("assets") or []
    found: dict[str, dict[str, Any]] = {}
    for key, triple, _label in PLATFORM_TRIPLES:
        tar_asset = next((a for a in assets if a["name"].endswith(f"{triple}.tar.gz")), None)
        sha_asset = next((a for a in assets if a["name"].endswith(f"{triple}.tar.gz.sha256")), None)
        if tar_asset:
            found[key] = {
                "name": tar_asset["name"],
                "url": tar_asset["browser_download_url"],
                "mib": tar_asset.get("size", 0) / (1024 * 1024),
                "sha_url": sha_asset["browser_download_url"] if sha_asset else None,
            }
    return found


def render_latest(
    latest: dict[str, Any],
    latest_date: str,
    source_tags: set[str],
) -> str:
    tag = latest["tag_name"]
    ver = tag.removeprefix("faber-v")
    rel_url = latest["html_url"]
    summary_html = render_inline_md(
        extract_summary_md(latest.get("body") or "", max_chars=360, soft_cap=420)
    )
    assets = find_platform_assets(latest)

    asset_rows: list[str] = [
        f'            <tr><th>Release notes</th><td><a href="{html.escape(rel_url)}">Release notes ↗</a></td></tr>'
    ]
    for key, _triple, label in PLATFORM_TRIPLES:
        if key not in assets:
            continue
        a = assets[key]
        sha = f' · <a href="{html.escape(a["sha_url"])}">SHA-256</a>' if a["sha_url"] else ""
        asset_rows.append(
            f'            <tr><th>{html.escape(label)}</th><td><a href="{html.escape(a["url"])}">.tar.gz ({a["mib"]:.1f} MiB)</a>{sha}</td></tr>'
        )
    src_tag = f"faber/v{ver}" if f"faber/v{ver}" in source_tags else f"v{ver}"
    if src_tag in source_tags:
        asset_rows.append(
            f'            <tr><th>Source tag</th><td><a href="https://github.com/{SOURCE_REPO}/tree/{html.escape(src_tag)}">{SOURCE_REPO}@{html.escape(src_tag)}</a></td></tr>'
        )

    return "\n".join(
        [
            '    <div class="rel-latest">',
            '      <div>',
            '        <div class="rel-latest-head">',
            f'          <span class="rel-latest-ver">faber v{html.escape(ver)}</span>',
            f'          <span class="sec-meta">{html.escape(format_date_human(latest_date))}</span>',
            '        </div>',
            f'        <p class="rel-latest-summary">{summary_html}</p>',
            '        <p class="rel-latest-meta">Install commands and setup: <a href="/start/">Get Started →</a></p>',
            '      </div>',
            '      <div>',
            '        <table class="kv-table">',
            '          <tbody>',
            *asset_rows,
            '          </tbody>',
            '        </table>',
            '      </div>',
            '    </div>',
        ]
    )


def _render_faber_rows(
    faber_releases: list[dict[str, Any]],
    source_tags: set[str],
    indent: str = "          ",
) -> list[str]:
    rows: list[str] = []
    for rel in faber_releases:
        tag = rel["tag_name"]
        ver = tag.removeprefix("faber-v")
        date_str = extract_date(rel)
        summary_html = render_inline_md(
            extract_summary_md(rel.get("body") or "", max_chars=240, soft_cap=340)
        )
        rel_url = rel["html_url"]
        assets = find_platform_assets(rel)

        links: list[str] = [f'<a href="{html.escape(rel_url)}">Notes</a>']
        short_label = {"macos": "macOS", "linux": "Linux", "windows": "Windows"}
        for key, _triple, _label in PLATFORM_TRIPLES:
            if key in assets:
                links.append(f'<a href="{html.escape(assets[key]["url"])}">{short_label[key]}</a>')
        src_tag = f"faber/v{ver}" if f"faber/v{ver}" in source_tags else f"v{ver}"
        if src_tag in source_tags:
            links.append(f'<a href="https://github.com/{SOURCE_REPO}/tree/{html.escape(src_tag)}">Source</a>')

        rows.append(
            "\n".join(
                [
                    f"{indent}<tr>",
                    f'{indent}  <td class="td-mono"><a href="{html.escape(rel_url)}">v{html.escape(ver)}</a></td>',
                    f'{indent}  <td class="td-mono td-muted">{html.escape(date_str)}</td>',
                    f'{indent}  <td class="rel-summary">{summary_html}</td>',
                    f'{indent}  <td class="td-mono td-right rel-links">{" · ".join(links)}</td>',
                    f"{indent}</tr>",
                ]
            )
        )
    return rows


def render_faber_table(faber_releases: list[dict[str, Any]], source_tags: set[str]) -> str:
    recent = faber_releases[:RECENT_RELEASE_LIMIT]
    older = faber_releases[RECENT_RELEASE_LIMIT:]

    parts: list[str] = [
        '    <div class="table-wrap">',
        '      <table class="booktabs rel-table">',
        '        <thead>',
        '          <tr>',
        '            <th>Version</th>',
        '            <th>Date</th>',
        '            <th>Summary</th>',
        '            <th class="td-right">Links</th>',
        '          </tr>',
        '        </thead>',
        '        <tbody>',
        *_render_faber_rows(recent, source_tags),
        '        </tbody>',
        '      </table>',
        '    </div>',
    ]

    if older:
        newest_old = older[0]["tag_name"].removeprefix("faber-v")
        oldest_old = older[-1]["tag_name"].removeprefix("faber-v")
        count_label = "1 release" if len(older) == 1 else f"{len(older)} releases"
        if newest_old == oldest_old:
            range_html = f"<code>v{html.escape(newest_old)}</code>"
        else:
            range_html = f"<code>v{html.escape(newest_old)}</code> – <code>v{html.escape(oldest_old)}</code>"
        parts.extend(
            [
                '    <details class="archive-details">',
                f'      <summary>Earlier 1.x releases — {count_label} ({range_html})</summary>',
                '      <div class="table-wrap" style="margin-top:12px;">',
                '        <table class="booktabs rel-table">',
                '          <thead>',
                '            <tr>',
                '              <th>Version</th>',
                '              <th>Date</th>',
                '              <th>Summary</th>',
                '              <th class="td-right">Links</th>',
                '            </tr>',
                '          </thead>',
                '          <tbody>',
                *_render_faber_rows(older, source_tags, indent="            "),
                '          </tbody>',
                '        </table>',
                '      </div>',
                '    </details>',
            ]
        )

    return "\n".join(parts)


def render_rolling_and_archive(
    edge: dict[str, Any] | None,
    nightlies: list[dict[str, Any]],
    radix_releases: list[dict[str, Any]],
) -> str:
    parts: list[str] = []

    rolling_rows: list[str] = []
    if edge:
        rolling_rows.append(
            f'          <tr><td class="td-mono"><a href="{html.escape(edge["html_url"])}">faber-edge</a></td>'
            f'<td class="td-muted">Rolling build of <code>main</code> (refreshed automatically on macOS arm64, Linux x64, and Windows x64).</td>'
            f'<td class="td-mono td-right"><a href="{html.escape(edge["html_url"])}">Edge binaries ↗</a></td></tr>'
        )
    if nightlies:
        newest_nightly = nightlies[0]
        rolling_rows.append(
            f'          <tr><td class="td-mono"><a href="{html.escape(newest_nightly["html_url"])}">{html.escape(newest_nightly["tag_name"])}</a></td>'
            f'<td class="td-muted">Latest dated nightly snapshot ({len(nightlies)} archived on GitHub Releases).</td>'
            f'<td class="td-mono td-right"><a href="https://github.com/{RELEASES_REPO}/releases">All snapshots ↗</a></td></tr>'
        )

    if rolling_rows:
        parts.extend(
            [
                '    <div class="table-wrap">',
                '      <table class="booktabs">',
                '        <thead>',
                '          <tr>',
                '            <th>Channel</th>',
                '            <th>Description</th>',
                '            <th class="td-right">Link</th>',
                '          </tr>',
                '        </thead>',
                '        <tbody>',
                *rolling_rows,
                '        </tbody>',
                '      </table>',
                '    </div>',
            ]
        )

    if radix_releases:
        newest_r = radix_releases[0]["tag_name"].removeprefix("radix-v")
        oldest_r = radix_releases[-1]["tag_name"].removeprefix("radix-v")
        archive_rows: list[str] = []
        for rel in radix_releases:
            tag = rel["tag_name"]
            ver = tag.removeprefix("radix-v")
            date_str = extract_date(rel, is_radix=True)
            rel_url = rel["html_url"]
            archive_rows.append(
                f'            <tr><td class="td-mono">radix v{html.escape(ver)}</td>'
                f'<td class="td-mono td-muted">{html.escape(date_str)}</td>'
                f'<td class="td-mono td-right"><a href="{html.escape(rel_url)}">Release notes &amp; binaries ↗</a></td></tr>'
            )

        parts.extend(
            [
                '    <details class="archive-details">',
                f'      <summary>Pre-1.0 compiler archive — {len(radix_releases)} releases (<code>radix v{html.escape(oldest_r)}</code> – <code>v{html.escape(newest_r)}</code>)</summary>',
                '      <div class="table-wrap" style="margin-top:12px;">',
                '        <table class="booktabs">',
                '          <thead>',
                '            <tr>',
                '              <th>Version</th>',
                '              <th>Date</th>',
                '              <th class="td-right">Archive</th>',
                '            </tr>',
                '          </thead>',
                '          <tbody>',
                *archive_rows,
                '          </tbody>',
                '        </table>',
                '      </div>',
                '    </details>',
            ]
        )

    return "\n".join(parts)


def replace_block(doc: str, marker: str, replacement: str) -> str:
    pattern = re.compile(
        rf"(<!-- BEGIN:{re.escape(marker)} -->).*?(<!-- END:{re.escape(marker)} -->)",
        re.DOTALL,
    )
    if not pattern.search(doc):
        raise ValueError(f"Missing marker pair <!-- BEGIN:{marker} --> / <!-- END:{marker} -->")
    return pattern.sub(lambda m: f"{m.group(1)}\n{replacement}\n{m.group(2)}", doc, count=1)


def replace_inline(doc: str, marker: str, replacement: str) -> str:
    pattern = re.compile(
        rf"(<!-- BEGIN:{re.escape(marker)} -->).*?(<!-- END:{re.escape(marker)} -->)",
        re.DOTALL,
    )
    if not pattern.search(doc):
        raise ValueError(f"Missing inline marker pair <!-- BEGIN:{marker} --> / <!-- END:{marker} -->")
    return pattern.sub(lambda m: f"{m.group(1)}{replacement}{m.group(2)}", doc, count=1)


def build_updated_html(template_html: str, snapshot: dict[str, Any]) -> tuple[str, dict[str, Any]]:
    releases = snapshot["releases"]
    source_tags = set(snapshot.get("source_tags") or [])
    main_sha = snapshot.get("source_main_sha") or "main"

    faber_releases: list[tuple[tuple[int, int, int], dict[str, Any]]] = []
    radix_releases: list[tuple[tuple[int, int, int], dict[str, Any]]] = []
    nightlies: list[tuple[str, dict[str, Any]]] = []
    edge: dict[str, Any] | None = None

    for rel in releases:
        if rel.get("draft"):
            continue
        tag = rel.get("tag_name") or ""
        if tag == "faber-edge":
            edge = rel
            continue
        m_n = NIGHTLY_RE.match(tag)
        if m_n:
            nightlies.append((m_n.group(1), rel))
            continue
        if rel.get("prerelease"):
            continue
        m_f = SEMVER_FABER_RE.match(tag)
        if m_f:
            faber_releases.append((semver_tuple(m_f), rel))
            continue
        m_r = SEMVER_RADIX_RE.match(tag)
        if m_r:
            radix_releases.append((semver_tuple(m_r), rel))

    if not faber_releases:
        raise RuntimeError(f"No stable faber-vX.Y.Z releases found in {RELEASES_REPO}")

    faber_releases.sort(key=lambda item: item[0], reverse=True)
    radix_releases.sort(key=lambda item: item[0], reverse=True)
    nightlies.sort(key=lambda item: item[0], reverse=True)

    fabers = [r for _, r in faber_releases]
    radixes = [r for _, r in radix_releases]
    nightly_list = [r for _, r in nightlies]

    latest = fabers[0]
    latest_ver = latest["tag_name"].removeprefix("faber-v")
    latest_date = extract_date(latest)

    updated = template_html
    updated = replace_block(updated, "LATEST_RELEASE", render_latest(latest, latest_date, source_tags))
    updated = replace_block(updated, "RELEASES_TABLE", render_faber_table(fabers, source_tags))
    updated = replace_block(updated, "ROLLING_AND_ARCHIVE", render_rolling_and_archive(edge, nightly_list, radixes))
    updated = replace_inline(updated, "FOOTER_VERSION", f"faber {html.escape(latest_ver)}")
    updated = replace_inline(updated, "HISTORY_COUNT", f"{len(fabers)} releases")

    meta = {
        "latest_version": latest_ver,
        "latest_date": latest_date,
        "source_main_sha": main_sha,
        "latest_asset_mib": {
            key: asset["mib"] for key, asset in find_platform_assets(latest).items() if asset["mib"]
        },
        "faber_count": len(fabers),
        "radix_count": len(radixes),
        "nightly_count": len(nightly_list),
    }
    return updated, meta


def sync_install_surfaces(
    site_dir: Path,
    latest_ver: str,
    latest_date: str,
    main_sha: str,
    latest_asset_mib: dict[str, float] | None = None,
) -> list[tuple[Path, str, str]]:
    """Return (path, current_text, updated_text) for all rolling install endpoints."""
    tag = f"faber-v{latest_ver}"
    dl = f"https://github.com/{RELEASES_REPO}/releases/download/{tag}"
    changes: list[tuple[Path, str, str]] = []

    def apply(rel: str, transform) -> None:
        path = site_dir / rel
        if not path.exists():
            return
        cur = path.read_text(encoding="utf-8")
        nxt = transform(cur)
        changes.append((path, cur, nxt))

    # 1. site/start/index.html
    def upd_start(s: str) -> str:
        s = re.sub(r"Install <code>faber \d+\.\d+\.\d+</code>", f"Install <code>faber {latest_ver}</code>", s)
        s = re.sub(
            r"https://raw\.githubusercontent\.com/faberlang/faber/(?:[0-9a-f]+|main)/install\.sh(?:\s*\\\n\s*\| sh -s -- --version \d+\.\d+\.\d+)?",
            "https://raw.githubusercontent.com/faberlang/faber/main/install.sh",
            s,
        )
        s = re.sub(
            r"(<span>faberlang\.org/start · MIT OR Apache-2\.0</span>\n    <span>faber )\d+\.\d+\.\d+(</span>)",
            rf"\g<1>{latest_ver}\g<2>",
            s,
        )
        s = s.replace("macOS arm64 or Linux x64", "macOS arm64, Linux x64, or Windows x64")
        if latest_asset_mib:
            for key, _triple, label in PLATFORM_TRIPLES:
                mib_value = latest_asset_mib.get(key)
                if not mib_value:
                    continue
                mib = f"{mib_value:.1f}"
                s = re.sub(
                    rf"(<code>)\d+(?:\.\d+)?( MiB</code> {re.escape(label)})",
                    lambda m, mib=mib: f"{m.group(1)}{mib}{m.group(2)}",
                    s,
                    count=1,
                )
        return s

    apply("start/index.html", upd_start)

    # 1b. site/index.html footer version and JSON-LD softwareVersion
    def upd_home(s: str) -> str:
        s = re.sub(
            r"(<!-- BEGIN:FOOTER_VERSION -->)faber \d+\.\d+\.\d+(<!-- END:FOOTER_VERSION -->)",
            rf"\g<1>faber {latest_ver}\g<2>",
            s,
        )
        s = re.sub(
            r'("softwareVersion":\s*")\d+\.\d+\.\d+(")',
            rf"\g<1>{latest_ver}\g<2>",
            s,
        )
        return s

    apply("index.html", upd_home)

    # 2. site/install.md
    apply(
        "install.md",
        lambda s: re.sub(r"Current release: Faber \d+\.\d+\.\d+\.", f"Current release: Faber {latest_ver}.", s),
    )

    # 3. site/llms.txt
    apply(
        "llms.txt",
        lambda s: re.sub(r"current release: `faber \d+\.\d+\.\d+`", f"current release: `faber {latest_ver}`", s),
    )

    # 4. site/.well-known/agent-skills/index.json
    apply(
        ".well-known/agent-skills/index.json",
        lambda s: re.sub(
            r"for macOS arm64 or Linux x64",
            "for macOS arm64, Linux x64, or Windows x64",
            re.sub(r'"version": "\d+\.\d+\.\d+"', f'"version": "{latest_ver}"', s, count=1),
        ),
    )

    # 5. site/.well-known/agent-skills/install/SKILL.md
    def upd_skill(s: str) -> str:
        s = re.sub(r"- \*\*Version:\*\* \d+\.\d+\.\d+", f"- **Version:** {latest_ver}", s)
        s = re.sub(r"- \*\*Tag:\*\* `faber-v\d+\.\d+\.\d+`", f"- **Tag:** `{tag}`", s)
        s = re.sub(r"- \*\*Published:\*\* \d{4}-\d{2}-\d{2}", f"- **Published:** {latest_date}", s)
        s = re.sub(
            r"- \*\*Release page:\*\* https://github\.com/faberlang/releases/releases/tag/faber-v\d+\.\d+\.\d+",
            f"- **Release page:** https://github.com/{RELEASES_REPO}/releases/tag/{tag}",
            s,
        )
        s = re.sub(
            r"https://github\.com/faberlang/releases/releases/download/faber-v\d+\.\d+\.\d+/faber-v\d+\.\d+\.\d+-aarch64-apple-darwin\.tar\.gz(\.sha256)?",
            lambda m: f"{dl}/{tag}-aarch64-apple-darwin.tar.gz{m.group(1) or ''}",
            s,
        )
        s = re.sub(
            r"https://github\.com/faberlang/releases/releases/download/faber-v\d+\.\d+\.\d+/faber-v\d+\.\d+\.\d+-x86_64-unknown-linux-gnu\.tar\.gz(\.sha256)?",
            lambda m: f"{dl}/{tag}-x86_64-unknown-linux-gnu.tar.gz{m.group(1) or ''}",
            s,
        )
        s = re.sub(
            r"https://github\.com/faberlang/releases/releases/download/faber-v\d+\.\d+\.\d+/faber-v\d+\.\d+\.\d+-x86_64-pc-windows-msvc\.tar\.gz(\.sha256)?",
            lambda m: f"{dl}/{tag}-x86_64-pc-windows-msvc.tar.gz{m.group(1) or ''}",
            s,
        )
        s = re.sub(
            r"https://raw\.githubusercontent\.com/faberlang/faber/(?:[0-9a-f]+|main)/install\.sh(?:\s*\\\n\s*\| sh -s -- --version \d+\.\d+\.\d+)?",
            "https://raw.githubusercontent.com/faberlang/faber/main/install.sh",
            s,
        )
        s = re.sub(
            r"for macOS arm64 or Linux x64",
            "for macOS arm64, Linux x64, or Windows x64",
            s,
        )
        s = re.sub(
            r"These are the only two platforms\npublished\.",
            "These are the only three platforms\npublished (macOS arm64, Linux x64, Windows x64).",
            s,
        )
        if f"{tag}-x86_64-pc-windows-msvc.tar.gz" not in s and "| Linux x64 |" in s:
            linux_row = re.search(
                r"\| Linux x64 \| https://github\.com/faberlang/releases/releases/download/[^\n]+\n",
                s,
            )
            if linux_row:
                win_row = (
                    f"| Windows x64 | {dl}/{tag}-x86_64-pc-windows-msvc.tar.gz | "
                    f"{dl}/{tag}-x86_64-pc-windows-msvc.tar.gz.sha256 |\n"
                )
                s = s[: linux_row.end()] + win_row + s[linux_row.end() :]
        return s

    apply(".well-known/agent-skills/install/SKILL.md", upd_skill)
    return changes


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=Path, default=DEFAULT_TARGET, help="Path to site/releases/index.html")
    parser.add_argument("--check", action="store_true", help="Exit non-zero if any synced file would change")
    parser.add_argument("--from-json", type=Path, help="Read snapshot JSON instead of querying GitHub")
    parser.add_argument("--dump-json", type=Path, help="Write fetched GitHub snapshot JSON to path")
    args = parser.parse_args()

    if args.from_json:
        snapshot = json.loads(args.from_json.read_text(encoding="utf-8"))
    else:
        snapshot = fetch_snapshot()
        if args.dump_json:
            args.dump_json.write_text(json.dumps(snapshot, indent=2), encoding="utf-8")

    current = args.target.read_text(encoding="utf-8")
    updated, meta = build_updated_html(current, snapshot)
    site_dir = args.target.resolve().parent.parent
    install_updates = sync_install_surfaces(
        site_dir,
        meta["latest_version"],
        meta["latest_date"],
        meta["source_main_sha"],
        meta.get("latest_asset_mib"),
    )

    all_files = [(args.target, current, updated), *install_updates]
    stale = [path for path, cur, nxt in all_files if cur != nxt]

    if args.check:
        if stale:
            for p in stale:
                print(
                    f"STALE: {p} differs from live releases "
                    f"(latest v{meta['latest_version']}, {meta['faber_count']} 1.x, {meta['radix_count']} pre-1.0).",
                    file=sys.stderr,
                )
            return 1
        print(
            f"OK: {len(all_files)} release & install endpoints are up to date "
            f"(v{meta['latest_version']}, {meta['faber_count']} 1.x releases)."
        )
        return 0

    for path, cur, nxt in all_files:
        if cur != nxt:
            path.write_text(nxt, encoding="utf-8")
    print(
        f"Updated {len(stale)} file(s): latest faber v{meta['latest_version']} ({meta['latest_date']}), "
        f"{meta['faber_count']} Faber 1.x releases, {meta['radix_count']} pre-1.0 archive releases."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
