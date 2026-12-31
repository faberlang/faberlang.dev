#!/usr/bin/env python3
"""Build the static HTML Language Reference tree for faberlang.org from a `faber` binary.

Reads everything live from the supplied binary:
  - `faber --version`
  - `faber explain --export` (Part II construct entries, redirects, Part III grammar)
  - `faber skill read <skill> <file>` (Part I language guide chapters)

Generates:
  <out>/reference/index.html                    redirect to /reference/current/
  <out>/reference/current/index.html            Hero (PDF Read/Download) + search + full 3-part TOC
  <out>/reference/current/guide/<slug>/         Part I chapters (8 chapters)
  <out>/reference/current/<slug>/               Part II construct entries (~275 pages)
  <out>/reference/current/legacy/               Part II legacy spellings redirect table
  <out>/reference/current/grammar/              Part III formal EBNF grammar appendix
  <out>/reference/current/search-index.json     Client-side search index

Optionally appends every generated canonical URL to a staged `sitemap.xml`.
Stdlib-only Python 3.11+.
"""

from __future__ import annotations

import argparse
import datetime
import html
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from contextlib import nullcontext
from pathlib import Path
from xml.etree import ElementTree as ET

SCRIPTS_DIR = Path(__file__).resolve().parent
BASE_URL = "https://faberlang.org"
REF_PREFIX = "/reference/current"
PDF_FILENAME = "faber-language-reference.pdf"
_ACTIVE_HIGHLIGHTER: object | None = None


def _load_highlight_faber():
    mod = sys.modules.get("highlight_faber")
    if mod is not None:
        return mod
    path = SCRIPTS_DIR / "highlight-faber.py"
    spec = importlib.util.spec_from_file_location("highlight_faber", path)
    if spec is None or spec.loader is None:
        return None
    mod = importlib.util.module_from_spec(spec)
    sys.modules["highlight_faber"] = mod
    spec.loader.exec_module(mod)
    return mod

# Part I chapters in canonical compendium order: (skill, file, url_slug, fallback_title).
CHAPTER_SPECS: tuple[tuple[str, str, str, str], ...] = (
    ("faber", "README.md", "language-overview", "Language Overview"),
    ("faber-types", "README.md", "types-and-numerics", "Types, Ownership & Numeric Policies"),
    ("faber-collections", "README.md", "collections-and-ranges", "Collections, Slices & Ranges"),
    ("faber-packages", "README.md", "packages-and-builds", "Packages, Manifests & Builds"),
    ("faber-errors", "README.md", "errors-and-recovery", "Errors and Recovery"),
    ("faber-norma", "README.md", "standard-library", "Standard Library (norma:*)"),
    ("faber-kernels", "README.md", "kernels-and-devices", "Shaped Compute Kernels & Devices"),
    ("faber", "IDIOMS.md", "canonical-idioms", "Canonical Idioms & Style"),
)

# Part II chapter order — matches scripts/build-reference-compendium.py.
KIND_ORDER: tuple[str, ...] = (
    "keyword",
    "operator",
    "type",
    "annotation",
    "modifier",
    "literal",
    "conversion",
    "concept",
)

KIND_TITLES: dict[str, str] = {
    "keyword": "Keywords",
    "operator": "Operators",
    "type": "Types",
    "annotation": "Annotations",
    "modifier": "Modifiers",
    "literal": "Literals",
    "conversion": "Conversions",
    "concept": "Concepts",
}

KATEX_HEAD = """\
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css" crossorigin="anonymous">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js" crossorigin="anonymous"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js" crossorigin="anonymous"
  onload="renderMathInElement(document.getElementById('main'), {delimiters:[{left:'$$',right:'$$',display:true},{left:'\\\\[',right:'\\\\]',display:true},{left:'$',right:'$',display:false}], ignoredTags:['script','noscript','style','textarea','pre','code'], throwOnError:false});"></script>"""

SUBBAR_HTML = """\
  <div class="subbar">
    <nav class="subbar-in" aria-label="Social and community links">
      <div class="subbar-group">
        <span class="subbar-label">Follow</span>
        <ul class="subbar-links">
          <li>
            <a href="https://x.com/faberlang" target="_blank" rel="me noopener noreferrer" aria-label="X (@faberlang)" title="X — @faberlang">
              <svg class="subbar-icon" viewBox="0 0 16 16" aria-hidden="true"><path fill="currentColor" d="M12.6 1.75h2.25l-4.92 5.62L15.7 15h-4.53l-3.55-4.64L3.56 15H1.3l5.26-6.01L1.02 1.75h4.64l3.2 4.24 3.74-4.24Zm-.79 11.9h1.25L4.97 3.03H3.63l8.18 10.62Z"/></svg>
              <span class="subbar-handle">@faberlang</span>
              <span class="subbar-ext" aria-hidden="true">↗</span>
            </a>
          </li>
          <li>
            <a href="https://huggingface.co/faberlang" target="_blank" rel="me noopener noreferrer" aria-label="Hugging Face (faberlang)" title="Hugging Face — faberlang">
              <svg class="subbar-icon subbar-icon-hf" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.95" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="11.2" r="7.8"/><circle cx="9.2" cy="9.8" r="1.05" fill="currentColor" stroke="none"/><circle cx="14.8" cy="9.8" r="1.05" fill="currentColor" stroke="none"/><path d="M8.8 13.1c.9 1.3 2 1.9 3.2 1.9s2.3-.6 3.2-1.9"/><path d="M4.6 14.5c-1.3.1-2.1 1.1-1.9 2.4.3 1.7 1.9 3.1 4.1 3.1 1.1 0 2-.4 2.5-1.1"/><path d="M19.4 14.5c1.3.1 2.1 1.1 1.9 2.4-.3 1.7-1.9 3.1-4.1 3.1-1.1 0-2-.4-2.5-1.1"/></svg>
              <span class="subbar-handle">faberlang</span>
              <span class="subbar-ext" aria-hidden="true">↗</span>
            </a>
          </li>
          <li>
            <a href="https://github.com/faberlang" target="_blank" rel="me noopener noreferrer" aria-label="GitHub (faberlang)" title="GitHub — faberlang">
              <svg class="subbar-icon" viewBox="0 0 16 16" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="M8 1.25a6.75 6.75 0 0 0-2.13 13.15c.34.06.46-.15.46-.33 0-.16-.01-.69-.01-1.26-1.88.41-2.28-.8-2.28-.8-.31-.78-.75-.99-.75-.99-.62-.42.05-.41.05-.41.68.05 1.04.7 1.04.7.6 1.04 1.59.74 1.98.56.06-.44.24-.74.43-.91-1.5-.17-3.08-.75-3.08-3.34 0-.74.26-1.34.7-1.82-.07-.17-.3-.86.07-1.79 0 0 .57-.18 1.86.69a6.47 6.47 0 0 1 3.38 0c1.29-.87 1.86-.69 1.86-.69.37.93.14 1.62.07 1.79.44.48.7 1.08.7 1.82 0 2.6-1.58 3.17-3.09 3.34.24.21.46.63.46 1.26 0 .91-.01 1.64-.01 1.87 0 .18.12.39.46.33A6.75 6.75 0 0 0 8 1.25Z"/></svg>
              <span class="subbar-handle">faberlang</span>
              <span class="subbar-ext" aria-hidden="true">↗</span>
            </a>
          </li>
        </ul>
      </div>
      <div class="subbar-group subbar-contact">
        <span class="subbar-label">Contact</span>
        <ul class="subbar-links">
          <li>
            <a href="mailto:faber@faberlang.org" aria-label="Email faber@faberlang.org" title="Email — faber@faberlang.org">
              <svg class="subbar-icon" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="1.75" y="3.25" width="12.5" height="9.5" rx="1.25"/><path d="m2.25 4 5.75 4.25L13.75 4"/></svg>
              <span class="subbar-handle">faber@faberlang.org</span>
            </a>
          </li>
        </ul>
      </div>
    </nav>
  </div>"""


# --------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------


def h(text: str) -> str:
    return html.escape(text, quote=True)


def slugify_heading(text: str) -> str:
    plain = re.sub(r"[`$*\\{}]", "", text)
    slug = re.sub(r"[^a-z0-9]+", "-", plain.lower()).strip("-")
    return slug or "section"


def kind_title(kind: str) -> str:
    return KIND_TITLES.get(kind, kind.replace("-", " ").title() + "s")


def category_title(category: str) -> str:
    return category.replace("-", " ").title()


def parse_version(text: str) -> str:
    words = text.split()
    if not words:
        raise ValueError("`faber --version` printed nothing")
    return words[-1]


def generation_date() -> str:
    epoch = os.environ.get("SOURCE_DATE_EPOCH")
    if epoch and epoch.isdigit():
        moment = datetime.datetime.fromtimestamp(int(epoch), datetime.timezone.utc)
    else:
        moment = datetime.datetime.now(datetime.timezone.utc)
    return moment.date().isoformat()


def run_faber(binary: str, *args: str) -> str:
    result = subprocess.run([binary, *args], capture_output=True, text=True, timeout=300)
    if result.returncode != 0:
        raise SystemExit(f"`{binary} {' '.join(args)}` failed ({result.returncode}): {result.stderr.strip()}")
    return result.stdout


