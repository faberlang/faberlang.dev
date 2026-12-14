#!/usr/bin/env python3
"""Unit tests for scripts/generate-i18n.py (uses a stub `faber` script, no real compiler)."""

from __future__ import annotations

import contextlib
import importlib.util
import io
import stat
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT_PATH = Path(__file__).resolve().parent / "generate-i18n.py"
SPEC = importlib.util.spec_from_file_location("generate_i18n", SCRIPT_PATH)
assert SPEC and SPEC.loader
MOD = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MOD
SPEC.loader.exec_module(MOD)

STUB_FABER = r'''#!/usr/bin/env python3
import json
import re
import sys

args = sys.argv[1:]
cmd = args[0]
if cmd == "convert":
    to_idx = args.index("--to")
    locale = args[to_idx + 1]
    src_path = args[-1]
    with open(src_path, encoding="utf-8") as handle:
        src = handle.read()
    sys.stdout.write(f'+++ toml\nlocale = "{locale}"\n\n+++ faber\n{src}')
    sys.exit(0)
if cmd == "lsp":
    LEGEND = ["keyword", "type", "operator", "string", "number", "comment", "macro"]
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
    def u16(s):
        return len(s.encode("utf-16-le")) // 2
    while True:
        msg = recv()
        if msg is None:
            break
        m = msg.get("method")
        rid = msg.get("id")
        if m == "initialize":
            send({"jsonrpc": "2.0", "id": rid, "result": {"capabilities": {"semanticTokensProvider": {"legend": {"tokenTypes": LEGEND, "tokenModifiers": []}}}}})
        elif m == "textDocument/didOpen":
            d = msg["params"]["textDocument"]
            DOCS[d["uri"]] = d["text"]
        elif m == "textDocument/didClose":
            DOCS.pop(msg["params"]["textDocument"]["uri"], None)
        elif m == "textDocument/semanticTokens/full":
            text = DOCS[msg["params"]["textDocument"]["uri"]]
            data, pl, pc = [], 0, 0
            for li, line in enumerate(text.splitlines()):
                if line.startswith("+++ "):
                    dl, dc = li - pl, 0
                    data.extend([dl, dc, u16(line), IDX["macro"], 0])
                    pl, pc = li, 0
                    continue
                for hit in re.finditer(r'设|入口|布尔', line):
                    tok = hit.group(0)
                    col = u16(line[:hit.start()])
                    dl = li - pl
                    dc = col - pc if dl == 0 else col
                    kind = "type" if tok == "布尔" else "keyword"
                    data.extend([dl, dc, u16(tok), IDX[kind], 0])
                    pl, pc = li, col
            send({"jsonrpc": "2.0", "id": rid, "result": {"data": data}})
        elif m == "shutdown":
            send({"jsonrpc": "2.0", "id": rid, "result": None})
        elif m == "exit":
            break
    sys.exit(0)
sys.exit(64)
'''


class GenerateI18nTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.stub = self.root / "faber"
        self.stub.write_text(STUB_FABER, encoding="utf-8")
        self.stub.chmod(self.stub.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
        self.examples = self.root / "i18n-examples"
        self.examples.mkdir()
        (self.examples / "01-basics.fab").write_text("入口 {\n    设 布尔 ok ← true\n}\n", encoding="utf-8")
        (self.examples / "04-math.fab").write_text("# Sample English comment\n入口 {}\n", encoding="utf-8")

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def run_main(self, *argv: str) -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = MOD.main(list(argv), examples_dir=self.examples)
        return rc, out.getvalue(), err.getvalue()

    def test_emits_pass_two_notice_on_stderr_by_default(self) -> None:
        out_dir = self.root / "gen"
        rc, out, err = self.run_main(
            "--faber", str(self.stub), "--locale", "zh-Hans", "--output-dir", str(out_dir)
        )
        self.assertEqual(rc, 0)
        self.assertIn("Wrote 2 converted snippet(s)", out)
        self.assertTrue((out_dir / "zh-Hans" / "01-basics.fab").is_file())
        self.assertTrue((out_dir / "zh-Hans" / "04-math.fab").is_file())
        self.assertIn("SECOND (LLM) LOCALIZATION PASS REQUIRED", err)
        self.assertIn("highlight-faber.py", err)
        self.assertIn("verify-i18n-code.py", err)
        self.assertIn("zh-Hans", err)

    def test_no_notice_suppresses_stderr_notice(self) -> None:
        rc, out, err = self.run_main(
            "--faber", str(self.stub), "--locale", "zh-Hans", "--example", "01-basics.fab", "--no-notice"
        )
        self.assertEqual((rc, err), (0, ""))
        self.assertIn("=== zh-Hans/01-basics.fab ===", out)
        self.assertIn('locale = "zh-Hans"', out)

    def test_html_format_highlights_via_faber_lsp(self) -> None:
        rc, out, err = self.run_main(
            "--faber", str(self.stub), "--locale", "zh-Hans", "--example", "01-basics.fab", "--format", "html"
        )
        self.assertEqual(rc, 0)
        self.assertIn('<span class="tok-kw">入口</span>', out)
        self.assertIn('<span class="tok-kw">设</span>', out)
        self.assertIn('<span class="tok-ty">布尔</span>', out)
        self.assertIn("SECOND (LLM) LOCALIZATION PASS REQUIRED", err)

    def test_rejects_english_or_unknown_locale(self) -> None:
        rc, _, err = self.run_main("--faber", str(self.stub), "--locale", "en")
        self.assertEqual(rc, 2)
        self.assertIn("invalid target locale", err)

        rc2, _, err2 = self.run_main("--faber", str(self.stub), "--locale", "xx")
        self.assertEqual(rc2, 2)
        self.assertIn("invalid target locale", err2)


if __name__ == "__main__":
    unittest.main()
