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


def count_words(body: str) -> int:
    return len(re.findall(r"\b\w+\b", body or ""))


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


def truncate_sentences(text: str, max_chars: int = 235) -> str:
    clean = re.sub(r"\s+", " ", text).strip()
    if len(clean) <= max_chars:
        return clean
    # Try splitting on sentence boundaries (. ! ?) followed by space + uppercase or backtick
    sentences = re.split(r"(?<=[.!?])\s+(?=[A-Z`\"'])", clean)
    acc = ""
    for sent in sentences:
        candidate = f"{acc} {sent}".strip() if acc else sent
        if len(candidate) <= max_chars:
            acc = candidate
        else:
            break
    if acc and len(acc) >= 60:
        return acc
    cut = clean[: max_chars - 1].rsplit(" ", 1)[0].rstrip(",;:")
    if cut.count("`") % 2 == 1:
        cut = cut.rsplit("`", 1)[0].rstrip(" ,;:-—")
    return f"{cut}…"


def extract_summary_md(body: str, max_chars: int = 235) -> str:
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
    return truncate_sentences(chosen, max_chars=max_chars)


def find_platform_assets(rel: dict[str, Any]) -> dict[str, dict[str, Any]]:
    assets = rel.get("assets") or []
    found: dict[str, dict[str, Any]] = {}
    for key, triple in (("macos", "aarch64-apple-darwin"), ("linux", "x86_64-unknown-linux-gnu")):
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


def render_metrics(
    latest: dict[str, Any],
    latest_date: str,
    faber_releases: list[dict[str, Any]],
    radix_releases: list[dict[str, Any]],
) -> str:
    latest_ver = SEMVER_FABER_RE.match(latest["tag_name"])
    assert latest_ver is not None
    ver_str = ".".join(latest_ver.groups())
    oldest_faber_date = extract_date(faber_releases[-1])
    total_words = sum(count_words(r.get("body") or "") for r in faber_releases)
    total_all = len(faber_releases) + len(radix_releases)
    return "\n".join(
        [
            '  <div class="metric-strip" aria-label="Release summary">',
            '    <div class="metric">',
            f'      <span class="metric-val">v{html.escape(ver_str)}</span>',
            '      <span class="metric-label">Latest release</span>',
            f'      <span class="metric-sub">{html.escape(format_date_human(latest_date))}</span>',
            '    </div>',
            '    <div class="metric">',
            f'      <span class="metric-val">{len(faber_releases)}</span>',
            '      <span class="metric-label">Faber 1.x releases</span>',
            f'      <span class="metric-sub">{html.escape(oldest_faber_date)} → {html.escape(latest_date)}</span>',
            '    </div>',
            '    <div class="metric">',
            f'      <span class="metric-val">{total_words:,}</span>',
            '      <span class="metric-label">Words of 1.x notes</span>',
            '      <span class="metric-sub">Full technical changelogs</span>',
            '    </div>',
            '    <div class="metric">',
            f'      <span class="metric-val">{total_all}</span>',
            '      <span class="metric-label">Total tagged builds</span>',
            f'      <span class="metric-sub">1.x + {len(radix_releases)} pre-1.0 archive</span>',
            '    </div>',
            '  </div>',
        ]
    )