def read_chapter(binary: str, skill: str, filename: str) -> str:
    """Read one Part I chapter from `binary`, supporting pre-1.35 Chapter 8 layout."""
    try:
        return run_faber(binary, "skill", "read", skill, filename)
    except SystemExit:
        if (skill, filename) == ("faber", "IDIOMS.md"):
            return run_faber(binary, "skill", "read", "canonical-faber", "README.md")
        raise


def strip_md_inline(text: str) -> str:
    text = re.sub(r"`([^`]+)`", r"\1", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    text = re.sub(r"\*([^*]+)\*", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return text.strip()


# --------------------------------------------------------------------------
# Inline & Block Markdown -> HTML (Part I chapters + Part II examples)
# --------------------------------------------------------------------------

_CODE_RE = re.compile(r"(`+)(?!`)(.+?)(?<!`)\1(?!`)", re.S)
_DISPLAY_MATH_RE = re.compile(r"\$\$(.+?)\$\$", re.S)
_INLINE_MATH_RE = re.compile(r"\$(?=[^\s$])((?:\\.|[^$\\])+?)\$")
_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
_AUTOLINK_RE = re.compile(r"<(https?://[^>\s]+)>")
_BOLD_RE = re.compile(r"\*\*(?=\S)(.+?)(?<=\S)\*\*", re.S)
_EM_STAR_RE = re.compile(r"\*(?=[^\s*])(.+?)(?<=[^\s*])\*", re.S)
_EM_UNDER_RE = re.compile(r"(?<![A-Za-z0-9])_(?=[^\s_])(.+?)(?<=[^\s_])_(?![A-Za-z0-9])", re.S)

_HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
_FENCE_RE = re.compile(r"^(\s*)```\s*(\S*)\s*(.*?)\s*$")
_LIST_RE = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$")
_TABLE_SEP_RE = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$")


def inline_md_to_html(md: str) -> str:
    out: list[str] = []
    plain: list[str] = []
    i = 0

    def flush() -> None:
        if plain:
            out.append(h("".join(plain)))
            plain.clear()

    while i < len(md):
        ch = md[i]
        if ch == "\\" and i + 1 < len(md) and not md[i + 1].isalnum():
            plain.append(md[i + 1])
            i += 2
            continue
        match = None
        if ch == "`":
            match = _CODE_RE.match(md, i)
            if match:
                body = match.group(2)
                if len(body) > 2 and body[0] == " " and body[-1] == " " and body.strip():
                    body = body[1:-1]
                flush()
                out.append(f"<code>{h(body)}</code>")
        elif ch == "$":
            match = _DISPLAY_MATH_RE.match(md, i) if md.startswith("$$", i) else None
            if match:
                flush()
                out.append(f'<div class="ref-math-block">$${h(match.group(1).strip())}$$</div>')
            else:
                match = _INLINE_MATH_RE.match(md, i)
                if match and not match.group(1).endswith(" "):
                    flush()
                    out.append(f'<span class="ref-math">${h(match.group(1))}$</span>')
                else:
                    match = None
        elif ch == "[":
            match = _LINK_RE.match(md, i)
            if match:
                flush()
                href = h(match.group(2))
                out.append(f'<a href="{href}">{inline_md_to_html(match.group(1))}</a>')
        elif ch == "<":
            match = _AUTOLINK_RE.match(md, i)
            if match:
                flush()
                url = h(match.group(1))
                out.append(f'<a href="{url}">{url}</a>')
        elif ch == "*":
            if md.startswith("**", i):
                match = _BOLD_RE.match(md, i)
                if match:
                    flush()
                    out.append(f"<strong>{inline_md_to_html(match.group(1))}</strong>")
            else:
                match = _EM_STAR_RE.match(md, i)
                if match:
                    flush()
                    out.append(f"<em>{inline_md_to_html(match.group(1))}</em>")
        elif ch == "_":
            if i == 0 or not md[i - 1].isalnum():
                match = _EM_UNDER_RE.match(md, i)
                if match:
                    flush()
                    out.append(f"<em>{inline_md_to_html(match.group(1))}</em>")
        if match:
            i = match.end()
            continue
        plain.append(ch)
        i += 1
    flush()
    return "".join(out)


def fence_caption(lang: str, info: str) -> str:
    parts = []
    for word in info.split():
        key, _, value = word.partition("=")
        if key == "reject" and value:
            parts.append("rejected with " + value)
        elif key == "file" and value:
            parts.append(value)
    if not parts and lang:
        parts.append(lang)
    return " · ".join(parts)


def code_block_html(code_lines: list[str], caption: str = "", lang: str = "fab") -> str:
    code = "\n".join(line.expandtabs(4).rstrip() for line in code_lines).strip("\n")
    head_label = caption or lang or "code"
    cls = f' class="language-{h(lang)}"' if lang else ""
    rendered = h(code)
    if _ACTIVE_HIGHLIGHTER is not None and lang.lower() in ("fab", "faber"):
        try:
            rendered = _ACTIVE_HIGHLIGHTER.highlight(code, name="reference.fab")
        except (OSError, RuntimeError):
            rendered = h(code)
    return (
        '<div class="code-block ref-code-block">\n'
        '  <div class="code-head">\n'
        f'    <span class="code-title">{h(head_label)}</span>\n'
        "  </div>\n"
        f'  <pre class="code-pre"><code{cls}>{rendered}</code></pre>\n'
        "</div>"
    )


def split_table_row(line: str) -> list[str]:
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|") and not line.endswith("\\|"):
        line = line[:-1]
    cells: list[str] = []
    cell: list[str] = []
    in_code = False
    in_math = False
    i = 0
    while i < len(line):
        ch = line[i]
        if ch == "\\" and line[i + 1 : i + 2] == "|":
            cell.append("|")
            i += 2
            continue
        if ch == "\\" and i + 1 < len(line):
            cell.append(line[i : i + 2])
            i += 2
            continue
        if ch == "`":
            in_code = not in_code
        elif ch == "$" and not in_code:
            in_math = not in_math
        if ch == "|" and not in_code and not in_math:
            cells.append("".join(cell).strip())
            cell = []
        else:
            cell.append(ch)
        i += 1
    cells.append("".join(cell).strip())
    return cells


def table_md_to_html(rows: list[list[str]]) -> str:
    cols = max(len(r) for r in rows)
    header = rows[0] + [""] * (cols - len(rows[0]))
    thead = "".join(f"<th>{inline_md_to_html(c)}</th>" for c in header)
    body_rows = []
    for row in rows[1:]:
        padded = row + [""] * (cols - len(row))
        tds = "".join(f"<td>{inline_md_to_html(c)}</td>" for c in padded)
        body_rows.append(f"      <tr>{tds}</tr>")
    tbody = "\n".join(body_rows)
    return (
        '<div class="table-wrap">\n'
        '  <table class="booktabs">\n'
        f"    <thead><tr>{thead}</tr></thead>\n"
        f"    <tbody>\n{tbody}\n    </tbody>\n"
        "  </table>\n"
        "</div>"
    )


def _indent_of(line: str) -> int:
    return len(line) - len(line.lstrip(" "))


def _collect_list(lines: list[str], start: int) -> tuple[list[str], int]:
    base = _indent_of(lines[start])
    block = [lines[start]]
    i = start + 1
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            j = i
            while j < len(lines) and not lines[j].strip():
                j += 1
            if j < len(lines) and _indent_of(lines[j]) > base:
                block.extend(lines[i:j])
                i = j
                continue
            break
        if _indent_of(line) > base or (_LIST_RE.match(line) and _indent_of(line) == base):
            block.append(line)
            i += 1
            continue
        if _FENCE_RE.match(line) or _HEADING_RE.match(line) or line.strip().startswith(("|", ">")):
            break
        block.append(line)
        i += 1
    return block, i


def _list_md_to_html(block: list[str], headings: list[tuple[int, str, str]], seen_ids: dict[str, int]) -> str:
    base = _indent_of(block[0])
    ordered = bool(re.match(r"\s*\d", block[0]))
    items: list[tuple[int, list[str]]] = []
    for line in block:
        match = _LIST_RE.match(line)
        if match and _indent_of(line) == base:
            width = len(match.group(1)) + len(match.group(2)) + 1
            items.append((width, [match.group(3)]))
        elif items:
            width = items[-1][0]
            items[-1][1].append(line[min(width, _indent_of(line)) :] if line.strip() else "")
    tag = "ol" if ordered else "ul"
    rendered = []
    for _, body in items:
        inner = markdown_to_html("\n".join(body), headings=headings, seen_ids=seen_ids, strip_h1=False)
        # Unwrap a single bare <p>...</p> for compact list items.
        m = re.fullmatch(r"<p>(.*?)</p>", inner.strip(), re.S)
        content = m.group(1) if m else inner
        rendered.append(f"  <li>{content}</li>")
    return f"<{tag}>\n" + "\n".join(rendered) + f"\n</{tag}>"


def _unique_id(base: str, seen_ids: dict[str, int]) -> str:
    count = seen_ids.get(base, 0) + 1
    seen_ids[base] = count
    return base if count == 1 else f"{base}-{count}"


def extract_chapter_meta(md: str, fallback_title: str) -> tuple[str, str]:
    """Return (title_text, first_paragraph_plain) from a chapter's Markdown."""
    title = fallback_title
    para: list[str] = []
    in_fence = False
    for line in md.splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = _HEADING_RE.match(line)
        if m:
            if len(m.group(1)) == 1 and title == fallback_title:
                title = strip_md_inline(m.group(2))
            elif para:
                break
            continue
        stripped = line.strip()
        if not stripped:
            if para:
                break
            continue
        if stripped.startswith((">", "|", "-", "*", "1.", "$$")):
            if para:
                break
            continue
        para.append(stripped)
    summary = strip_md_inline(" ".join(para))
    if len(summary) > 200:
        summary = summary[:197].rsplit(" ", 1)[0] + "…"
    return title, summary


def markdown_to_html(
    md: str,
    *,
    headings: list[tuple[int, str, str]] | None = None,
    seen_ids: dict[str, int] | None = None,
    strip_h1: bool = False,
) -> str:
    if headings is None:
        headings = []
    if seen_ids is None:
        seen_ids = {}
    lines = md.splitlines()
    out: list[str] = []
    para: list[str] = []
    skipped_h1 = False
    i = 0

    def flush_para() -> None:
        if para:
            out.append(f"<p>{inline_md_to_html(' '.join(para))}</p>")
            para.clear()

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if not stripped:
            flush_para()
            i += 1
            continue
        fence = _FENCE_RE.match(line)
        if fence:
            flush_para()
            lang, info = fence.group(2), fence.group(3)
            code: list[str] = []
            i += 1
            while i < len(lines) and not re.match(r"^\s*```\s*$", lines[i]):
                code.append(lines[i])
                i += 1
            i += 1
            out.append(code_block_html(code, caption=fence_caption(lang, info), lang=lang or "text"))
            continue
        if stripped.startswith("$$"):
            flush_para()
            if stripped != "$$" and stripped.endswith("$$") and len(stripped) > 4:
                body = stripped[2:-2].strip()
                i += 1
            else:
                math_lines = [stripped[2:]] if len(stripped) > 2 else []
                i += 1
                while i < len(lines) and not lines[i].strip().endswith("$$"):
                    math_lines.append(lines[i])
                    i += 1
                if i < len(lines):
                    tail = lines[i].strip()[:-2]
                    if tail:
                        math_lines.append(tail)
                    i += 1
                body = "\n".join(math_lines).strip()
            out.append(f'<div class="ref-math-block">$${h(body)}$$</div>')
            continue
        heading = _HEADING_RE.match(line)
        if heading:
            flush_para()
            level = len(heading.group(1))
            raw_title = heading.group(2)
            if strip_h1 and level == 1 and not skipped_h1:
                skipped_h1 = True
                i += 1
                continue
            anchor = _unique_id(slugify_heading(raw_title), seen_ids)
            headings.append((level, anchor, strip_md_inline(raw_title)))
            tag = f"h{min(level, 6)}"
            out.append(f'<{tag} id="{anchor}">{inline_md_to_html(raw_title)}</{tag}>')
            i += 1
            continue
        if re.match(r"^\s*([-*_])(?:\s*\1){2,}\s*$", line):
            flush_para()
            out.append("<hr>")
            i += 1
            continue
        if stripped.startswith("<!--"):
            flush_para()
            while i < len(lines) and "-->" not in lines[i]:
                i += 1
            i += 1
            continue
        if stripped.startswith(">"):
            flush_para()
            quoted: list[str] = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quoted.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            inner = markdown_to_html("\n".join(quoted), headings=headings, seen_ids=seen_ids, strip_h1=False)
            out.append(f'<blockquote class="ref-quote">\n{inner}\n</blockquote>')
            continue
        if stripped.startswith("|") and i + 1 < len(lines) and _TABLE_SEP_RE.match(lines[i + 1]):
            flush_para()
            rows = [split_table_row(line)]
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(split_table_row(lines[i]))
                i += 1
            out.append(table_md_to_html(rows))
            continue
        if _LIST_RE.match(line):
            flush_para()
            block, i = _collect_list(lines, i)
            out.append(_list_md_to_html(block, headings, seen_ids))
            continue
        para.append(stripped)
        i += 1
    flush_para()
    return "\n".join(out)


# --------------------------------------------------------------------------
# LaTeX Explain -> HTML (Part II `+++ latex explain`)
# --------------------------------------------------------------------------


def _read_braced(src: str, pos: int) -> tuple[str, int]:
    """Read a balanced `{...}` group starting at `pos` (pointing at `{`)."""
    if pos >= len(src) or src[pos] != "{":
        return "", pos
    depth = 0
    i = pos
    while i < len(src):
        ch = src[i]
        if ch == "\\" and i + 1 < len(src):
            i += 2
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return src[pos + 1 : i], i + 1
        i += 1
    return src[pos + 1 :], len(src)


def _unescape_latex_code(src: str) -> str:
    """Decode LaTeX escapes inside `\\texttt{...}` into literal code text."""
    out: list[str] = []
    i = 0
    while i < len(src):
        ch = src[i]
        if ch == "\\" and i + 1 < len(src):
            if src.startswith(r"\textbackslash{}", i):
                out.append("\\")
                i += len(r"\textbackslash{}")
                continue
            if src.startswith(r"\textbackslash", i) and (
                i + len(r"\textbackslash") == len(src) or not src[i + len(r"\textbackslash")].isalpha()
            ):
                out.append("\\")
                i += len(r"\textbackslash")
                if i < len(src) and src[i] == " ":
                    i += 1
                continue
            if src.startswith(r"\textasciitilde{}", i):
                out.append("~")
                i += len(r"\textasciitilde{}")
                continue
            if src.startswith(r"\textasciicircum{}", i):
                out.append("^")
                i += len(r"\textasciicircum{}")
                continue
            if src.startswith(r"\^{}", i):
                out.append("^")
                i += 4
                continue
            if src.startswith(r"\~{}", i):
                out.append("~")
                i += 4
                continue
            if src.startswith(r"\dots", i):
                out.append("…")
                i += 5
                if src[i : i + 2] == "{}":
                    i += 2
                continue
            nxt = src[i + 1]
            if nxt in ("_", "{", "}", "&", "%", "#", "$", "~", "^", " "):
                out.append(nxt)
                i += 2
                continue
            if nxt == "\\":
                out.append("\\")
                i += 2
                continue
        out.append(ch)
        i += 1
    return "".join(out)


def latex_inline_to_html(src: str) -> str:
    """Convert inline LaTeX prose (`\\texttt`, `\\textbf`, `\\emph`, `$...$`, escapes) to HTML."""
    out: list[str] = []
    plain: list[str] = []
    i = 0

    def flush() -> None:
        if plain:
            text = "".join(plain)
            text = text.replace("``", "\u201c").replace("''", "\u201d")
            text = text.replace("---", "\u2014").replace("--", "\u2013")
            out.append(h(text).replace("~", "&nbsp;"))
            plain.clear()

    while i < len(src):
        ch = src[i]
        if ch == "$":
            match = _INLINE_MATH_RE.match(src, i)
            if match:
                flush()
                out.append(f'<span class="ref-math">${h(match.group(1))}$</span>')
                i = match.end()
                continue
        if ch == "\\" and i + 1 < len(src):
            if src.startswith(r"\[", i):
                end = src.find(r"\]", i + 2)
                if end != -1:
                    flush()
                    body = src[i + 2 : end].strip()
                    out.append(f'<div class="ref-math-block">\\[{h(body)}\\]</div>')
                    i = end + 2
                    continue
            if src.startswith(r"\texttt{", i):
                flush()
                inner, i = _read_braced(src, i + len(r"\texttt"))
                out.append(f"<code>{h(_unescape_latex_code(inner))}</code>")
                continue
            if src.startswith(r"\textbf{", i):
                flush()
                inner, i = _read_braced(src, i + len(r"\textbf"))
                out.append(f"<strong>{latex_inline_to_html(inner)}</strong>")
                continue
            if src.startswith(r"\emph{", i):
                flush()
                inner, i = _read_braced(src, i + len(r"\emph"))
                out.append(f"<em>{latex_inline_to_html(inner)}</em>")
                continue
            if src.startswith(r"\textbackslash{}", i):
                plain.append("\\")
                i += len(r"\textbackslash{}")
                continue
            if src.startswith(r"\textbackslash", i) and (
                i + len(r"\textbackslash") == len(src) or not src[i + len(r"\textbackslash")].isalpha()
            ):
                plain.append("\\")
                i += len(r"\textbackslash")
                if i < len(src) and src[i] == " ":
                    i += 1
                continue
            if src.startswith(r"\^{}", i):
                plain.append("^")
                i += 4
                continue
            if src.startswith(r"\~{}", i):
                plain.append("~")
                i += 4
                continue
            if src.startswith(r"\dots", i):
                plain.append("…")
                i += 5
                if src[i : i + 2] == "{}":
                    i += 2
                continue
            if src.startswith(r"\le", i) and (i + 3 == len(src) or not src[i + 3].isalpha()):
                plain.append("≤")
                i += 3
                continue
            nxt = src[i + 1]
            if nxt == "\\":
                flush()
                out.append("<br>")
                i += 2
                continue
            if nxt in ("_", "{", "}", "&", "%", "#", "$", " ", "^", "~"):
                plain.append(nxt)
                i += 2
                continue
        plain.append(ch)
        i += 1
    flush()
    return "".join(out)


def _render_latex_paragraphs(chunk: str) -> list[str]:
    """Split a plain LaTeX text chunk (possibly with `\\[...\\]` display math) into HTML blocks."""
    out: list[str] = []
    # Split on display math blocks first so equations stand outside <p>.
    tokens = re.split(r"(\\\[.*?\\\])", chunk, flags=re.S)
    for tok in tokens:
        if not tok.strip():
            continue
        if tok.startswith(r"\[") and tok.endswith(r"\]"):
            body = tok[2:-2].strip()
            out.append(f'<div class="ref-math-block">\\[{h(body)}\\]</div>')
        else:
            for para in re.split(r"\n\s*\n", tok.strip()):
                cleaned = " ".join(line.strip() for line in para.splitlines() if line.strip())
                if cleaned:
                    out.append(f"<p>{latex_inline_to_html(cleaned)}</p>")
    return out


def _latex_tabular_to_html(body: str) -> str:
    rows = []
    for raw_row in re.split(r"\\\\", body):
        cleaned = raw_row.strip()
        if not cleaned or cleaned in (r"\hline", r"\toprule", r"\midrule", r"\bottomrule"):
            continue
        cleaned = re.sub(r"\\(?:hline|toprule|midrule|bottomrule)\b", "", cleaned).strip()
        if not cleaned:
            continue
        cells = [c.strip() for c in re.split(r"(?<!\\)&", cleaned)]
        tds = "".join(f"<td>{latex_inline_to_html(c)}</td>" for c in cells)
        rows.append(f"      <tr>{tds}</tr>")
    return (
        '<div class="table-wrap">\n'
        '  <table class="booktabs">\n'
        "    <tbody>\n" + "\n".join(rows) + "\n    </tbody>\n"
        "  </table>\n"
        "</div>"
    )


def latex_explain_to_html(latex: str) -> str:
    """Convert a `+++ latex explain` section (subsections, lists, verbatim, tabular, math, prose)."""
    out: list[str] = []
    block_re = re.compile(
        r"(\\subsection\*\{[^}]*\})"
        r"|(\\begin\{(itemize|enumerate)\}(.*?)\\end\{\3\})"
        r"|(\\begin\{verbatim\}(.*?)\\end\{verbatim\})"
        r"|((?:\\begin\{center\}\s*)?\\begin\{tabular\}\{[^}]*\}(.*?)\\end\{tabular\}(?:\s*\\end\{center\})?)",
        re.S,
    )
    pos = 0
    for m in block_re.finditer(latex):
        if m.start() > pos:
            out.extend(_render_latex_paragraphs(latex[pos : m.start()]))
        if m.group(1):
            title = m.group(1)[len(r"\subsection*{") : -1]
            anchor = slugify_heading(title)
            out.append(f'<h3 id="{anchor}">{latex_inline_to_html(title)}</h3>')
        elif m.group(2):
            env = m.group(3)
            body = m.group(4)
            tag = "ol" if env == "enumerate" else "ul"
            raw_items = re.split(r"(?:^|\n)\s*\\item\b", body)
            lis = []
            for raw in raw_items:
                item_text = raw.strip()
                if not item_text:
                    continue
                rendered_parts = _render_latex_paragraphs(item_text)
                if len(rendered_parts) == 1 and rendered_parts[0].startswith("<p>") and rendered_parts[0].endswith("</p>"):
                    inner = rendered_parts[0][3:-4]
                else:
                    inner = "\n".join(rendered_parts)
                lis.append(f"  <li>{inner}</li>")
            if lis:
                out.append(f"<{tag}>\n" + "\n".join(lis) + f"\n</{tag}>")
        elif m.group(5):
            out.append(code_block_html(m.group(6).strip("\n").splitlines(), caption="text", lang="text"))
        elif m.group(7):
            out.append(_latex_tabular_to_html(m.group(8)))
        pos = m.end()
    if pos < len(latex):
        out.extend(_render_latex_paragraphs(latex[pos:]))
    return "\n".join(out)


def example_body_to_html(body: str) -> str:
    """Extract and render the `+++ faber` example code block from an export entry body."""
    head, fence, rest = body.partition("```")
    prose = "" if head.lstrip().startswith("====") else head.strip()
    parts: list[str] = []
    if prose:
        parts.append(markdown_to_html(prose))
    if fence:
        parts.append(markdown_to_html(fence + rest))
    return "\n".join(parts)


# --------------------------------------------------------------------------
# Cross-reference index & grammar formatting
# --------------------------------------------------------------------------


class Index:
    def __init__(self, export: dict) -> None:
        self.entries = export.get("entries", [])
        self.term_by_slug = {e["slug"]: e["term"] for e in self.entries}
        self.targets: dict[str, str] = {}
        for entry in self.entries:
            self.targets.setdefault(entry["term"], entry["slug"])
            for alias in entry.get("aliases", []):
                self.targets.setdefault(alias, entry["slug"])
        for entry in self.entries:
            self.targets.setdefault(entry["slug"], entry["slug"])
        for redirect in export.get("redirects", []):
            slug = redirect.get("canonical_slug")
            if slug in self.term_by_slug:
                self.targets.setdefault(redirect["term"], slug)
        self.grammar_ids = {rule["id"] for rule in export.get("grammar", [])}

    def resolve(self, name: str) -> str | None:
        return self.targets.get(name)


_RHS_TOKEN_RE = re.compile(r"'(?:[^'\\]|\\.)*'|[A-Za-z_][A-Za-z0-9_]*|\s+|.", re.S)


def rhs_to_html(rhs: str, ids: set[str], grammar_prefix: str) -> str:
    parts = []
    for tok in _RHS_TOKEN_RE.findall(rhs):
        if tok in ids:
            parts.append(f'<a href="{grammar_prefix}#{h(tok)}">{h(tok)}</a>')
        else:
            parts.append(h(tok))
    return "".join(parts)


def grammar_table_html(rules: list[dict], ids: set[str], *, anchor: bool, grammar_prefix: str) -> str:
    rows = []
    for rule in rules:
        pid = rule["id"]
        rhs = rule.get("rhs", "")
        if anchor:
            lhs = f'<code class="ref-gram-lhs">{h(pid)}</code>'
            row_attr = f' id="{h(pid)}"'
        else:
            lhs = f'<a href="{grammar_prefix}#{h(pid)}"><code>{h(pid)}</code></a>'
            row_attr = ""
        rhs_html = (
            f"<code>{rhs_to_html(rhs, ids, grammar_prefix)}</code>"
            if rhs
            else '<span class="ref-gram-lex">lexical token</span>'
        )
        rows.append(
            f'      <tr{row_attr}><td class="ref-gram-id">{lhs}</td>'
            f'<td class="ref-gram-op"><code>::=</code></td>'
            f'<td class="ref-gram-rhs">{rhs_html}</td></tr>'
        )
    return (
        '<div class="table-wrap">\n'
        '  <table class="booktabs ref-grammar-table">\n'
        "    <tbody>\n" + "\n".join(rows) + "\n    </tbody>\n"
        "  </table>\n"
        "</div>"
    )


# --------------------------------------------------------------------------
# Page Chrome & Rendering
# --------------------------------------------------------------------------


def expand_reference_description(description: str, context: str, version: str) -> str:
    """Lengthen stub meta descriptions (under 70 chars) with reference context, staying <= 160 chars."""
    text = description.strip()
    if len(text) >= 70:
        return text
    if text and text[-1] not in ".!?":
        text += "."
    suffix = f" {context} in the Faber {version} Language Reference, with syntax, explanation, and examples."
    if len(text) + len(suffix) > 160:
        suffix = f" {context} in the Faber {version} Language Reference."
    if len(text) + len(suffix) > 160:
        return text
    return (text + suffix).strip()


def reference_seo_head(
    *,
    title: str,
    description: str,
    canonical: str,
    version: str,
    breadcrumb_name: str | None,
    breadcrumb_section: tuple[str, str] | None,
    schema_type: str,
) -> str:
    """JSON-LD (TechArticle/CollectionPage + BreadcrumbList) for generated reference pages."""
    ref_root = BASE_URL + REF_PREFIX + "/"
    crumbs = [("Faber", BASE_URL + "/"), ("Language Reference", ref_root)]
    if breadcrumb_section:
        crumbs.append((breadcrumb_section[0], BASE_URL + breadcrumb_section[1]))
    if breadcrumb_name:
        crumbs.append((breadcrumb_name, canonical))
    article: dict = {
        "@type": schema_type,
        "@id": canonical + "#article",
        "headline": title,
        "name": title,
        "description": description,
        "url": canonical,
        "inLanguage": "en",
        "isPartOf": {"@id": ref_root + "#reference"},
        "publisher": {"@id": BASE_URL + "/#organization"},
    }
    if version:
        article["version"] = version
    data = {
        "@context": "https://schema.org",
        "@graph": [
            article,
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": i + 1, "name": n, "item": u}
                    for i, (n, u) in enumerate(crumbs)
                ],
            },
        ],
    }
    return '<script type="application/ld+json">\n' + json.dumps(data, ensure_ascii=False, indent=2) + "\n</script>\n"


