#!/usr/bin/env python3
"""Unit tests for scripts/verify-i18n-code.py (uses a stub `faber` script, no real compiler)."""

from __future__ import annotations

import contextlib
import importlib.util
import io
import os
import stat
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPT_PATH = Path(__file__).resolve().parent / "verify-i18n-code.py"
SPEC = importlib.util.spec_from_file_location("verify_i18n_code", SCRIPT_PATH)
assert SPEC and SPEC.loader
MOD = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MOD
SPEC.loader.exec_module(MOD)

# Stub compiler: logs every invocation, then fails for snippets marked BROKEN / FAILTEST / BADKERNEL / SILENT.
STUB_FABER = r'''#!/usr/bin/env python3
import os
import sys

args = sys.argv[1:]
with open(os.environ["STUB_LOG"], "a", encoding="utf-8") as log:
    log.write(" ".join(args) + "\n")

cmd, path = args[0], args[-1]
with open(path, encoding="utf-8") as handle:
    src = handle.read()

if cmd == "check":
    if "BROKEN" in src:
        sys.stderr.write(f"error[E0421] parse {path}\nphase: parse\nmessage: unexpected token\n")
        sys.exit(65)
    sys.exit(0)
if cmd == "test":
    if "FAILTEST" in src:
        sys.stderr.write("test result: FAILED. 1 passed; 1 failed; 0 blocked; 0 skipped\n")
        sys.exit(1)
    sys.stdout.write("test result: ok. 2 passed; 0 failed; 0 blocked; 0 skipped\n")
    sys.exit(0)
if cmd == "run":
    sys.stderr.write("engine: stub\n")
    if "--device" in args:
        sys.stdout.write("[9.0, 9.0, 9.0, 9.0]\n" if "BADKERNEL" in src else "[0.0, 0.5, 5.0, 0.0]\n")
    elif "SILENT" not in src:
        sys.stdout.write("quotient = 5 · fallback = -1 · floor = -4\n")
    sys.exit(0)
sys.exit(64)
'''


def code_block(title: str, caption: str, body: str, attrs: str = "") -> str:
    return f"""<div class="code-block">
  <div class="code-head">
    <span class="code-title"><code>{title}</code></span>
    <span class="code-caption">{caption}</span>
  </div>
<pre class="code-pre"{attrs}><code>{body}</code></pre>
</div>
"""


def page(*blocks: str) -> str:
    return (
        '<!DOCTYPE html>\n<html lang="en">\n<body>\n<main class="doc">\n'
        '<p class="prose">See <code>01-basics.fab</code> above for the shape of a program.</p>\n'
        + "\n".join(blocks)
        + "\n</main>\n</body>\n</html>\n"
    )


BASICS = (
    '<span class="tok-kw">main</span> {\n'
    '    let list&lt;int&gt; scores ← [1, 2]\n'
    '    console.out ⇇ &quot;a &amp; b = §\\n&quot;(scores.sum())\n'
    '}'
)
BASICS_SOURCE = (
    "main {\n"
    "    let list<int> scores ← [1, 2]\n"
    '    console.out ⇇ "a & b = §\\n"(scores.sum())\n'
    "}"
)
TESTS = '<span class="tok-kw">describe</span> <span class="tok-str">"d"</span> { test "t" { assert 1 ≡ 1 } }'
KERNEL = '<span class="tok-kw">kernel</span> k() → void {}'
CLI = "$ faber check 01-basics.fab\n$ faber run 01-basics.fab\n$ faber convert --to hi --stdout 03-kernel.fab"


