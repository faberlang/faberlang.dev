#!/usr/bin/env python3
"""Standardized format + `faber lsp` semantic-highlighting pipeline for `.fab` site snippets.

Zero external dependencies (stdlib Python 3.11+).

Usage:
  python3 scripts/highlight-faber.py path/to/file.fab                    # highlight one .fab file
  python3 scripts/highlight-faber.py --format path/to/file.fab           # format (preserve) + highlight
  python3 scripts/highlight-faber.py --rehighlight-examples              # highlight all /examples/ pages
  python3 scripts/highlight-faber.py --rehighlight-site                  # highlight all site .fab blocks
  python3 scripts/highlight-faber.py --rehighlight-site --format         # format + highlight site-wide
  python3 scripts/highlight-faber.py --rehighlight-site --format --check # verify zero format/highlight drift

Pipeline per `.fab` block:
  1. Optional `--format` pass: runs `faber format` (default `preserve` style, optional
     `--width N`, optional `--library-home DIR`) to normalize indentation and vertical
     rhythm while keeping authored syntax intact. Blocks carrying `data-faber-format="skip"`
     (deliberate surface-syntax demos or incomplete fragments) or `data-faber-verify="external"`
     without `--library-home` skip formatting while still being highlighted.
  2. Highlight pass: spawns one `faber lsp` subprocess over stdio (LSP 3.17 JSON-RPC) and
     queries `textDocument/semanticTokens/full` for compiler-exact multi-locale highlighting
     across all 14 reader locales and multi-section `.fab` files (`+++ toml`, `+++ faber`,
     `+++ faber test`, `+++ sexp`, plus lightweight `+++ lean` highlighting).
"""

from __future__ import annotations

import argparse
import html
import importlib.util
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "scripts"
SITE_DIR = REPO_ROOT / "site"
EXAMPLES_DIR = SITE_DIR / "examples"
DEFAULT_FABER = "faber"
HOME_FABER = Path.home() / ".faber" / "bin" / "faber"
FORMAT_TIMEOUT_S = 60

# Map `faber lsp` semantic token legend types to `site/assets/silicon.css` classes.
# Semantic roles intentionally left unmapped (variables, parameters, fields, functions,
# methods, namespaces) render in default ink to preserve restrained Silicon contrast.
LSP_TYPE_TO_CSS: dict[str, str] = {
    "keyword": "tok-kw",
    "macro": "tok-kw",
    "decorator": "tok-kw",
    "type": "tok-ty",
    "class": "tok-ty",
    "enum": "tok-ty",
    "interface": "tok-ty",
    "typeParameter": "tok-ty",
    "enumMember": "tok-ty",
    "operator": "tok-op",
    "string": "tok-str",
    "number": "tok-num",
    "comment": "tok-cm",
}

LEAN_TOKEN_RE = re.compile(r"\b(def|theorem|by|unfold|omega|example|lemma|Int)\b")
LEAN_KEYWORDS = frozenset({"def", "theorem", "by", "unfold", "omega", "example", "lemma"})
RTL_CHAR_RE = re.compile(r"[\u0590-\u05FF\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF]")
RTL_WORD_RE = re.compile(r"[\w\u0590-\u05FF\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF]+", re.U)
PROSE_SECTIONS = frozenset({"latex", "license", "text"})

PRE_CODE_RE = re.compile(
    r"(<pre\b[^>]*>\s*<code\b[^>]*>)(.*?)(</code>\s*</pre>)",
    re.S,
)
TAG_RE = re.compile(r"<[^>]+>")
DATA_VERIFY_RE = re.compile(r'\bdata-faber-verify="([^"]*)"')
DATA_LANG_RE = re.compile(r'\bdata-faber-lang="([^"]*)"')
DATA_FORMAT_RE = re.compile(r'\bdata-faber-format="([^"]*)"')
FAB_NAME_RE = re.compile(r"\b([A-Za-z0-9_.-]+\.fab)\b")

SITE_SKIP_PREFIXES: tuple[str, ...] = (
    "i18n/",
    "examples/en/",
    "compute/",
    "reference/current/",
)