def page_shell(
    *,
    title: str,
    description: str,
    canonical_path: str,
    body_html: str,
    version: str,
    brand_sub: str = "Language reference",
    include_math: bool = True,
    extra_scripts: str = "",
    breadcrumb_name: str | None = None,
    breadcrumb_section: tuple[str, str] | None = None,
    schema_type: str = "TechArticle",
) -> str:
    canonical = BASE_URL + canonical_path
    seo_head = reference_seo_head(
        title=title,
        description=description,
        canonical=canonical,
        version=version,
        breadcrumb_name=breadcrumb_name,
        breadcrumb_section=breadcrumb_section,
        schema_type=schema_type,
    )
    math_tags = ("\n" + KATEX_HEAD) if include_math else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{h(title)}</title>
<meta name="description" content="{h(description)}">
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0f141c" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="canonical" href="{h(canonical)}">
<link rel="alternate" type="application/atom+xml" title="Faber Releases &amp; Papers" href="/feed.xml">
<link rel="alternate" type="text/plain" href="/llms.txt" title="LLM index">
<link rel="alternate" type="text/markdown" href="/install.md" title="Agent install guide">
<meta property="og:site_name" content="Faber">
<meta property="og:type" content="website">
<meta property="og:title" content="{h(title)}">
<meta property="og:description" content="{h(description)}">
<meta property="og:url" content="{h(canonical)}">
<meta property="og:image" content="{BASE_URL}/assets/og-card.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Faber — single-source systems and GPU computing">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{BASE_URL}/assets/og-card.png">
<meta name="twitter:title" content="{h(title)}">
<meta name="twitter:description" content="{h(description)}">
{seo_head}<link rel="stylesheet" href="/assets/silicon.css">{math_tags}
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>