class ExtractSnippetsTest(unittest.TestCase):
    def test_strips_highlight_tags_and_unescapes_entities(self) -> None:
        html = page(
            code_block("01-basics.fab", "$ faber run 01-basics.fab → a &amp; b = 3", BASICS),
            code_block("02-tests.fab", "$ faber test 02-tests.fab → 1 passed", TESTS),
            code_block("03-kernel.fab (hi)", "$ faber run --device cpu 03-kernel.fab → …", KERNEL),
        )
        snippets, skipped = MOD.extract_snippets(html)
        self.assertEqual(skipped, 0)
        self.assertEqual(
            [(s.name, s.mode) for s in snippets],
            [("01-basics.fab", "run"), ("02-tests.fab", "test"), ("03-kernel.fab", "run-cpu")],
        )
        self.assertEqual(snippets[0].source, BASICS_SOURCE)
        self.assertNotIn("<span", snippets[0].source)
        self.assertNotIn("&lt;", snippets[0].source)

    def test_explicit_attribute_overrides_caption_and_works_without_fab_title(self) -> None:
        html = page(
            code_block("Snippet", "$ faber check 01-basics.fab", BASICS, attrs=' data-faber-verify="test"'),
            '<pre class="code-pre"><code data-faber-verify="run-cpu">kernel k() → void {}</code></pre>',
        )
        snippets, skipped = MOD.extract_snippets(html)
        self.assertEqual(
            [(s.name, s.mode) for s in snippets],
            [("01-basics.fab", "test"), ("snippet-2.fab", "run-cpu")],
        )
        self.assertEqual(skipped, 0)

    def test_skips_cli_command_and_untitled_blocks(self) -> None:
        # The untitled first <pre> follows prose that names a .fab file but sits in no code-block header.
        html = page(
            '<pre class="code-pre"><code>locale = "hi"</code></pre>',
            code_block("01-basics.fab", "$ faber run 01-basics.fab → ok", BASICS),
            code_block("CLI commands", "Check, run, test, and convert", CLI),
            '<pre class="code-pre"><code>$ faber install</code></pre>',
        )
        snippets, skipped = MOD.extract_snippets(html)
        self.assertEqual([s.name for s in snippets], ["01-basics.fab"])
        self.assertEqual(skipped, 3)

    def test_titled_block_without_command_caption_is_check_only(self) -> None:
        snippets, _ = MOD.extract_snippets(page(code_block("04-extra.fab", "Bonus example", "main {}")))
        self.assertEqual([(s.name, s.mode) for s in snippets], [("04-extra.fab", "check")])

    def test_explicit_check_mode_only_checks(self) -> None:
        html = '<pre class="code-pre"><code data-faber-verify="check">main {}</code></pre>'
        snippets, _ = MOD.extract_snippets(html)
        self.assertEqual([(s.name, s.mode) for s in snippets], [("snippet-1.fab", "check")])

    def test_external_mode_is_skipped(self) -> None:
        html = page(
            code_block("01-basics.fab", "$ faber run 01-basics.fab → ok", BASICS),
            code_block(
                "05-graphics.fab",
                "$ faber run 05-graphics.fab → ok",
                'import from "triga:shader"\nmain {}',
                attrs=' data-faber-verify="external"',
            ),
        )
        snippets, skipped = MOD.extract_snippets(html)
        self.assertEqual([(s.name, s.mode) for s in snippets], [("01-basics.fab", "run")])
        self.assertEqual(skipped, 1)

    def test_rejects_unknown_verify_mode(self) -> None:
        html = '<pre class="code-pre" data-faber-verify="execute"><code>main {}</code></pre>'
        with self.assertRaisesRegex(ValueError, "data-faber-verify='execute'"):
            MOD.extract_snippets(html)


class VerifyWithStubFaberTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.stub_log = self.root / "stub.log"
        self.stub = self.root / "faber"
        self.stub.write_text(STUB_FABER, encoding="utf-8")
        self.stub.chmod(self.stub.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
        self._env = mock.patch.dict(os.environ, {"STUB_LOG": str(self.stub_log)})
        self._env.start()
        self.examples = self.root / "i18n-examples"
        self.examples.mkdir()
        self.write_example("01-basics.fab", "main {}\n")
        self.write_example("02-tests.fab", 'describe "d" { test "t" { assert 1 ≡ 1 } }\n')
        self.write_example("03-kernel.fab", "kernel k() → void {}\n")
        self.i18n = self.root / "i18n"
        self.write_page("en", page(
            code_block("01-basics.fab", "$ faber run 01-basics.fab → ok", BASICS),
            code_block("02-tests.fab", "$ faber test 02-tests.fab → ok", TESTS),
            code_block("03-kernel.fab", "$ faber run --device cpu 03-kernel.fab → ok", KERNEL),
            code_block("CLI commands", "Check, run, test", CLI),
        ))

    def tearDown(self) -> None:
        self._env.stop()
        self._tmp.cleanup()

    def write_example(self, name: str, source: str) -> None:
        (self.examples / name).write_text(source, encoding="utf-8")

    def write_page(self, locale: str, html: str) -> None:
        if locale == "en":
            self.i18n.mkdir(parents=True, exist_ok=True)
            (self.i18n / "index.html").write_text(html, encoding="utf-8")
        else:
            (self.i18n / locale).mkdir(parents=True, exist_ok=True)
            (self.i18n / locale / "index.html").write_text(html, encoding="utf-8")

    def run_main(self, *argv: str) -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = MOD.main(list(argv), i18n_dir=self.i18n, examples_dir=self.examples)
        return rc, out.getvalue(), err.getvalue()

    def stub_calls(self) -> list[str]:
        return self.stub_log.read_text(encoding="utf-8").splitlines() if self.stub_log.exists() else []

    def test_passing_pages_run_check_run_test_and_run_cpu(self) -> None:
        self.write_page("pt-BR", page(
            code_block("01-basics.fab", "$ faber run 01-basics.fab → ok", BASICS),
            code_block("02-tests.fab", "$ faber test 02-tests.fab → ok", TESTS),
            code_block("03-kernel.fab", "$ faber run --device cpu 03-kernel.fab → ok", KERNEL),
        ))
        rc, out, err = self.run_main("--faber", str(self.stub))
        self.assertEqual((rc, err), (0, ""))
        self.assertIn("OK    examples  01-basics.fab(run) 02-tests.fab(test) 03-kernel.fab(run-cpu)", out)
        self.assertIn(
            "OK    en        01-basics.fab(run) 02-tests.fab(test) 03-kernel.fab(run-cpu)  · skipped 1", out
        )
        self.assertIn("OK    pt-BR     01-basics.fab(run)", out)
        self.assertIn("OK: examples, en, pt-BR verified against", out)

        per_snippet = [
            ["check", "--deny-warnings"], ["run"],
            ["check", "--deny-warnings"], ["test"],
            ["check", "--deny-warnings"], ["run", "--device", "cpu"],
        ]
        self.assertEqual([c.split()[:-1] for c in self.stub_calls()], per_snippet * 3)
        self.assertEqual(
            ["/".join(c.split()[-1].rsplit("/", 2)[-2:]) for c in self.stub_calls()],
            [f"{page}/{name}"
             for page in ("examples", "en", "pt-BR")
             for name in ("01-basics.fab", "02-tests.fab", "03-kernel.fab")
             for _ in range(2)],
        )

    def test_locale_filter_restricts_pages_but_keeps_examples(self) -> None:
        self.write_page("pt-BR", page(
            code_block("01-basics.fab", "$ faber run 01-basics.fab", BASICS),
            code_block("02-tests.fab", "$ faber test 02-tests.fab", TESTS),
            code_block("03-kernel.fab", "$ faber run --device cpu 03-kernel.fab", KERNEL),
        ))
        rc, out, err = self.run_main("--faber", str(self.stub), "--locale", "pt-BR")
        self.assertEqual((rc, err), (0, ""))
        self.assertIn("OK    pt-BR", out)
        self.assertNotIn("en ", out)
        self.assertIn("OK    examples", out)
        self.assertEqual(
            [c.split()[-1].rsplit("/", 2)[1] for c in self.stub_calls()],
            ["examples"] * 6 + ["pt-BR"] * 6
        )

    def test_reports_failing_locale_snippet_and_diagnostic(self) -> None:
        self.write_page("hi", page(
            code_block("01-basics.fab", "$ faber run 01-basics.fab → ok", "main { let int x ← BROKEN }"),
            code_block("02-tests.fab", "$ faber test 02-tests.fab → ok", 'describe "d" { test "t" { FAILTEST } }'),
            code_block(
                "03-kernel.fab", "$ faber run --device cpu 03-kernel.fab → ok", "kernel k() → void {} # BADKERNEL"
            ),
        ))
        rc, out, err = self.run_main("--faber", str(self.stub))
        self.assertEqual(rc, 1)
        self.assertIn("FAIL  hi        01-basics.fab(run) 02-tests.fab(test) 03-kernel.fab(run-cpu)", out)
        self.assertIn("3 failing snippet(s):", err)
        self.assertIn(
            "FAIL hi/01-basics.fab [check --deny-warnings]: `faber check --deny-warnings` exited 65", err
        )
        self.assertIn("error[E0421] parse hi/01-basics.fab", err)
        self.assertIn("message: unexpected token", err)
        self.assertIn("FAIL hi/02-tests.fab [test]: `faber test` exited 1", err)
        self.assertIn("test result: FAILED. 1 passed; 1 failed", err)
        self.assertIn(
            "FAIL hi/03-kernel.fab [run --device cpu]: `faber run --device cpu` did not print [0.0, 0.5, 5.0, 0.0]", err
        )
        self.assertIn("[9.0, 9.0, 9.0, 9.0]", err)
        self.assertNotIn(str(self.root), err)  # temp paths are redacted to <locale>/<snippet>

    def test_reports_empty_run_output_and_missing_coverage(self) -> None:
        self.write_page("ru", page(code_block("01-basics.fab", "$ faber run", "main {} # SILENT")))
        rc, _, err = self.run_main("--faber", str(self.stub), "--locale", "ru")
        self.assertEqual(rc, 1)
        self.assertIn("FAIL ru/01-basics.fab [run]: `faber run` produced no output", err)
        self.assertIn("FAIL ru/* [coverage]: page has no test, run-cpu snippet", err)

    def test_empty_snippet_page_fails_coverage(self) -> None:
        self.write_page("hi", page(code_block("CLI commands", "Check, run, test", CLI)))
        rc, out, err = self.run_main("--faber", str(self.stub), "--locale", "hi")
        self.assertEqual(rc, 1)
        self.assertIn("FAIL  hi", out)
        self.assertIn("FAIL hi/* [coverage]: page has no run, test, run-cpu snippet", err)

    def test_no_live_locales_is_setup_error(self) -> None:
        empty_i18n = self.root / "empty-i18n"
        empty_i18n.mkdir()
        results, errors = MOD.verify(str(self.stub), empty_i18n, self.examples)
        self.assertEqual(results, [])
        self.assertEqual(
            [f.detail for f in errors],
            [f"no live locale pages found in {empty_i18n} (discovered via scripts/sync-i18n.py LOCALES)"],
        )

    def test_setup_errors_exit_two(self) -> None:
        results, errors = MOD.verify(str(self.stub), self.i18n, self.examples, locales=["xx", "ar"])
        self.assertEqual(results, [])
        self.assertEqual([f.detail for f in errors], [
            "unknown locale 'xx' (not registered in scripts/sync-i18n.py)",
            f"locale 'ar' has no live {self.i18n / 'ar' / 'index.html'}",
        ])
        results, errors = MOD.verify(str(self.stub), self.i18n, self.root / "no-examples")
        no_examples = f"no *.fab examples found in {self.root / 'no-examples'}"
        self.assertEqual((results, [f.detail for f in errors]), ([], [no_examples]))
        rc, _, err = self.run_main("--faber", str(self.root / "missing-faber"))
        self.assertEqual((rc, err.strip()), (2, f"ERROR: faber binary not found: {self.root / 'missing-faber'}"))

    def test_flags_untranslated_english_identifiers_comments_and_strings_on_non_en_pages(self) -> None:
        self.write_example(
            "01-basics.fab",
            '# Exact arithmetic with explicit error channel.\n'
            'fn divide(i32 dividend, i32 divisor) → i32 ⇥ string {\n'
            '    if divisor ≡ 0 then throw "division by zero"\n'
            '    return dividend / divisor\n'
            '}\n'
            'main { let bool euler_ok ← true }\n',
        )
        self.write_example(
            "07-graphics.fab",
            '# Shader contract comment in English.\n'
            'class LitVertex { mut vf32[4] clip }\n',
        )
        # Non-English page that ran `faber convert` (keywords translated) but skipped Pass 2.
        self.write_page(
            "zh-Hans",
            page(
                code_block(
                    "01-basics.fab",
                    "$ faber run 01-basics.fab → ok",
                    '# Exact arithmetic with explicit error channel.\n'
                    '函数 divide(i32 dividend, i32 divisor) → i32 ⇥ 文本 {\n'
                    '    如果 divisor ≡ 0 则 抛错 "division by zero"\n'
                    '    返回 dividend / divisor\n'
                    '}\n'
                    '入口 { 设 布尔 euler_ok ← 真 }\n',
                ),
                code_block("02-tests.fab", "$ faber test 02-tests.fab → ok", TESTS),
                code_block("03-kernel.fab", "$ faber run --device cpu 03-kernel.fab → ok", KERNEL),
                code_block(
                    "07-graphics.fab",
                    "$ faber run 07-graphics.fab → ok",
                    '# Shader contract comment in English.\n类 LitVertex { 可变 vf32[4] clip }\n',
                    attrs=' data-faber-verify="external"',
                ),
            ),
        )
        rc, _, err = self.run_main("--faber", str(self.stub), "--locale", "zh-Hans")
        self.assertEqual(rc, 1)
        self.assertIn("FAIL zh-Hans/01-basics.fab [localize]:", err)
        self.assertIn("untranslated English comment(s)", err)
        self.assertIn("untranslated English string(s)", err)
        self.assertIn("untranslated canonical declaration(s): divide", err)
        self.assertIn("untranslated canonical binding(s): euler_ok", err)
        self.assertIn("FAIL zh-Hans/07-graphics.fab [localize]:", err)
        self.assertIn("LitVertex", err)
        self.assertIn("scripts/generate-i18n.py", err)

        # Once localized in Pass 2, the same page passes cleanly.
        self.write_page(
            "zh-Hans",
            page(
                code_block(
                    "01-basics.fab",
                    "$ faber run 01-basics.fab → ok",
                    '# 显式错误通道与精确整数运算。\n'
                    '函数 相除(i32 被除数, i32 除数) → i32 ⇥ 文本 {\n'
                    '    如果 除数 ≡ 0 则 抛错 "不能除以零"\n'
                    '    返回 被除数 / 除数\n'
                    '}\n'
                    '入口 { 设 布尔 欧拉通过 ← 真 }\n',
                ),
                code_block("02-tests.fab", "$ faber test 02-tests.fab → ok", TESTS),
                code_block("03-kernel.fab", "$ faber run --device cpu 03-kernel.fab → ok", KERNEL),
                code_block(
                    "07-graphics.fab",
                    "$ faber run 07-graphics.fab → ok",
                    '# 着色器阶段契约注释。\n类 光照顶点 { 可变 vf32[4] 裁剪 }\n',
                    attrs=' data-faber-verify="external"',
                ),
            ),
        )
        rc2, out2, err2 = self.run_main("--faber", str(self.stub), "--locale", "zh-Hans")
        self.assertEqual((rc2, err2), (0, ""))
        self.assertIn("OK    zh-Hans", out2)

    def test_interpolated_labels_and_single_word_bindings(self) -> None:
        canonical = ('let list<i32> scores ← []\n'
                     'let i32 clamped ← 1\n'
                     'console.out ⇇ "scores=§ · clamped=§\\n"(scores, clamped)\n')

        def check(source: str, page: str = "fr") -> str:
            failures = MOD.check_snippet_localization(page, MOD.Snippet("sample.fab", "run", source), canonical)
            return failures[0].detail if failures else ""

        detail = check('设 list<i32> scores ← []\n设 i32 valeur ← 1\n'
                       'console.out ⇇ "scores=§ · borné=§\\n"(scores, valeur)')
        self.assertIn("untranslated output label(s): scores", detail)
        self.assertIn("untranslated canonical binding(s): scores", detail)
        self.assertIn("untranslated output label(s): clamped", check('"résultats=§ · clamped=§"'))
        self.assertIn("untranslated canonical binding(s): clamped", check('设 i32 clamped ← 1'))
        self.assertEqual(check('设 i32 valeur ← 1\n"résultats=§ · borné=§"(valeur)'), "")
        self.assertEqual(check('# scores\n"scores"\nobject.scores\nscorestable'), "")
        self.assertEqual(check(canonical, "en"), "")

    def test_interpolated_prose_prefix_and_guillemets(self) -> None:
        canonical = 'console.out ⇇ «Total scores: §»(scores)'
        snippet = MOD.Snippet("sample.fab", "run", 'console.out ⇇ «Total scores: §»(valeur)')
        failures = MOD.check_snippet_localization("fr", snippet, canonical)
        self.assertIn("Total scores:", failures[0].detail)
        translated = MOD.Snippet("sample.fab", "run", 'console.out ⇇ «Score total : §»(valeur)')
        self.assertEqual(MOD.check_snippet_localization("fr", translated, canonical), [])

    def test_shared_output_labels_are_scoped(self) -> None:
        canonical = 'console.out ⇇ "euler=§ · clamped=§ · sha256=§"(a,b,c)'
        source = 'console.out ⇇ "euler=§ · clamped=§ · sha256=§"(a,b,c)'
        failures = MOD.check_snippet_localization("de", MOD.Snippet("04-math.fab", "run", source), canonical)
        self.assertIn("clamped", failures[0].detail)
        self.assertNotIn("euler", failures[0].detail)
        self.assertIn("sha256", failures[0].detail)

    def test_library_home_checks_external_snippets(self) -> None:
        self.write_page(
            "en",
            page(
                code_block("01-basics.fab", "$ faber run 01-basics.fab → ok", BASICS),
                code_block("02-tests.fab", "$ faber test 02-tests.fab → ok", TESTS),
                code_block("03-kernel.fab", "$ faber run --device cpu 03-kernel.fab → ok", KERNEL),
                code_block(
                    "07-graphics.fab",
                    "$ faber run 07-graphics.fab → ok",
                    "main {}",
                    attrs=' data-faber-verify="external"',
                ),
            ),
        )
        rc, out, err = self.run_main("--faber", str(self.stub), "--locale", "en", "--library-home", "/libs")
        self.assertEqual((rc, err), (0, ""))
        self.assertIn("07-graphics.fab(external)", out)
        self.assertTrue(any("--library-home /libs" in call for call in self.stub_calls()))


if __name__ == "__main__":
    unittest.main()