def render_latest(
    latest: dict[str, Any],
    latest_date: str,
    source_tags: set[str],
    main_sha: str,
) -> str:
    tag = latest["tag_name"]
    ver = tag.removeprefix("faber-v")
    rel_url = latest["html_url"]
    summary_html = render_inline_md(extract_summary_md(latest.get("body") or "", max_chars=320))
    assets = find_platform_assets(latest)
    words = count_words(latest.get("body") or "")

    asset_rows: list[str] = []
    if "macos" in assets:
        a = assets["macos"]
        sha = f' · <a href="{html.escape(a["sha_url"])}">SHA-256</a>' if a["sha_url"] else ""
        asset_rows.append(
            f'            <tr><th>macOS arm64</th><td><a href="{html.escape(a["url"])}">.tar.gz ({a["mib"]:.1f} MiB)</a>{sha}</td></tr>'
        )
    if "linux" in assets:
        a = assets["linux"]
        sha = f' · <a href="{html.escape(a["sha_url"])}">SHA-256</a>' if a["sha_url"] else ""
        asset_rows.append(
            f'            <tr><th>Linux x64</th><td><a href="{html.escape(a["url"])}">.tar.gz ({a["mib"]:.1f} MiB)</a>{sha}</td></tr>'
        )
    src_tag = f"v{ver}"
    if src_tag in source_tags:
        asset_rows.append(
            f'            <tr><th>Source tag</th><td><a href="https://github.com/{SOURCE_REPO}/tree/{html.escape(src_tag)}">{SOURCE_REPO}@{html.escape(src_tag)}</a></td></tr>'
        )
    asset_rows.append(
        f'            <tr><th>Release notes</th><td><a href="{html.escape(rel_url)}">{html.escape(tag)} ({words:,} words) ↗</a></td></tr>'
    )

    install_sh_url = f"https://raw.githubusercontent.com/{SOURCE_REPO}/{main_sha}/install.sh"

    return "\n".join(
        [
            '    <div class="split-60-40">',
            '      <div>',
            '        <div class="rel-latest-head">',
            f'          <span class="badge badge-living">Latest · faber {html.escape(ver)}</span>',
            f'          <span class="sec-meta">{html.escape(format_date_human(latest_date))}</span>',
            '        </div>',
            f'        <p class="prose" style="margin-top:10px;">{summary_html}</p>',
            '        <div class="paper-actions" style="margin-top:14px;">',
            f'          <a class="btn-primary" href="{html.escape(rel_url)}">Release notes &amp; assets ↗</a>',
            '          <a class="btn-secondary" href="/start/">Full install &amp; onboarding guide →</a>',
            '        </div>',
            '      </div>',
            '      <div>',
            f'        <h3 class="kv-head">Direct archives (<code>{html.escape(tag)}</code>)</h3>',
            '        <table class="kv-table">',
            '          <tbody>',
            *asset_rows,
            '          </tbody>',
            '        </table>',
            '      </div>',
            '    </div>',
            '',
            '    <div class="code-block" data-tab-group style="margin-top:6px;">',
            '      <div class="code-head">',
            f'        <span class="code-title">Install <code>faber {html.escape(ver)}</code></span>',
            '        <div class="code-right">',
            '          <span class="code-caption" data-cmd-target>Downloads, verifies SHA-256, installs into ~/.faber/bin</span>',
            '          <div class="tab-strip" role="tablist" aria-label="Install method">',
            '            <button type="button" class="pill-btn" role="tab" aria-selected="true" data-active="true" data-tab-target="rel-sh" data-cmd-note="Downloads, verifies SHA-256, installs into ~/.faber/bin">Shell script</button>',
            '            <button type="button" class="pill-btn" role="tab" aria-selected="false" data-tab-target="rel-brew" data-cmd-note="Homebrew tap for macOS arm64 &amp; Linux x64">Homebrew</button>',
            '            <button type="button" class="pill-btn" role="tab" aria-selected="false" data-tab-target="rel-pkg" data-cmd-note="npm, PyPI (uvx), or Cargo binstall">npm / uvx / Cargo</button>',
            '          </div>',
            '        </div>',
            '      </div>',
            '',
            f'<pre class="code-pre" data-tab-panel="rel-sh"><code>curl -fsSL {html.escape(install_sh_url)} \\',
            f'  | sh -s -- --version {html.escape(ver)}',
            'export PATH="$HOME/.faber/bin:$PATH"',
            'faber --version</code></pre>',
            '',
            '<pre class="code-pre" data-tab-panel="rel-brew" hidden><code>brew install faberlang/tap/faber',
            'faber --version</code></pre>',
            '',
            '<pre class="code-pre" data-tab-panel="rel-pkg" hidden><code><span class="tok-cm"># npm (exposes faber and fsh)</span>',
            'npm install -g faberlang',
            '',
            '<span class="tok-cm"># PyPI / uv</span>',
            'uvx faberlang --version',
            '',
            '<span class="tok-cm"># Cargo binstall</span>',
            'cargo binstall faber</code></pre>',
            '    </div>',
        ]
    )