<header class="topbar">
  <div class="topbar-in">
    <a class="brand" href="/">
      <span class="brand-mark" aria-hidden="true">↦</span>
      <span>Faber</span>
      <span class="brand-div" aria-hidden="true"></span>
      <span class="brand-sub">{h(brand_sub)}</span>
    </a>
    <div class="nav-wrap">
      <nav class="topnav" aria-label="Primary">
        <a href="/" class="topnav-home" aria-label="Home" title="Home"><svg class="topnav-icon" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2.25 7.25 8 2.5l5.75 4.75"/><path d="M3.75 6.25V13.5h3v-3.5h2.5v3.5h3V6.25"/></svg><span class="topnav-home-label">Home</span></a>
        <a href="/language/">Language</a>
        <a href="/examples/">Examples</a>
        <a href="/domains/">Domains</a>
        <a href="/papers/">Papers</a>
        <a href="{REF_PREFIX}/" aria-current="page">Reference</a>
        <a href="/history/">History</a>
        <a href="/for-agents/">For Agents</a>
        <a href="/start/">Get Started</a>
      </nav>
      <div class="nav-controls">
        <button type="button" class="menu-btn" data-menu-toggle aria-expanded="false" aria-label="Toggle navigation">Menu</button>
        <button type="button" class="theme-btn" data-theme-toggle>Dark</button>
      </div>
    </div>
  </div>
{SUBBAR_HTML}
</header>

