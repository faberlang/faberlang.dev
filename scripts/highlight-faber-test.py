#!/usr/bin/env python3
"""Unit tests for scripts/highlight-faber.py (uses a stub `faber` script, no real compiler)."""

from __future__ import annotations

import contextlib
import importlib.util
import io
import stat
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT_PATH = Path(__file__).resolve().parent / "highlight-faber.py"
SPEC = importlib.util.spec_from_file_location("highlight_faber", SCRIPT_PATH)
assert SPEC and SPEC.loader
MOD = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MOD
SPEC.loader.exec_module(MOD)

STUB_FABER = r'''#!/usr/bin/env python3
import json
import re
import sys

args = sys.argv[1:]
if args and args[0] == "format":
    src_path = args[-1]
    with open(src_path, encoding="utf-8") as handle:
        src = handle.read()
    # Normalize extra spaces around `←` to verify formatting ran.
    sys.stdout.write(re.sub(r"[ ]+←[ ]+", " ← ", src))
    sys.exit(0)

if args != ["lsp"]:
    sys.exit(64)

LEGEND = [
    "keyword", "type", "class", "enum", "interface", "typeParameter",
    "enumMember", "function", "method", "property", "parameter", "variable",
    "namespace", "decorator", "string", "number", "comment", "operator", "macro",
]
IDX = {name: i for i, name in enumerate(LEGEND)}
DOCS = {}

def send(msg):
    body = json.dumps(msg, ensure_ascii=False).encode("utf-8")
    sys.stdout.buffer.write(f"Content-Length: {len(body)}\r\n\r\n".encode("ascii") + body)
    sys.stdout.buffer.flush()

def recv():
    headers = {}
    while True:
        raw = sys.stdin.buffer.readline()
        if not raw:
            return None
        if raw in (b"\r\n", b"\n"):
            break
        k, v = raw.decode("ascii").split(":", 1)
        headers[k.strip().lower()] = v.strip()
    return json.loads(sys.stdin.buffer.read(int(headers["content-length"])).decode("utf-8"))

def u16_len(s):
    return len(s.encode("utf-16-le")) // 2

def tokenize(text):
    data = []
    prev_line = 0
    prev_col = 0
    def emit(line_i, col_u16, length_u16, kind):
        nonlocal prev_line, prev_col
        dl = line_i - prev_line
        dc = col_u16 - prev_col if dl == 0 else col_u16
        data.extend([dl, dc, length_u16, IDX[kind], 0])
        prev_line, prev_col = line_i, col_u16

    for line_i, line in enumerate(text.splitlines()):
        if line.startswith("+++ "):
            emit(line_i, 0, u16_len(line), "macro")
            continue
        if line.lstrip().startswith("#"):
            start = len(line) - len(line.lstrip())
            emit(line_i, u16_len(line[:start]), u16_len(line[start:]), "comment")
            continue
        for m in re.finditer(r'"[^"]*"|\b(?:let|设|入口|fn)\b|\b(?:i32|布尔|Bounds|Int)\b|←|\b\d+\b', line):
            tok = m.group(0)
            if tok.startswith('"'):
                kind = "string"
            elif tok in ("let", "设", "入口", "fn"):
                kind = "keyword"
            elif tok in ("i32", "布尔", "Int"):
                kind = "type"
            elif tok == "Bounds":
                kind = "class"
            elif tok == "←":
                kind = "operator"
            else:
                kind = "number"
            emit(line_i, u16_len(line[:m.start()]), u16_len(tok), kind)
    return data

while True:
    msg = recv()
    if msg is None:
        break
    method = msg.get("method")
    rid = msg.get("id")
    if method == "initialize":
        send({
            "jsonrpc": "2.0",
            "id": rid,
            "result": {
                "capabilities": {
                    "semanticTokensProvider": {
                        "legend": {"tokenTypes": LEGEND, "tokenModifiers": []}
                    }
                }
            },
        })
    elif method == "textDocument/didOpen":
        doc = msg["params"]["textDocument"]
        DOCS[doc["uri"]] = doc["text"]
        send({"jsonrpc": "2.0", "method": "textDocument/publishDiagnostics", "params": {"uri": doc["uri"], "diagnostics": []}})
    elif method == "textDocument/didClose":
        DOCS.pop(msg["params"]["textDocument"]["uri"], None)
    elif method == "textDocument/semanticTokens/full":
        uri = msg["params"]["textDocument"]["uri"]
        send({"jsonrpc": "2.0", "id": rid, "result": {"data": tokenize(DOCS[uri])}})
    elif method == "shutdown":
        send({"jsonrpc": "2.0", "id": rid, "result": None})
    elif method == "exit":
        break
'''


class HighlightFaberTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.stub = self.root / "faber"
        self.stub.write_text(STUB_FABER, encoding="utf-8")
        self.stub.chmod(self.stub.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def run_main(self, *argv: str, site_dir: Path | None = None) -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        kwargs = {"site_dir": site_dir} if site_dir is not None else {}
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = MOD.main(list(argv), **kwargs)
        return rc, out.getvalue(), err.getvalue()

    def test_highlights_multibyte_and_surrogate_pair_utf16_spans(self) -> None:
        src = (
            '+++ toml\n'
            'locale = "zh-Hans"\n'
            '\n'
            '+++ faber\n'
            '入口 {\n'
            '    # 注释\n'
            '    设 布尔 标志 ← "🎉" # ok\n'
            '    设 i32 数 ← 42\n'
            '}\n'
            '+++ lean model\n'
            'def f (n : Int) : Int := n\n'
        )
        with MOD.FaberLspHighlighter(str(self.stub)) as hi:
            rendered = hi.highlight(src, name="04-math.fab")
        self.assertIn('<span class="tok-kw">+++ toml</span>', rendered)
        self.assertIn('<span class="tok-kw">入口</span>', rendered)
        self.assertIn('<span class="tok-cm"># 注释</span>', rendered)
        self.assertIn('<span class="tok-kw">设</span> <span class="tok-ty">布尔</span> 标志 <span class="tok-op">←</span> <span class="tok-str">"🎉"</span>', rendered)
        self.assertIn('<span class="tok-num">42</span>', rendered)
        self.assertIn('<span class="tok-kw">def</span> f (n : <span class="tok-ty">Int</span>)', rendered)
        self.assertNotIn("tok-id", rendered)

    def test_isolates_rtl_identifiers_in_code_but_not_latex_prose(self) -> None:
        src = (
            '+++ latex explain\n'
            'تحسب الدالة ضعف العدد.\n'
            '+++ faber\n'
            'دالة اقسم(i32 المقسوم, i32 المقسوم_عليه) {\n'
            '    أعد المقسوم / المقسوم_عليه\n'
            '}\n'
        )
        # Render with synthetic LSP tokens: `دالة` (keyword), `اقسم` (function), `i32` (type), `/` (operator).
        legend = ["keyword", "type", "function", "operator", "macro"]
        data = [
            0, 0, len("+++ latex explain"), 4, 0,
            2, 0, len("+++ faber"), 4, 0,
            1, 0, len("دالة"), 0, 0,
            0, len("دالة "), len("اقسم"), 2, 0,
            0, len("اقسم("), len("i32"), 1, 0,
            1, 4, len("أعد"), 0, 0,
            0, len("أعد المقسوم "), 1, 3, 0,
        ]
        rendered = MOD.render_semantic_tokens(src, data, legend)
        self.assertIn(
            '<span class="tok-kw">دالة</span> <span class="tok-id">اقسم</span>(<span class="tok-ty">i32</span> '
            '<span class="tok-id">المقسوم</span>, i32 <span class="tok-id">المقسوم_عليه</span>)',
            rendered,
        )
        self.assertIn(
            '<span class="tok-kw">أعد</span> <span class="tok-id">المقسوم</span> '
            '<span class="tok-op">/</span> <span class="tok-id">المقسوم_عليه</span>',
            rendered,
        )
        # Prose in `+++ latex explain` stays unsplit so sentences flow naturally RTL.
        self.assertIn("تحسب الدالة ضعف العدد.", rendered)
        self.assertNotIn('<span class="tok-id">تحسب</span>', rendered)

    def test_lean_regex_skips_overlapping_lsp_spans(self) -> None:
        source = "+++ lean model\n😀 def f : Int := by omega & x\n+++ faber\ndef Int"
        # The comment covers part of def; the type covers Int, after a UTF-16 surrogate pair.
        data = [1, 4, 2, 0, 0, 0, 7, 3, 1, 0]
        rendered = MOD.render_semantic_tokens(source, data, ["comment", "type"])
        self.assertEqual(rendered, '+++ lean model\n😀 d<span class="tok-cm">ef</span> f : <span class="tok-ty">Int</span> := <span class="tok-kw">by</span> <span class="tok-kw">omega</span> &amp; x\n+++ faber\ndef Int')

    def test_shutdown_error_preserves_success_and_reaps_server(self) -> None:
        self.stub.write_text(STUB_FABER.replace(
            'send({"jsonrpc": "2.0", "id": rid, "result": None})',
            'send({"jsonrpc": "2.0", "id": rid, "error": {"code": -32603, "message": "shutdown failed"}})',
        ), encoding="utf-8")
        page = self.root / "page.html"
        page.write_text('<div class="code-block">\n'
                        '  <div class="code-head"><span class="code-title"><code>example.fab</code></span></div>\n'
                        '<pre class="code-pre"><code>let i32 x ← 1</code></pre>\n'
                        '</div>\n', encoding="utf-8")
        highlighter = MOD.FaberLspHighlighter(str(self.stub))
        with highlighter:
            proc = highlighter._proc
            rendered = highlighter.highlight('let i32 x ← 1', name='example.fab')
        self.assertIn('<span class="tok-kw">let</span>', rendered)
        self.assertIsNotNone(proc.returncode)
        self.assertIsNone(highlighter._proc)

        rc, out, err = self.run_main("--faber", str(self.stub), "--rehighlight", str(page))
        self.assertEqual((rc, err), (0, ""))
        self.assertIn("Processed", out)
        self.assertIn('<span class="tok-kw">let</span>', page.read_text(encoding="utf-8"))

    def test_format_and_skip_contract_with_site_discovery(self) -> None:
        site = self.root / "site"
        (site / "language").mkdir(parents=True)
        (site / "i18n" / "zh-Hans").mkdir(parents=True)
        page = (
            '<div class="code-block">\n'
            '  <div class="code-head"><span class="code-title"><code>01-basics.fab</code></span></div>\n'
            '<pre class="code-pre"><code>let i32 x   ←   1</code></pre>\n'
            '</div>\n'
            '<div class="code-block">\n'
            '  <div class="code-head"><span class="code-title"><code>02-raw.fab</code></span></div>\n'
            '<pre class="code-pre" data-faber-format="skip"><code>let i32 y   ←   2</code></pre>\n'
            '</div>\n'
            '<div class="code-block">\n'
            '  <div class="code-head"><span class="code-title">Tabbed</span></div>\n'
            '<pre class="code-pre" data-faber-lang="faber"><code>let i32 z   ←   3</code></pre>\n'
            '<pre class="code-pre"><code>$ faber run 01-basics.fab</code></pre>\n'
            '</div>\n'
        )
        lang_page = site / "language" / "index.html"
        lang_page.write_text(page, encoding="utf-8")
        # Redirect stub under i18n/ should be ignored by discover_site_pages.
        (site / "i18n" / "zh-Hans" / "index.html").write_text(page, encoding="utf-8")

        rc, out, err = self.run_main(
            "--faber", str(self.stub), "--rehighlight-site", "--format", "--check", site_dir=site
        )
        self.assertEqual(rc, 1)
        self.assertIn("out of sync", err)

        rc2, out2, err2 = self.run_main(
            "--faber", str(self.stub), "--rehighlight-site", "--format", site_dir=site
        )
        self.assertEqual((rc2, err2), (0, ""))
        self.assertIn("Processed 3 `.fab` block(s) (2 formatted) across 1 page(s)", out2)

        updated = lang_page.read_text(encoding="utf-8")
        # Block 1 and Block 3 were formatted + highlighted; Block 2 skipped format but got highlighted.
        self.assertIn('<span class="tok-kw">let</span> <span class="tok-ty">i32</span> x <span class="tok-op">←</span> <span class="tok-num">1</span>', updated)
        self.assertIn('<span class="tok-kw">let</span> <span class="tok-ty">i32</span> y   <span class="tok-op">←</span>   <span class="tok-num">2</span>', updated)
        self.assertIn('<span class="tok-kw">let</span> <span class="tok-ty">i32</span> z <span class="tok-op">←</span> <span class="tok-num">3</span>', updated)
        self.assertIn("<code>$ faber run 01-basics.fab</code>", updated)

        rc3, out3, err3 = self.run_main(
            "--faber", str(self.stub), "--rehighlight-site", "--format", "--check", site_dir=site
        )
        self.assertEqual((rc3, err3), (0, ""))
        self.assertIn("OK: 1 page(s), 3 `.fab` block(s) (2 formatted)", out3)


if __name__ == "__main__":
    unittest.main()