def load_sync_i18n():
    """Import scripts/sync-i18n.py for the canonical LOCALES registry."""
    mod = sys.modules.get("sync_i18n")
    if mod is not None:
        return mod
    spec = importlib.util.spec_from_file_location("sync_i18n", SCRIPTS_DIR / "sync-i18n.py")
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {SCRIPTS_DIR / 'sync-i18n.py'}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["sync_i18n"] = mod
    spec.loader.exec_module(mod)
    return mod


def resolve_faber(explicit: str | None) -> str:
    if explicit:
        if Path(explicit).is_file() or shutil.which(explicit):
            return explicit
        raise FileNotFoundError(f"faber binary not found: {explicit}")
    on_path = shutil.which(DEFAULT_FABER)
    if on_path:
        return on_path
    if HOME_FABER.is_file():
        return str(HOME_FABER)
    raise FileNotFoundError("faber binary not found on PATH or at ~/.faber/bin/faber; pass --faber <path>")


def format_faber_source(
    faber: str,
    source: str,
    *,
    name: str = "snippet.fab",
    width: int | None = None,
    library_home: str | None = None,
) -> str:
    """Format one complete `.fab` source unit with `faber format` (default `preserve` style)."""
    safe_name = re.sub(r"[^A-Za-z0-9_.-]", "_", name)
    if not safe_name.endswith(".fab"):
        safe_name += ".fab"
    with tempfile.TemporaryDirectory(prefix="faber-format-") as tmp:
        path = Path(tmp) / safe_name
        path.write_text(source.rstrip("\n") + "\n", encoding="utf-8")
        cmd: list[str] = [faber, "format", "--stdout"]
        if width is not None:
            cmd.extend(["--width", str(width)])
        if library_home:
            cmd.extend(["--library-home", library_home])
        cmd.append(str(path))
        try:
            proc = subprocess.run(
                cmd, capture_output=True, text=True, errors="replace", timeout=FORMAT_TIMEOUT_S
            )
        except subprocess.TimeoutExpired as exc:
            raise RuntimeError(f"`faber format` timed out on {name}") from exc
        if proc.returncode != 0:
            detail = (proc.stderr or proc.stdout).replace(str(path), name).strip()
            raise RuntimeError(f"`faber format` failed on {name} (exit {proc.returncode}):\n{detail}")
        return proc.stdout.rstrip("\n")


def utf16_to_char_offsets(line: str) -> list[int]:
    """Build a UTF-16 code-unit offset -> Python str index lookup table for one line."""
    mapping: list[int] = []
    for idx, ch in enumerate(line):
        mapping.append(idx)
        if ord(ch) > 0xFFFF:
            mapping.append(idx)
    mapping.append(len(line))
    return mapping


def _escape_code_gap(gap: str, *, isolate_rtl: bool) -> str:
    """Escape an untokenized gap, isolating any RTL identifier words in `tok-id` spans."""
    if not isolate_rtl or not RTL_CHAR_RE.search(gap):
        return html.escape(gap, quote=False)
    out: list[str] = []
    pos = 0
    for match in RTL_WORD_RE.finditer(gap):
        word = match.group(0)
        if not RTL_CHAR_RE.search(word):
            continue
        if match.start() > pos:
            out.append(html.escape(gap[pos:match.start()], quote=False))
        out.append(f'<span class="tok-id">{html.escape(word, quote=False)}</span>')
        pos = match.end()
    if pos < len(gap):
        out.append(html.escape(gap[pos:], quote=False))
    return "".join(out)