<main class="doc ref-doc" id="main">
{body_html}
</main>

<footer class="site-foot">
  <div class="site-foot-in">
    <span>faberlang.org/reference · MIT OR Apache-2.0</span>
    <span>Generated from faber {h(version)}</span>
    <div class="foot-links">
      <a href="/">Home</a>
      <a href="/papers/">Papers</a>
      <a href="{REF_PREFIX}/">Reference</a>
      <a href="/for-agents/">For Agents</a>
      <a href="/start/">Get Started</a>
      <a href="/about/">About</a>
      <a href="/feed.xml">Feed</a>
    </div>
  </div>
</footer>

<script src="/assets/site.js" defer></script>{extra_scripts}
</body>
</html>
"""


def group_entries(entries: list[dict]) -> tuple[list[str], dict[str, dict[str, list[dict]]], list[dict]]:
    """Group entries by kind then category in exact PDF Compendium order; also return flat reading order."""
    by_kind: dict[str, dict[str, list[dict]]] = {}
    for entry in entries:
        by_kind.setdefault(entry["kind"], {}).setdefault(entry["category"], []).append(entry)
    kinds = [k for k in KIND_ORDER if k in by_kind] + sorted(set(by_kind) - set(KIND_ORDER))
    ordered: list[dict] = []
    for kind in kinds:
        for cat in sorted(by_kind[kind]):
            by_kind[kind][cat].sort(key=lambda e: (e["term"].casefold(), e["slug"]))
            ordered.extend(by_kind[kind][cat])
    return kinds, by_kind, ordered


SEARCH_SCRIPT = """
<script>
(function () {
  var input = document.getElementById('ref-search');
  var results = document.getElementById('ref-search-results');
  var status = document.getElementById('ref-search-status');
  if (!input || !results) return;
  var index = null;
  var loading = false;

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];
    });
  }

  function render(q) {
    q = q.trim().toLowerCase();
    if (!q) {
      results.innerHTML = '';
      results.hidden = true;
      if (status) status.textContent = '';
      return;
    }
    if (!index) return;
    var scored = [];
    for (var i = 0; i < index.length; i++) {
      var item = index[i];
      var term = (item.t || '').toLowerCase();
      var aliases = (item.a || []).join(' ').toLowerCase();
      var summary = (item.s || '').toLowerCase();
      var score = 0;
      if (term === q) score = 100;
      else if (term.indexOf(q) === 0) score = 80;
      else if (aliases.indexOf(q) !== -1) score = 65;
      else if (term.indexOf(q) !== -1) score = 50;
      else if (summary.indexOf(q) !== -1) score = 25;
      if (score > 0) scored.push([score, item]);
    }
    scored.sort(function (a, b) {
      return b[0] - a[0] || a[1].t.localeCompare(b[1].t);
    });
    var top = scored.slice(0, 18);
    if (status) status.textContent = scored.length + ' match' + (scored.length === 1 ? '' : 'es');
    if (!top.length) {
      results.innerHTML = '<p class="ref-search-empty">No reference entries matched <code>' + esc(q) + '</code>.</p>';
      results.hidden = false;
      return;
    }
    results.innerHTML = '<ul class="ref-search-list">' + top.map(function (pair) {
      var it = pair[1];
      return '<li><a href="' + esc(it.u) + '"><code class="ref-search-term">' + esc(it.t) + '</code>' +
        '<span class="ref-search-meta">' + esc(it.k) + '</span>' +
        '<span class="ref-search-sum">' + esc(it.s || '') + '</span></a></li>';
    }).join('') + '</ul>';
    results.hidden = false;
  }

  function ensureLoaded(cb) {
    if (index) { cb(); return; }
    if (loading) return;
    loading = true;
    fetch('search-index.json').then(function (r) { return r.json(); }).then(function (data) {
      index = data;
      loading = false;
      cb();
    }).catch(function () { loading = false; });
  }

  input.addEventListener('focus', function () { ensureLoaded(function () { render(input.value); }); });
  input.addEventListener('input', function () { ensureLoaded(function () { render(input.value); }); });
})();
</script>"""


def render_landing_page(
    *,
    version: str,
    locale: str,
    date: str,
    chapters_meta: list[dict],
    kinds: list[str],
    by_kind: dict[str, dict[str, list[dict]]],
    export: dict,
    pdf_filename: str,
) -> str:
    entries = export.get("entries", [])
    redirects = export.get("redirects", [])
    grammar = export.get("grammar", [])
    rewrite_count = sum(1 for r in grammar if r.get("region") == "rewrite")
    lexicon_count = sum(1 for r in grammar if r.get("region") == "lexicon")
    pdf_url = f"{REF_PREFIX}/{pdf_filename}"

    # Part I TOC rows
    part1_items = []
    for num, ch in enumerate(chapters_meta, 1):
        h2s = [(aid, stitle) for lvl, aid, stitle in ch["headings"] if lvl == 2]
        sec_links = "".join(
            f'<li><a href="{REF_PREFIX}/guide/{h(ch["slug"])}/#{h(aid)}">'
            f'<span class="ref-sub-num">{idx:02d}</span><span>{h(stitle)}</span></a></li>'
            for idx, (aid, stitle) in enumerate(h2s, 1)
        )
        sec_row = f'<ol class="ref-toc-sublinks">{sec_links}</ol>' if sec_links else ""
        part1_items.append(
            f'      <li class="ref-toc-chapter">\n'
            f'        <div class="ref-toc-chapter-head">\n'
            f'          <span class="ref-toc-num">Ch {num:02d}</span>\n'
            f'          <a class="ref-toc-title" href="{REF_PREFIX}/guide/{h(ch["slug"])}/">{h(ch["title"])}</a>\n'
            f'        </div>\n'
            f'        <p class="ref-toc-desc">{h(ch["summary"])}</p>\n'
            f'        {sec_row}\n'
            f'      </li>'
        )

    # Part II TOC by Kind -> Category -> Entries
    part2_sections = []
    for kind in kinds:
        k_title = kind_title(kind)
        k_anchor = "kind-" + slugify_heading(kind)
        cat_blocks = []
        for cat in sorted(by_kind[kind]):
            cat_entries = by_kind[kind][cat]
            links = "\n".join(
                f'          <a class="ref-term-pill" href="{REF_PREFIX}/{h(e["slug"])}/" title="{h(e.get("summary", ""))}">'
                f'<code>{h(e["term"])}</code></a>'
                for e in cat_entries
            )
            cat_blocks.append(
                f'      <div class="ref-toc-cat">\n'
                f'        <h4>{h(category_title(cat))} <span class="ref-count">({len(cat_entries)})</span></h4>\n'
                f'        <div class="ref-term-grid">\n{links}\n        </div>\n'
                f'      </div>'
            )
        total_in_kind = sum(len(v) for v in by_kind[kind].values())
        part2_sections.append(
            f'    <div class="ref-toc-kind" id="{k_anchor}">\n'
            f'      <div class="ref-kind-head">\n'
            f'        <h3>{h(k_title)}</h3>\n'
            f'        <span class="ref-kind-count">{total_in_kind} entries</span>\n'
            f'      </div>\n'
            + "\n".join(cat_blocks)
            + "\n    </div>"
        )

    if redirects:
        part2_sections.append(
            f'    <div class="ref-toc-kind" id="kind-legacy">\n'
            f'      <div class="ref-kind-head">\n'
            f'        <h3><a href="{REF_PREFIX}/legacy/">Legacy Spellings</a></h3>\n'
            f'        <span class="ref-kind-count">{len(redirects)} redirects</span>\n'
            f'      </div>\n'
            f'      <div class="ref-toc-legacy-body">\n'
            f'        <p class="ref-toc-desc">Retired spellings and glyphs with direct pointers to their canonical replacements. '
            f'<a href="{REF_PREFIX}/legacy/">Open full legacy redirect table →</a></p>\n'
            f'      </div>\n'
            f'    </div>'
        )

    kind_jump = " ".join(
        f'<a href="#kind-{slugify_heading(k)}">{h(kind_title(k))}</a>' for k in kinds
    )
    if redirects:
        kind_jump += ' <a href="#kind-legacy">Legacy</a>'

    body = f"""\
  <section class="doc-head ref-hero">
    <p class="doc-kicker">Language Reference · faber {h(version)} ({h(locale)}) · Generated {h(date)}</p>
    <h1>The Faber Language Reference.</h1>
    <p class="doc-lede">
      The complete language guide, construct-by-construct specification, and formal EBNF grammar —
      based on <code>faber {h(version)}</code> with site corrections and examples of both valid and rejected programs.
      Read the typeset book as a PDF or browse every chapter, construct, and grammar production inline below.
    </p>
    <div class="ref-pdf-card">
      <div class="ref-pdf-copy">
        <strong>Complete Reference Book (PDF)</strong>
        <span>
          Typeset in Libertinus &amp; JuliaMono · {len(chapters_meta)} guide chapters, {len(entries)} constructs,
          and {len(grammar)} formal grammar productions in a single searchable document.
        </span>
      </div>
      <div class="ref-pdf-actions">
        <a class="btn-primary" href="{h(pdf_url)}">Read PDF</a>
        <a class="btn-secondary" href="{h(pdf_url)}" download="{h(pdf_filename)}">Download PDF</a>
      </div>
    </div>
  </section>

  <section class="sec ref-search-sec" aria-label="Search reference">
    <div class="ref-search-bar">
      <label class="ref-search-label" for="ref-search">Quick jump</label>
      <input id="ref-search" class="ref-search-input" type="search" autocomplete="off"
             placeholder="Filter by keyword, glyph (↦, ⁇, ⇇), alias, or grammar production…">
      <span id="ref-search-status" class="ref-search-status" aria-live="polite"></span>
    </div>
    <div id="ref-search-results" class="ref-search-results" hidden></div>
  </section>

  <section class="sec ref-part" id="part-1">
    <div class="sec-title-row">
      <h2 class="sec-h"><span class="sec-num">Part I</span> Language Guide</h2>
      <span class="sec-meta">{len(chapters_meta)} narrative chapters</span>
    </div>
    <ol class="ref-toc-chapters">
{chr(10).join(part1_items)}
    </ol>
  </section>

  <section class="sec ref-part" id="part-2">
    <div class="sec-title-row">
      <h2 class="sec-h"><span class="sec-num">Part II</span> Construct Reference</h2>
      <span class="sec-meta">{len(entries)} canonical entries</span>
    </div>
    <nav class="ref-kind-jump" aria-label="Construct kinds">{kind_jump}</nav>
    <div class="ref-kind-stack">
{chr(10).join(part2_sections)}
    </div>
  </section>

  <section class="sec ref-part" id="part-3">
    <div class="sec-title-row">
      <h2 class="sec-h"><span class="sec-num">Part III</span> Formal Grammar</h2>
      <span class="sec-meta">{len(grammar)} productions</span>
    </div>
    <div class="ref-grammar-cards">
      <a class="ref-grammar-card" href="{REF_PREFIX}/grammar/#syntactic-productions">
        <strong>Syntactic Productions</strong>
        <span>{rewrite_count} rewrite rules projected into the {h(locale)} reader locale, with hyperlinked non-terminals →</span>
      </a>
      <a class="ref-grammar-card" href="{REF_PREFIX}/grammar/#lexical-tokens">
        <strong>Lexical Tokens</strong>
        <span>{lexicon_count} lexer token definitions referenced by the syntactic rules →</span>
      </a>
    </div>
  </section>"""

    return page_shell(
        title=f"The Faber Language Reference ({version}) — Faber",
        description=(
            f"Complete Faber {version} Language Reference: {len(chapters_meta)} narrative guide chapters, "
            f"{len(entries)} construct reference pages, {len(grammar)} formal grammar productions, and full PDF."
        ),
        canonical_path=f"{REF_PREFIX}/",
        body_html=body,
        version=version,
        include_math=False,
        extra_scripts=SEARCH_SCRIPT,
        schema_type="CollectionPage",
    )


def render_chapter_page(
    *,
    num: int,
    total_chapters: int,
    chapter: dict,
    prev_ch: dict | None,
    next_ch: dict | None,
    version: str,
) -> str:
    h2s = [(aid, stitle) for lvl, aid, stitle in chapter["headings"] if lvl == 2]
    outline = ""
    if h2s:
        links = "".join(
            f'<li><a href="#{h(aid)}"><span class="ref-outline-num">{idx:02d}</span><span>{h(stitle)}</span></a></li>'
            for idx, (aid, stitle) in enumerate(h2s, 1)
        )
        outline = (
            '<nav class="ref-outline" aria-label="On this page">'
            '<div class="ref-outline-head">On this page</div>'
            f'<ol class="ref-outline-list">{links}</ol>'
            "</nav>"
        )

    prev_link = (
        f'<a class="ref-pager-prev" href="{REF_PREFIX}/guide/{h(prev_ch["slug"])}/">← {h(prev_ch["title"])}</a>'
        if prev_ch
        else f'<a class="ref-pager-prev" href="{REF_PREFIX}/">← Reference Contents</a>'
    )
    next_link = (
        f'<a class="ref-pager-next" href="{REF_PREFIX}/guide/{h(next_ch["slug"])}/">{h(next_ch["title"])} →</a>'
        if next_ch
        else f'<a class="ref-pager-next" href="{REF_PREFIX}/#part-2">Part II · Construct Reference →</a>'
    )

    body = f"""\
  <header class="doc-head ref-page-head">
    <nav class="ref-crumbs" aria-label="Breadcrumb">
      <a href="{REF_PREFIX}/">Reference</a>
      <span aria-hidden="true">/</span>
      <a href="{REF_PREFIX}/#part-1">Part I · Language Guide</a>
    </nav>
    <p class="doc-kicker">Chapter {num} of {total_chapters}</p>
    <h1>{h(chapter["title"])}</h1>
  </header>

  {outline}

  <article class="ref-article">
{chapter["html"]}
  </article>

  <nav class="ref-pager" aria-label="Chapter navigation">
    {prev_link}
    <a class="ref-pager-toc" href="{REF_PREFIX}/">Contents</a>
    {next_link}
  </nav>"""

    return page_shell(
        title=f"{chapter['title']} — Faber Language Reference",
        description=chapter["summary"] or f"Chapter {num} of The Faber Language Reference.",
        canonical_path=f"{REF_PREFIX}/guide/{chapter['slug']}/",
        body_html=body,
        version=version,
        include_math=True,
        breadcrumb_name=chapter["title"],
        breadcrumb_section=("Part I · Guide", f"{REF_PREFIX}/#part-1"),
    )


def render_entry_page(
    *,
    entry: dict,
    index: Index,
    prev_entry: dict | None,
    next_entry: dict | None,
    version: str,
) -> str:
    term = entry["term"]
    slug = entry["slug"]
    k_title = kind_title(entry["kind"])
    c_title = category_title(entry["category"])
    k_anchor = "kind-" + slugify_heading(entry["kind"])

    meta_rows = []
    if entry.get("syntax"):
        meta_rows.append(f'<tr><th>Syntax</th><td><code>{h(entry["syntax"])}</code></td></tr>')
    aliases = entry.get("aliases", [])
    if aliases:
        alias_html = ", ".join(f"<code>{h(a)}</code>" for a in aliases)
        meta_rows.append(f"<tr><th>Also</th><td>{alias_html}</td></tr>")
    meta_block = (
        '<div class="table-wrap"><table class="kv-table ref-meta-table"><tbody>\n'
        + "\n".join(meta_rows)
        + "\n</tbody></table></div>"
        if meta_rows
        else ""
    )

    sections = []
    rules = entry.get("grammar_rules", [])
    if rules:
        sections.append(
            '<section class="sec ref-entry-sec">\n'
            '  <h2 class="sec-h">Grammar</h2>\n'
            + grammar_table_html(rules, index.grammar_ids, anchor=False, grammar_prefix=f"{REF_PREFIX}/grammar/")
            + "\n</section>"
        )

    if entry.get("usage_md") or entry.get("explain_latex"):
        explanation = (markdown_to_html(entry["usage_md"]) if entry.get("usage_md")
                       else latex_explain_to_html(entry["explain_latex"]))
        sections.append(
            '<section class="sec ref-entry-sec">\n'
            '  <h2 class="sec-h">Explanation</h2>\n'
            '  <div class="ref-article">\n'
            + explanation
            + "\n  </div>\n</section>"
        )

    if entry.get("body"):
        example_html = example_body_to_html(entry["body"])
        if example_html.strip():
            sections.append(
                '<section class="sec ref-entry-sec">\n'
                '  <h2 class="sec-h">Example</h2>\n'
                + example_html
                + "\n</section>"
            )

    related = entry.get("related", [])
    if related:
        rel_links = []
        for rel in related:
            target = index.resolve(rel)
            if target:
                rel_links.append(
                    f'<a class="ref-term-pill" href="{REF_PREFIX}/{h(target)}/"><code>{h(index.term_by_slug[target])}</code></a>'
                )
            else:
                rel_links.append(f'<span class="ref-term-pill"><code>{h(rel)}</code></span>')
        sections.append(
            '<section class="sec ref-entry-sec">\n'
            '  <h2 class="sec-h">Related</h2>\n'
            '  <div class="ref-term-grid">' + " ".join(rel_links) + "</div>\n"
            "</section>"
        )

    prev_link = (
        f'<a class="ref-pager-prev" href="{REF_PREFIX}/{h(prev_entry["slug"])}/">← <code>{h(prev_entry["term"])}</code></a>'
        if prev_entry
        else f'<a class="ref-pager-prev" href="{REF_PREFIX}/#part-2">← Construct Reference</a>'
    )
    next_link = (
        f'<a class="ref-pager-next" href="{REF_PREFIX}/{h(next_entry["slug"])}/"><code>{h(next_entry["term"])}</code> →</a>'
        if next_entry
        else f'<a class="ref-pager-next" href="{REF_PREFIX}/legacy/">Legacy Spellings →</a>'
    )

    summary_html = f'<p class="doc-lede">{inline_md_to_html(entry["summary"])}</p>' if entry.get("summary") else ""

    body = f"""\
  <header class="doc-head ref-page-head">
    <nav class="ref-crumbs" aria-label="Breadcrumb">
      <a href="{REF_PREFIX}/">Reference</a>
      <span aria-hidden="true">/</span>
      <a href="{REF_PREFIX}/#part-2">Part II · Construct Reference</a>
      <span aria-hidden="true">/</span>
      <a href="{REF_PREFIX}/#{k_anchor}">{h(k_title)}</a>
    </nav>
    <p class="doc-kicker">{h(entry["kind"])} · {h(c_title)}</p>
    <h1><code class="ref-entry-term">{h(term)}</code></h1>
    {summary_html}
    {meta_block}
  </header>

