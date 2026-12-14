#!/usr/bin/env python3
"""Highlight `.fab` source using the compiler's built-in `faber lsp` semantic tokens.

Zero external dependencies (stdlib Python 3.11+).

Usage:
  python3 scripts/highlight-faber.py path/to/file.fab           # print highlighted <pre><code> HTML
  python3 scripts/highlight-faber.py - < snippet.fab            # read from stdin
  python3 scripts/highlight-faber.py --rehighlight-examples     # re-highlight all /examples/ pages in place
  python3 scripts/highlight-faber.py --rehighlight site/examples/zh-Hans/index.html
  python3 scripts/highlight-faber.py --rehighlight-examples --check

Starts one `faber lsp` subprocess over stdio (LSP 3.17 JSON-RPC with Content-Length
framing) and queries `textDocument/semanticTokens/full` for each `.fab` document.
This uses the compiler's live locale-aware lexer and HIR semantic layer across all
bundled reader locales (`en`, `ar`, `de`, `es`, `fr`, `he`, `hi`, `la`, `pt-BR`,
`ru`, `th-TH`, `vi`, `zh-Hans`, `zh-Hant`) and multi-section `.fab` files (`+++ toml`,
`+++ faber`, `+++ faber test`, `+++ sexp`).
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
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "scripts"
EXAMPLES_DIR = REPO_ROOT / "site" / "examples"
DEFAULT_FABER = "faber"
HOME_FABER = Path.home() / ".faber" / "bin" / "faber"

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

PRE_CODE_RE = re.compile(
    r"(<pre\b[^>]*>\s*<code\b[^>]*>)(.*?)(</code>\s*</pre>)",
    re.S,
)
TAG_RE = re.compile(r"<[^>]+>")
DATA_VERIFY_RE = re.compile(r'\bdata-faber-verify="([^"]*)"')
FAB_NAME_RE = re.compile(r"\b([A-Za-z0-9_.-]+\.fab)\b")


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


def utf16_to_char_offsets(line: str) -> list[int]:
    """Build a UTF-16 code-unit offset -> Python str index lookup table for one line."""
    mapping: list[int] = []
    for idx, ch in enumerate(line):
        mapping.append(idx)
        if ord(ch) > 0xFFFF:
            mapping.append(idx)
    mapping.append(len(line))
    return mapping


def _highlight_lean_line(line: str) -> str:
    out: list[str] = []
    pos = 0
    for match in LEAN_TOKEN_RE.finditer(line):
        if match.start() > pos:
            out.append(html.escape(line[pos:match.start()], quote=False))
        word = match.group(0)
        css = "tok-kw" if word in LEAN_KEYWORDS else "tok-ty"
        out.append(f'<span class="{css}">{html.escape(word, quote=False)}</span>')
        pos = match.end()
    if pos < len(line):
        out.append(html.escape(line[pos:], quote=False))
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

    # Decode LSP delta-encoded 5-tuples into per-line (start_u16, end_u16, css_class) spans.
    per_line: list[list[tuple[int, int, str]]] = [[] for _ in lines]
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
        if css:
            per_line[line_idx].append((col_u16, col_u16 + length, css))

    section = "faber"
    rendered: list[str] = []
    for idx, line in enumerate(lines):
        if line.startswith("+++ "):
            header = line[4:].strip().split()
            section = header[0] if header else "faber"

        spans = per_line[idx]
        if not spans:
            if section == "lean" and not line.startswith("+++ "):
                rendered.append(_highlight_lean_line(line))
            else:
                rendered.append(html.escape(line, quote=False))
            continue

        u16_map = utf16_to_char_offsets(line)
        max_u16 = len(u16_map) - 1
        char_spans: list[tuple[int, int, str]] = []
        for start_u16, end_u16, css in spans:
            s_u16 = max(0, min(start_u16, max_u16))
            e_u16 = max(s_u16, min(end_u16, max_u16))
            s_ch, e_ch = u16_map[s_u16], u16_map[e_u16]
            if e_ch > s_ch:
                char_spans.append((s_ch, e_ch, css))
        char_spans.sort(key=lambda item: (item[0], item[1]))

        parts: list[str] = []
        cursor = 0
        for s_ch, e_ch, css in char_spans:
            if s_ch < cursor:
                continue
            if s_ch > cursor:
                parts.append(html.escape(line[cursor:s_ch], quote=False))
            parts.append(f'<span class="{css}">{html.escape(line[s_ch:e_ch], quote=False)}</span>')
            cursor = e_ch
        if cursor < len(line):
            parts.append(html.escape(line[cursor:], quote=False))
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


def rehighlight_html(page_html: str, highlighter: FaberLspHighlighter) -> tuple[str, int]:
    """Re-highlight every `.fab` `<pre><code>` block in an HTML page using `faber lsp`.

    Returns `(updated_html, highlighted_block_count)`. Non-Faber blocks (CLI commands
    starting with `$ ` or blocks without a `.fab` title / `data-faber-verify` attribute)
    are left untouched.
    """
    out: list[str] = []
    cursor = 0
    prev_end = 0
    count = 0
    for match in PRE_CODE_RE.finditer(page_html):
        open_tags, inner, close_tags = match.group(1), match.group(2), match.group(3)
        head_start = page_html.rfind('class="code-block"', 0, match.start())
        in_code_block = head_start > prev_end
        context = _strip_tags(page_html[head_start:match.start()]) if in_code_block else ""
        prev_end = match.end()

        source = _strip_tags(inner)
        explicit = DATA_VERIFY_RE.search(open_tags)
        title = FAB_NAME_RE.search(context)

        is_fab = (explicit is not None) or (title is not None and not source.lstrip().startswith("$ "))
        if not is_fab:
            continue

        name = title.group(1) if title else "snippet.fab"
        highlighted = highlighter.highlight(source, name=name)
        out.append(page_html[cursor:match.start()])
        out.append(open_tags + highlighted + close_tags)
        cursor = match.end()
        count += 1

    out.append(page_html[cursor:])
    return "".join(out), count


def discover_example_pages(examples_dir: Path = EXAMPLES_DIR) -> list[Path]:
    sync_i18n = load_sync_i18n()
    live = sync_i18n.discover_live_locales(examples_dir)
    return [
        sync_i18n.locale_page_path(examples_dir, loc.code)
        for loc in sync_i18n.LOCALES
        if loc.code in live
    ]


def main(
    argv: list[str] | None = None,
    *,
    examples_dir: Path = EXAMPLES_DIR,
) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__.split("\n\n", 1)[0],
        epilog="Uses `faber lsp` (`textDocument/semanticTokens/full`) for compiler-exact HTML syntax highlighting.",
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
        "--check",
        action="store_true",
        help="with --rehighlight/--rehighlight-examples, exit 1 if any page differs without modifying files",
    )
    args = parser.parse_args(argv)

    rehighlight_targets: list[Path] = []
    if args.rehighlight_examples:
        rehighlight_targets.extend(discover_example_pages(examples_dir))
    if args.rehighlight:
        rehighlight_targets.extend(args.rehighlight)

    if not rehighlight_targets and not args.source:
        parser.error("provide a `.fab` file (or `-`), --rehighlight, or --rehighlight-examples")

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
                for page_path in rehighlight_targets:
                    original = page_path.read_text(encoding="utf-8")
                    updated, blocks = rehighlight_html(original, highlighter)
                    total_blocks += blocks
                    if updated != original:
                        changed.append(page_path)
                        if not args.check:
                            page_path.write_text(updated, encoding="utf-8")
                if args.check:
                    if changed:
                        for p in changed:
                            print(f"ERROR: {p}: syntax highlighting out of sync with `faber lsp`", file=sys.stderr)
                        return 1
                    print(
                        f"OK: {len(rehighlight_targets)} page(s), {total_blocks} `.fab` block(s) "
                        "match `faber lsp` semantic highlighting."
                    )
                    return 0
                print(
                    f"Re-highlighted {total_blocks} `.fab` block(s) across {len(rehighlight_targets)} page(s) "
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
            print(f'<pre class="code-pre"><code>{highlighter.highlight(src, name=name)}</code></pre>')
            return 0
    except (OSError, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