def render_semantic_tokens(
    source: str,
    data: list[int],
    token_types: list[str],
) -> str:
    """Render `.fab` source into `silicon.css` HTML spans from LSP semantic token data."""
    lines = source.rstrip("\n").splitlines()
    if not lines:
        return ""

    has_rtl = bool(RTL_CHAR_RE.search(source))

    # Decode LSP delta-encoded 5-tuples into per-line (start_u16, end_u16, css_class) spans.
    # Uncolored semantic tokens (identifiers, parameters, properties, functions, namespaces)
    # are kept as `None` when the document contains RTL script so RTL tokens get `tok-id`
    # BiDi isolation without altering LTR pages.
    per_line: list[list[tuple[int, int, str | None]]] = [[] for _ in lines]
    line_idx = 0
    col_u16 = 0
    for i in range(0, len(data) - (len(data) % 5), 5):
        delta_line, delta_col, length, type_idx, _modifiers = data[i : i + 5]
        line_idx += delta_line
        col_u16 = (col_u16 + delta_col) if delta_line == 0 else delta_col
        if line_idx < 0 or line_idx >= len(lines) or length <= 0:
            continue
        if type_idx < 0 or type_idx >= len(token_types):
            continue
        css = LSP_TYPE_TO_CSS.get(token_types[type_idx])
        if css or has_rtl:
            per_line[line_idx].append((col_u16, col_u16 + length, css))

    section = "faber"
    rendered: list[str] = []
    for idx, line in enumerate(lines):
        if line.startswith("+++ "):
            header = line[4:].strip().split()
            section = header[0] if header else "faber"

        isolate_rtl = has_rtl and section not in PROSE_SECTIONS and not line.startswith("+++ ")
        spans = per_line[idx]
        u16_map = utf16_to_char_offsets(line)
        max_u16 = len(u16_map) - 1
        char_spans: list[tuple[int, int, str]] = []
        for start_u16, end_u16, css in spans:
            s_u16 = max(0, min(start_u16, max_u16))
            e_u16 = max(s_u16, min(end_u16, max_u16))
            s_ch, e_ch = u16_map[s_u16], u16_map[e_u16]
            if e_ch <= s_ch:
                continue
            if css is not None:
                char_spans.append((s_ch, e_ch, css))
            elif isolate_rtl and RTL_CHAR_RE.search(line[s_ch:e_ch]):
                char_spans.append((s_ch, e_ch, "tok-id"))
        if section == "lean" and not line.startswith("+++ "):
            for match in LEAN_TOKEN_RE.finditer(line):
                start, end = match.span()
                if any(start < lsp_end and lsp_start < end for lsp_start, lsp_end, _ in char_spans):
                    continue
                css = "tok-kw" if match.group(0) in LEAN_KEYWORDS else "tok-ty"
                char_spans.append((start, end, css))
        char_spans.sort(key=lambda item: (item[0], item[1]))

        parts: list[str] = []
        cursor = 0
        for s_ch, e_ch, css in char_spans:
            if s_ch < cursor:
                continue
            if s_ch > cursor:
                parts.append(_escape_code_gap(line[cursor:s_ch], isolate_rtl=isolate_rtl))
            parts.append(f'<span class="{css}">{html.escape(line[s_ch:e_ch], quote=False)}</span>')
            cursor = e_ch
        if cursor < len(line):
            parts.append(_escape_code_gap(line[cursor:], isolate_rtl=isolate_rtl))
        rendered.append("".join(parts))

    return "\n".join(rendered)