{chr(10).join(sections)}

  <nav class="ref-pager" aria-label="Entry navigation">
    {prev_link}
    <a class="ref-pager-toc" href="{REF_PREFIX}/#{k_anchor}">All {h(k_title)}</a>
    {next_link}
  </nav>"""

    return page_shell(
        title=f"{term} — Faber Language Reference",
        description=expand_reference_description(
            strip_md_inline(entry.get("summary") or f"Faber language reference entry for {term}."),
            f"Reference entry for {term}",
            version,
        ),
        canonical_path=f"{REF_PREFIX}/{slug}/",
        body_html=body,
        version=version,
        include_math=True,
        breadcrumb_name=term,
        breadcrumb_section=(k_title, f"{REF_PREFIX}/#{k_anchor}"),
    )


def render_legacy_page(*, redirects: list[dict], index: Index, version: str) -> str:
    rows = []
    for row in sorted(redirects, key=lambda r: r["term"].casefold()):
        slug = row.get("canonical_slug") or index.resolve(row.get("canonical_term", ""))
        canon_term = row.get("canonical_term", "")
        target_html = (
            f'<a href="{REF_PREFIX}/{h(slug)}/"><code>{h(canon_term)}</code></a>'
            if slug
            else f"<code>{h(canon_term)}</code>"
        )
        rows.append(
            f'      <tr><td><code>{h(row["term"])}</code></td>'
            f"<td>{target_html}</td>"
            f'<td>{inline_md_to_html(row.get("summary", ""))}</td></tr>'
        )
    body = f"""\
  <header class="doc-head ref-page-head">
    <nav class="ref-crumbs" aria-label="Breadcrumb">
      <a href="{REF_PREFIX}/">Reference</a>
      <span aria-hidden="true">/</span>
      <a href="{REF_PREFIX}/#part-2">Part II · Construct Reference</a>
    </nav>
    <p class="doc-kicker">{len(redirects)} retired spellings</p>
    <h1>Legacy Spellings</h1>
    <p class="doc-lede">
      Retired keywords, glyphs, and spellings from earlier Faber versions, paired with their canonical replacements.
    </p>
  </header>

  <section class="sec">
    <div class="table-wrap">
      <table class="booktabs">
        <thead><tr><th>Legacy spelling</th><th>Canonical</th><th>Note</th></tr></thead>
        <tbody>
{chr(10).join(rows)}
        </tbody>
      </table>
    </div>
  </section>

  <nav class="ref-pager" aria-label="Section navigation">
    <a class="ref-pager-prev" href="{REF_PREFIX}/#part-2">← Construct Reference</a>
    <a class="ref-pager-toc" href="{REF_PREFIX}/">Contents</a>
    <a class="ref-pager-next" href="{REF_PREFIX}/grammar/">Part III · Formal Grammar →</a>
  </nav>"""

    return page_shell(
        title="Legacy Spellings — Faber Language Reference",
        description="Retired Faber keywords and glyphs mapped to their canonical replacements.",
        canonical_path=f"{REF_PREFIX}/legacy/",
        body_html=body,
        breadcrumb_name="Legacy Spellings",
        version=version,
        include_math=False,
    )


def render_grammar_page(*, productions: list[dict], locale: str, version: str) -> str:
    ids = {r["id"] for r in productions}
    regions = [("rewrite", "Syntactic Productions"), ("lexicon", "Lexical Tokens")]
    known = {r for r, _ in regions}
    extra = sorted({r.get("region", "") for r in productions} - known)

    sec_blocks = []
    for region, title in regions + [(name, name.title()) for name in extra if name]:
        subset = [r for r in productions if r.get("region") == region]
        if not subset:
            continue
        anchor = slugify_heading(title)
        sec_blocks.append(
            f'  <section class="sec" id="{anchor}">\n'
            f'    <div class="sec-title-row">\n'
            f'      <h2 class="sec-h">{h(title)}</h2>\n'
            f'      <span class="sec-meta">{len(subset)} productions</span>\n'
            f'    </div>\n'
            + grammar_table_html(subset, ids, anchor=True, grammar_prefix="")
            + "\n  </section>"
        )

    body = f"""\
  <header class="doc-head ref-page-head">
    <nav class="ref-crumbs" aria-label="Breadcrumb">
      <a href="{REF_PREFIX}/">Reference</a>
      <span aria-hidden="true">/</span>
      <a href="{REF_PREFIX}/#part-3">Part III · Formal Grammar</a>
    </nav>
    <p class="doc-kicker">Locale {h(locale)} · {len(productions)} productions</p>
    <h1>Grammar Appendix</h1>
    <p class="doc-lede">
      Every production of the Faber reader grammar projected into the <code>{h(locale)}</code> locale.
      Click any non-terminal on a right-hand side to jump to its definition.
    </p>
  </header>