def render_faber_table(faber_releases: list[dict[str, Any]], source_tags: set[str]) -> str:
    rows: list[str] = []
    for idx, rel in enumerate(faber_releases):
        tag = rel["tag_name"]
        ver = tag.removeprefix("faber-v")
        date_str = extract_date(rel)
        summary_html = render_inline_md(extract_summary_md(rel.get("body") or "", max_chars=210))
        words = count_words(rel.get("body") or "")
        rel_url = rel["html_url"]
        assets = find_platform_assets(rel)

        dl_links: list[str] = []
        if "macos" in assets:
            dl_links.append(f'<a href="{html.escape(assets["macos"]["url"])}">macOS</a>')
        if "linux" in assets:
            dl_links.append(f'<a href="{html.escape(assets["linux"]["url"])}">Linux</a>')
        src_tag = f"v{ver}"
        if src_tag in source_tags:
            dl_links.append(f'<a href="https://github.com/{SOURCE_REPO}/tree/{html.escape(src_tag)}">Source</a>')

        sub_parts = [f"{words:,} words"]
        if dl_links:
            sub_parts.append(" · ".join(dl_links))
        sub_html = " · ".join(sub_parts)

        tr_cls = ' class="highlight"' if idx == 0 else ""
        ver_cls = "td-mono td-accent" if idx == 0 else "td-mono"
        rows.append(
            "\n".join(
                [
                    f"          <tr{tr_cls}>",
                    f'            <td class="{ver_cls}"><a href="{html.escape(rel_url)}">v{html.escape(ver)}</a></td>',
                    f'            <td class="td-mono td-muted">{html.escape(date_str)}</td>',
                    f'            <td class="rel-summary">{summary_html}</td>',
                    f'            <td class="td-mono td-right">',
                    f'              <a href="{html.escape(rel_url)}">Release notes ↗</a>',
                    f'              <span class="td-sub">{sub_html}</span>',
                    '            </td>',
                    "          </tr>",
                ]
            )
        )

    return "\n".join(
        [
            '    <div class="table-wrap">',
            '      <table class="booktabs rel-table">',
            '        <thead>',
            '          <tr>',
            '            <th>Version</th>',
            '            <th>Date</th>',
            '            <th>Highlights</th>',
            '            <th class="td-right">Notes &amp; Binaries</th>',
            '          </tr>',
            '        </thead>',
            '        <tbody>',
            *rows,
            '        </tbody>',
            '      </table>',
            '    </div>',
        ]
    )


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
            f'<td class="td-muted">Rolling build of <code>main</code> (refreshed automatically on macOS arm64 &amp; Linux x64).</td>'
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
            words = count_words(rel.get("body") or "")
            rel_url = rel["html_url"]
            archive_rows.append(
                f'            <tr><td class="td-mono">radix v{html.escape(ver)}</td>'
                f'<td class="td-mono td-muted">{html.escape(date_str)}</td>'
                f'<td class="td-mono td-muted">{words:,} words</td>'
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
                '              <th>Notes</th>',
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
    updated = replace_block(updated, "METRICS", render_metrics(latest, latest_date, fabers, radixes))
    updated = replace_block(updated, "LATEST_RELEASE", render_latest(latest, latest_date, source_tags, main_sha))
    updated = replace_block(updated, "RELEASES_TABLE", render_faber_table(fabers, source_tags))
    updated = replace_block(updated, "ROLLING_AND_ARCHIVE", render_rolling_and_archive(edge, nightly_list, radixes))
    updated = replace_inline(updated, "FOOTER_VERSION", f"faber {html.escape(latest_ver)}")
    updated = replace_inline(updated, "HISTORY_COUNT", f"{len(fabers)} releases")

    meta = {
        "latest_version": latest_ver,
        "latest_date": latest_date,
        "source_main_sha": main_sha,
        "faber_count": len(fabers),
        "radix_count": len(radixes),
        "nightly_count": len(nightly_list),
    }
    return updated, meta


def sync_install_surfaces(site_dir: Path, latest_ver: str, latest_date: str, main_sha: str) -> list[tuple[Path, str, str]]:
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
            r"https://raw\.githubusercontent\.com/faberlang/faber/[0-9a-f]+/install\.sh \\\n  \| sh -s -- --version \d+\.\d+\.\d+",
            f"https://raw.githubusercontent.com/faberlang/faber/{main_sha}/install.sh \\\n  | sh -s -- --version {latest_ver}",
            s,
        )
        s = re.sub(
            r"(<span>faberlang\.org/start · MIT OR Apache-2\.0</span>\n    <span>faber )\d+\.\d+\.\d+(</span>)",
            rf"\g<1>{latest_ver}\g<2>",
            s,
        )
        return s

    apply("start/index.html", upd_start)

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
        lambda s: re.sub(r'"version": "\d+\.\d+\.\d+"', f'"version": "{latest_ver}"', s, count=1),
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
            r"https://raw\.githubusercontent\.com/faberlang/faber/[0-9a-f]+/install\.sh \\\n  \| sh -s -- --version \d+\.\d+\.\d+",
            f"https://raw.githubusercontent.com/faberlang/faber/{main_sha}/install.sh \\\n  | sh -s -- --version {latest_ver}",
            s,
        )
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