class FaberLspHighlighter:
    """Reusable stdio JSON-RPC client for `faber lsp` semantic token highlighting."""

    def __init__(self, faber: str) -> None:
        self._faber = faber
        self._proc: subprocess.Popen[bytes] | None = None
        self._next_id = 1
        self._doc_seq = 0
        self._token_types: list[str] = []

    def __enter__(self) -> FaberLspHighlighter:
        self.start()
        return self

    def __exit__(self, *_exc: object) -> None:
        self.close()

    def start(self) -> None:
        if self._proc is not None:
            return
        self._proc = subprocess.Popen(
            [self._faber, "lsp"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        init = self._request(
            "initialize",
            {"processId": None, "rootUri": None, "capabilities": {}},
        )
        provider = init.get("result", {}).get("capabilities", {}).get("semanticTokensProvider", {})
        legend = provider.get("legend", {})
        self._token_types = list(legend.get("tokenTypes", []))
        if not self._token_types:
            raise RuntimeError("`faber lsp` did not advertise semanticTokensProvider.legend.tokenTypes")
        self._notify("initialized", {})

    def close(self) -> None:
        if self._proc is None:
            return
        proc = self._proc
        self._proc = None
        try:
            if proc.poll() is None:
                try:
                    self._request("shutdown", None, proc=proc)
                    self._notify("exit", None, proc=proc)
                except (OSError, RuntimeError):
                    pass
                try:
                    proc.wait(timeout=3)
                except subprocess.TimeoutExpired:
                    proc.kill()
                    proc.wait(timeout=2)
        finally:
            for stream in (proc.stdin, proc.stdout, proc.stderr):
                if stream is not None:
                    try:
                        stream.close()
                    except OSError:
                        pass

    def _send(self, payload: dict[str, object], *, proc: subprocess.Popen[bytes] | None = None) -> None:
        target = proc or self._proc
        assert target is not None and target.stdin is not None
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        header = f"Content-Length: {len(body)}\r\n\r\n".encode("ascii")
        target.stdin.write(header + body)
        target.stdin.flush()

    def _recv(self, *, proc: subprocess.Popen[bytes] | None = None) -> dict[str, object]:
        target = proc or self._proc
        assert target is not None and target.stdout is not None
        headers: dict[str, str] = {}
        while True:
            raw = target.stdout.readline()
            if not raw:
                stderr = ""
                if target.stderr is not None:
                    stderr = target.stderr.read().decode("utf-8", errors="replace").strip()
                raise RuntimeError(f"`faber lsp` closed stdout unexpectedly{': ' + stderr if stderr else ''}")
            if raw in (b"\r\n", b"\n"):
                break
            if b":" in raw:
                key, value = raw.decode("ascii", errors="replace").split(":", 1)
                headers[key.strip().lower()] = value.strip()
        length = int(headers["content-length"])
        body = target.stdout.read(length)
        if len(body) != length:
            raise RuntimeError(f"`faber lsp` truncated message ({len(body)}/{length} bytes)")
        return json.loads(body.decode("utf-8"))

    def _notify(
        self,
        method: str,
        params: object,
        *,
        proc: subprocess.Popen[bytes] | None = None,
    ) -> None:
        self._send({"jsonrpc": "2.0", "method": method, "params": params}, proc=proc)

    def _request(
        self,
        method: str,
        params: object,
        *,
        proc: subprocess.Popen[bytes] | None = None,
    ) -> dict[str, object]:
        req_id = self._next_id
        self._next_id += 1
        self._send({"jsonrpc": "2.0", "id": req_id, "method": method, "params": params}, proc=proc)
        while True:
            msg = self._recv(proc=proc)
            if msg.get("id") == req_id:
                if "error" in msg and msg["error"] is not None:
                    raise RuntimeError(f"`faber lsp` error on {method}: {msg['error']}")
                return msg

    def highlight(self, source: str, *, name: str = "snippet.fab") -> str:
        """Highlight one `.fab` document and return inner HTML spans for `<code>...</code>`."""
        if self._proc is None:
            self.start()
        self._doc_seq += 1
        safe_name = re.sub(r"[^A-Za-z0-9_.-]", "_", name)
        if not safe_name.endswith(".fab"):
            safe_name += ".fab"
        uri = f"file:///faber-highlight-{self._doc_seq}/{safe_name}"
        self._notify(
            "textDocument/didOpen",
            {
                "textDocument": {
                    "uri": uri,
                    "languageId": "faber",
                    "version": 1,
                    "text": source,
                }
            },
        )
        try:
            resp = self._request("textDocument/semanticTokens/full", {"textDocument": {"uri": uri}})
            result = resp.get("result") or {}
            data = list(result.get("data", []))
            return render_semantic_tokens(source, data, self._token_types)
        finally:
            self._notify("textDocument/didClose", {"textDocument": {"uri": uri}})


def _strip_tags(markup: str) -> str:
    return html.unescape(TAG_RE.sub("", markup))


def _is_faber_block(open_tags: str, context: str, source: str) -> tuple[bool, str, str | None, str | None]:
    """Identify whether a `<pre><code>` block is Faber code.

    Returns `(is_faber, filename, verify_mode, format_mode)`.
    """
    lang_match = DATA_LANG_RE.search(open_tags)
    verify_match = DATA_VERIFY_RE.search(open_tags)
    format_match = DATA_FORMAT_RE.search(open_tags)
    title = FAB_NAME_RE.search(context)

    verify_mode = verify_match.group(1) if verify_match else None
    format_mode = format_match.group(1) if format_match else None

    if lang_match is not None:
        is_fab = lang_match.group(1) in ("fab", "faber")
    elif verify_mode is not None:
        is_fab = True
    elif title is not None and not source.lstrip().startswith("$ "):
        is_fab = True
    else:
        is_fab = False

    name = title.group(1) if title else "snippet.fab"
    return is_fab, name, verify_mode, format_mode


def rehighlight_html(
    page_html: str,
    highlighter: FaberLspHighlighter,
    *,
    faber: str | None = None,
    format_code: bool = False,
    width: int | None = None,
    library_home: str | None = None,
) -> tuple[str, int, int]:
    """Format (optional) and re-highlight every `.fab` block in an HTML page.

    Returns `(updated_html, highlighted_block_count, formatted_block_count)`.
    """
    out: list[str] = []
    cursor = 0
    prev_end = 0
    highlighted_count = 0
    formatted_count = 0
    for match in PRE_CODE_RE.finditer(page_html):
        open_tags, inner, close_tags = match.group(1), match.group(2), match.group(3)
        head_start = page_html.rfind('class="code-block"', 0, match.start())
        in_code_block = head_start > prev_end
        context = _strip_tags(page_html[head_start:match.start()]) if in_code_block else ""
        prev_end = match.end()

        source = _strip_tags(inner)
        is_fab, name, verify_mode, format_mode = _is_faber_block(open_tags, context, source)
        if not is_fab:
            continue

        if format_code and faber is not None:
            skip_format = (format_mode == "skip") or (
                verify_mode == "external" and not library_home
            )
            if not skip_format:
                source = format_faber_source(
                    faber, source, name=name, width=width, library_home=library_home
                )
                formatted_count += 1

        highlighted = highlighter.highlight(source, name=name)
        out.append(page_html[cursor:match.start()])
        out.append(open_tags + highlighted + close_tags)
        cursor = match.end()
        highlighted_count += 1

    out.append(page_html[cursor:])
    return "".join(out), highlighted_count, formatted_count


def discover_example_pages(examples_dir: Path = EXAMPLES_DIR) -> list[Path]:
    sync_i18n = load_sync_i18n()
    live = sync_i18n.discover_live_locales(examples_dir)
    return [
        sync_i18n.locale_page_path(examples_dir, loc.code)
        for loc in sync_i18n.LOCALES
        if loc.code in live
    ]


def discover_site_pages(site_dir: Path = SITE_DIR) -> list[Path]:
    """Return every static HTML page under `site/` that contains at least one `.fab` block."""
    pages: list[Path] = []
    for path in sorted(site_dir.rglob("*.html")):
        rel = path.relative_to(site_dir).as_posix()
        if any(rel.startswith(prefix) for prefix in SITE_SKIP_PREFIXES):
            continue
        text = path.read_text(encoding="utf-8")
        prev_end = 0
        for match in PRE_CODE_RE.finditer(text):
            open_tags, inner = match.group(1), match.group(2)
            head_start = text.rfind('class="code-block"', 0, match.start())
            in_code_block = head_start > prev_end
            context = _strip_tags(text[head_start:match.start()]) if in_code_block else ""
            prev_end = match.end()
            is_fab, _, _, _ = _is_faber_block(open_tags, context, _strip_tags(inner))
            if is_fab:
                pages.append(path)
                break
    return pages


def main(
    argv: list[str] | None = None,
    *,
    examples_dir: Path = EXAMPLES_DIR,
    site_dir: Path = SITE_DIR,
) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__.split("\n\n", 1)[0],
        epilog="Runs optional `faber format` (preserve style) + `faber lsp` semantic highlighting.",
    )
    parser.add_argument(
        "source",
        nargs="?",
        help="path to a `.fab` file (or `-` for stdin) when highlighting a single snippet",
    )
    parser.add_argument(
        "--faber", default=None, help="faber binary path (default: faber on PATH, else ~/.faber/bin/faber)"
    )
    parser.add_argument(
        "--rehighlight",
        nargs="+",
        type=Path,
        metavar="HTML",
        help="re-highlight all `.fab` code blocks in these HTML page(s)",
    )
    parser.add_argument(
        "--rehighlight-examples",
        action="store_true",
        help="re-highlight all live `/examples/` locale pages in place",
    )
    parser.add_argument(
        "--rehighlight-site",
        action="store_true",
        help="re-highlight all static site pages with `.fab` blocks (`/examples/`, `/domains/`, `/language/`, `/start/`)",
    )
    parser.add_argument(
        "--format",
        action="store_true",
        help="run `faber format` (default `preserve` style) before highlighting (skips `data-faber-format=\"skip\"`)",
    )
    parser.add_argument(
        "--width",
        type=int,
        default=None,
        metavar="N",
        help="optional display-column wrap width passed to `faber format` when `--format` is enabled",
    )
    parser.add_argument(
        "--library-home",
        default=None,
        metavar="DIR",
        help="optional provider directory passed to `faber format` for `data-faber-verify=\"external\"` blocks",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="with --rehighlight*/--rehighlight-site, exit 1 if any page differs without modifying files",
    )
    args = parser.parse_args(argv)

    rehighlight_targets: list[Path] = []
    if args.rehighlight_site:
        rehighlight_targets.extend(discover_site_pages(site_dir))
    elif args.rehighlight_examples:
        rehighlight_targets.extend(discover_example_pages(examples_dir))
    if args.rehighlight:
        for p in args.rehighlight:
            if p not in rehighlight_targets:
                rehighlight_targets.append(p)

    if not rehighlight_targets and not args.source:
        parser.error("provide a `.fab` file (or `-`), --rehighlight, --rehighlight-examples, or --rehighlight-site")

    try:
        faber = resolve_faber(args.faber)
    except FileNotFoundError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    try:
        with FaberLspHighlighter(faber) as highlighter:
            if rehighlight_targets:
                changed: list[Path] = []
                total_blocks = 0
                total_formatted = 0
                for page_path in rehighlight_targets:
                    original = page_path.read_text(encoding="utf-8")
                    updated, blocks, formatted = rehighlight_html(
                        original,
                        highlighter,
                        faber=faber,
                        format_code=args.format,
                        width=args.width,
                        library_home=args.library_home,
                    )
                    total_blocks += blocks
                    total_formatted += formatted
                    if updated != original:
                        changed.append(page_path)
                        if not args.check:
                            page_path.write_text(updated, encoding="utf-8")
                fmt_note = f" ({total_formatted} formatted)" if args.format else ""
                if args.check:
                    if changed:
                        for p in changed:
                            print(
                                f"ERROR: {p}: `.fab` block formatting/highlighting out of sync",
                                file=sys.stderr,
                            )
                        return 1
                    print(
                        f"OK: {len(rehighlight_targets)} page(s), {total_blocks} `.fab` block(s){fmt_note} "
                        "match the Faber snippet pipeline."
                    )
                    return 0
                print(
                    f"Processed {total_blocks} `.fab` block(s){fmt_note} across {len(rehighlight_targets)} page(s) "
                    f"({len(changed)} file(s) updated)."
                )
                return 0

            if args.source == "-":
                src = sys.stdin.read()
                name = "stdin.fab"
            else:
                path = Path(args.source)
                src = path.read_text(encoding="utf-8")
                name = path.name
            if args.format:
                src = format_faber_source(
                    faber, src, name=name, width=args.width, library_home=args.library_home
                )
            print(f'<pre class="code-pre"><code>{highlighter.highlight(src, name=name)}</code></pre>')
            return 0
    except (OSError, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