{chr(10).join(sec_blocks)}

  <nav class="ref-pager" aria-label="Section navigation">
    <a class="ref-pager-prev" href="{REF_PREFIX}/legacy/">← Legacy Spellings</a>
    <a class="ref-pager-toc" href="{REF_PREFIX}/">Contents</a>
    <span></span>
  </nav>"""

    return page_shell(
        title="Formal Grammar — Faber Language Reference",
        description=f"Complete EBNF grammar for Faber {version}: {len(productions)} productions covering declarations, statements, expressions, types, and lexical tokens.",
        canonical_path=f"{REF_PREFIX}/grammar/",
        body_html=body,
        version=version,
        include_math=False,
        breadcrumb_name="Formal Grammar",
    )


def render_redirect_stub(target: str) -> str:
    canonical = BASE_URL + target
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>The Faber Language Reference — Faber</title>
<link rel="canonical" href="{h(canonical)}">
<meta http-equiv="refresh" content="0; url={h(target)}">
</head>
<body>
<p>Redirecting to <a href="{h(target)}">{h(target)}</a>…</p>
</body>
</html>
"""


def build_search_index(chapters_meta: list[dict], export: dict) -> list[dict]:
    items: list[dict] = []
    for num, ch in enumerate(chapters_meta, 1):
        items.append({
            "t": ch["title"],
            "k": f"guide · ch {num}",
            "s": ch["summary"],
            "u": f"{REF_PREFIX}/guide/{ch['slug']}/",
            "a": [stitle for _, _, stitle in ch["headings"]],
        })
    for e in export.get("entries", []):
        items.append({
            "t": e["term"],
            "k": f'{e["kind"]} · {e["category"]}',
            "s": strip_md_inline(e.get("summary", "")),
            "u": f"{REF_PREFIX}/{e['slug']}/",
            "a": e.get("aliases", []),
        })
    for r in export.get("redirects", []):
        slug = r.get("canonical_slug")
        if slug:
            items.append({
                "t": r["term"],
                "k": f'legacy → {r.get("canonical_term", "")}',
                "s": strip_md_inline(r.get("summary", "")),
                "u": f"{REF_PREFIX}/{slug}/",
                "a": [],
            })
    for g in export.get("grammar", []):
        items.append({
            "t": g["id"],
            "k": f'grammar · {g.get("region", "")}',
            "s": g.get("rhs", "") or "lexical token",
            "u": f'{REF_PREFIX}/grammar/#{g["id"]}',
            "a": [],
        })
    return items


