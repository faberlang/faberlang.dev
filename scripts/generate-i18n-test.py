#!/usr/bin/env python3
"""Unit tests for scripts/generate-i18n.py (uses a stub `faber` script, no real compiler)."""

from __future__ import annotations

import contextlib
import importlib.util
import io
import json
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
if cmd == "explain":
    payload = {
        "entries": [
            {"term": "设", "kind": "keyword", "category": "binding"},
            {"term": "入口", "kind": "keyword", "category": "function"},
            {"term": "布尔", "kind": "type", "category": "type"},
        ]
    }
    sys.stdout.write(json.dumps(payload, ensure_ascii=False))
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
        self.assertIn("verify-i18n-code.py", err)
        self.assertIn("zh-Hans", err)

    def test_no_notice_suppresses_stderr_notice(self) -> None:
        rc, out, err = self.run_main(
            "--faber", str(self.stub), "--locale", "zh-Hans", "--example", "01-basics.fab", "--no-notice"
        )
        self.assertEqual((rc, err), (0, ""))
        self.assertIn("=== zh-Hans/01-basics.fab ===", out)
        self.assertIn('locale = "zh-Hans"', out)

    def test_html_format_highlights_locale_tokens(self) -> None:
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