def update_sitemap(sitemap_path: Path, urls: list[str]) -> None:
    ns = "http://www.sitemaps.org/schemas/sitemap/0.9"
    ET.register_namespace("", ns)
    tree = ET.parse(sitemap_path)
    root = tree.getroot()
    existing = {el.text.strip() for el in root.findall(f"{{{ns}}}url/{{{ns}}}loc") if el.text}
    for url in urls:
        if url in existing:
            continue
        url_el = ET.SubElement(root, f"{{{ns}}}url")
        loc_el = ET.SubElement(url_el, f"{{{ns}}}loc")
        loc_el.text = url
        existing.add(url)
    ET.indent(tree, space="  ")
    tree.write(sitemap_path, encoding="utf-8", xml_declaration=True)
    # Keep trailing newline.
    text = sitemap_path.read_text(encoding="utf-8")
    if not text.endswith("\n"):
        sitemap_path.write_text(text + "\n", encoding="utf-8")


def write_page(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def generate_site(
    *,
    out_dir: Path,
    version: str,
    date: str,
    chapters_raw: list[tuple[str, str, str]],
    export: dict,
    pdf_filename: str = PDF_FILENAME,
    sitemap_path: Path | None = None,
    highlighter: object | None = None,
) -> list[str]:
    """Generate the entire `/reference/` tree into `out_dir` and return all generated canonical URLs."""
    global _ACTIVE_HIGHLIGHTER
    prev_highlighter = _ACTIVE_HIGHLIGHTER
    _ACTIVE_HIGHLIGHTER = highlighter
    try:
        return _generate_site_impl(
            out_dir=out_dir,
            version=version,
            date=date,
            chapters_raw=chapters_raw,
            export=export,
            pdf_filename=pdf_filename,
            sitemap_path=sitemap_path,
        )
    finally:
        _ACTIVE_HIGHLIGHTER = prev_highlighter


def _generate_site_impl(
    *,
    out_dir: Path,
    version: str,
    date: str,
    chapters_raw: list[tuple[str, str, str]],
    export: dict,
    pdf_filename: str = PDF_FILENAME,
    sitemap_path: Path | None = None,
) -> list[str]:
    locale = export.get("locale", "en")
    ref_root = out_dir / "reference"
    current = ref_root / "current"
    if current.exists():
        shutil.rmtree(current)
    current.mkdir(parents=True, exist_ok=True)

    # /reference/ -> /reference/current/
    write_page(ref_root / "index.html", render_redirect_stub(f"{REF_PREFIX}/"))

    # Part I chapters
    chapters_meta: list[dict] = []
    for slug, fallback_title, md in chapters_raw:
        title, summary = extract_chapter_meta(md, fallback_title)
        headings: list[tuple[int, str, str]] = []
        body_html = markdown_to_html(md, headings=headings, seen_ids={}, strip_h1=True)
        chapters_meta.append({
            "slug": slug,
            "title": title,
            "summary": summary,
            "headings": headings,
            "html": body_html,
        })

    entries = export.get("entries", [])
    redirects = export.get("redirects", [])
    grammar = export.get("grammar", [])
    kinds, by_kind, ordered_entries = group_entries(entries)
    index = Index(export)

    urls: list[str] = [f"{BASE_URL}{REF_PREFIX}/"]

    # Landing page
    write_page(
        current / "index.html",
        render_landing_page(
            version=version,
            locale=locale,
            date=date,
            chapters_meta=chapters_meta,
            kinds=kinds,
            by_kind=by_kind,
            export=export,
            pdf_filename=pdf_filename,
        ),
    )

    # Part I chapter pages
    for idx, ch in enumerate(chapters_meta):
        prev_ch = chapters_meta[idx - 1] if idx > 0 else None
        next_ch = chapters_meta[idx + 1] if idx + 1 < len(chapters_meta) else None
        write_page(
            current / "guide" / ch["slug"] / "index.html",
            render_chapter_page(
                num=idx + 1,
                total_chapters=len(chapters_meta),
                chapter=ch,
                prev_ch=prev_ch,
                next_ch=next_ch,
                version=version,
            ),
        )
        urls.append(f"{BASE_URL}{REF_PREFIX}/guide/{ch['slug']}/")

    # Part II entry pages
    for idx, entry in enumerate(ordered_entries):
        prev_e = ordered_entries[idx - 1] if idx > 0 else None
        next_e = ordered_entries[idx + 1] if idx + 1 < len(ordered_entries) else None
        write_page(
            current / entry["slug"] / "index.html",
            render_entry_page(entry=entry, index=index, prev_entry=prev_e, next_entry=next_e, version=version),
        )
        urls.append(f"{BASE_URL}{REF_PREFIX}/{entry['slug']}/")

    # Legacy redirects page
    if redirects:
        write_page(
            current / "legacy" / "index.html",
            render_legacy_page(redirects=redirects, index=index, version=version),
        )
        urls.append(f"{BASE_URL}{REF_PREFIX}/legacy/")

    # Part III grammar appendix
    write_page(
        current / "grammar" / "index.html",
        render_grammar_page(productions=grammar, locale=locale, version=version),
    )
    urls.append(f"{BASE_URL}{REF_PREFIX}/grammar/")

    # Search index
    search_items = build_search_index(chapters_meta, export)
    write_page(current / "search-index.json", json.dumps(search_items, ensure_ascii=False, separators=(",", ":")))

    if sitemap_path is not None and sitemap_path.is_file():
        update_sitemap(sitemap_path, urls)

    return urls


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build the static HTML Faber Language Reference tree.")
    parser.add_argument("--faber", required=True, help="path to the faber binary")
    parser.add_argument("--out", required=True, help="site root directory to write /reference/ under")
    parser.add_argument("--pdf-name", default=PDF_FILENAME, help="PDF filename linked from the hero")
    parser.add_argument("--sitemap", default=None, help="optional sitemap.xml path to append generated URLs into")
    args = parser.parse_args(argv)

    from reference_edits import apply_reference_edits, edit_chapter

    version = parse_version(run_faber(args.faber, "--version"))
    export = json.loads(run_faber(args.faber, "explain", "--export"))
    apply_reference_edits(export)
    chapters_raw = [
        (slug, fallback_title, edit_chapter(version, skill, filename, read_chapter(args.faber, skill, filename)))
        for skill, filename, slug, fallback_title in CHAPTER_SPECS
    ]

    highlighter_ctx = nullcontext(None)
    hl_mod = _load_highlight_faber()
    if hl_mod is not None:
        try:
            hl = hl_mod.FaberLspHighlighter(args.faber)
            hl.start()
            highlighter_ctx = hl
        except (OSError, RuntimeError) as exc:
            print(f"note: faber lsp highlighting unavailable ({exc}); falling back to plain code blocks", file=sys.stderr)

    with highlighter_ctx as highlighter:
        urls = generate_site(
            out_dir=Path(args.out),
            version=version,
            date=generation_date(),
            chapters_raw=chapters_raw,
            export=export,
            pdf_filename=args.pdf_name,
            sitemap_path=Path(args.sitemap) if args.sitemap else None,
            highlighter=highlighter,
        )
    print(
        f"wrote {len(urls)} reference pages under {Path(args.out) / 'reference' / 'current'} "
        f"(Faber {version}, {len(export.get('entries', []))} entries, {len(export.get('grammar', []))} productions)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
