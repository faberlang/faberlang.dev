#!/usr/bin/env python3
"""Verify every /examples/ Faber snippet and scripts/i18n-examples/*.fab against a faber binary.

Zero external dependencies (stdlib Python 3.11+).

Usage:
  python3 scripts/verify-i18n-code.py                       # `faber` on PATH, else ~/.faber/bin/faber
  python3 scripts/verify-i18n-code.py --faber /path/to/faber
  python3 scripts/verify-i18n-code.py --locale hi pt-BR     # only these live locale pages
  python3 scripts/verify-i18n-code.py --library-home ..     # also check external-library blocks

For each live site/examples/<locale>/index.html page (and English site/examples/index.html),
every Faber code block is extracted (syntax-highlight tags stripped, HTML entities unescaped),
written to a temporary .fab file, and verified with `faber check --deny-warnings`. Blocks are
additionally executed by mode: `run` (faber run, must exit 0 with non-empty stdout), `test`
(faber test, must exit 0 with every inline test passing), and `run-cpu` (faber run --device cpu,
must exit 0 and print [0.0, 0.5, 5.0, 0.0]). The canonical scripts/i18n-examples/*.fab files are
verified the same way.

For non-English pages, every `.fab` block (including `data-faber-verify="external"`) is also
checked against its canonical `scripts/i18n-examples/<name>` counterpart to ensure Pass 2
(native-language localization of user-defined identifiers, comments, and prose strings) was not
skipped after automatic `faber convert`.

A block's mode comes from an explicit data-faber-verify="check|run|test|run-cpu|external"
attribute on the <pre>/<code> element, else from the `$ faber <command>` caption in its
code-block header. Blocks whose text starts with `$ ` (CLI command blocks), that carry no `.fab`
title, or that declare `data-faber-verify="external"` (external library packages such as Triga,
Pagina, or Cloudflare Workers) are skipped by standalone execution unless `--library-home` is set.
"""

from __future__ import annotations

import argparse
import html
import importlib.util
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "scripts"
I18N_DIR = REPO_ROOT / "site" / "examples"
EXAMPLES_DIR = SCRIPTS_DIR / "i18n-examples"
DEFAULT_FABER = "faber"
HOME_FABER = Path.home() / ".faber" / "bin" / "faber"

CHECK_MODE = "check"
EXTERNAL_MODE = "external"
EXEC_MODES = ("run", "test", "run-cpu")
MODES = (CHECK_MODE, *EXEC_MODES, EXTERNAL_MODE)
EXAMPLE_MODES = {
    "01-basics.fab": "run",
    "02-tests.fab": "test",
    "03-kernel.fab": "run-cpu",
    "03-sections.fab": "run",
    "04-math.fab": "run",
    "05-numerics.fab": "run",
    "06-compute.fab": "run-cpu",
    "07-graphics.fab": EXTERNAL_MODE,
    "08-web.fab": EXTERNAL_MODE,
    "09-systems.fab": "run",
    "10-cli.fab": "run",
}
KERNEL_OUTPUT = "[0.0, 0.5, 5.0, 0.0]"
TEST_OK_RE = re.compile(r"test result: ok\.")
COMMAND_TIMEOUT_S = 180
DIAGNOSTIC_LINES = 12  # first/last lines of a diagnostic kept when it runs long

PRE_RE = re.compile(r"<pre\b([^>]*)>(.*?)</pre>", re.S)
CODE_OPEN_RE = re.compile(r"\s*<code\b([^>]*)>")
TAG_RE = re.compile(r"<[^>]+>")
DATA_VERIFY_RE = re.compile(r'\bdata-faber-verify="([^"]*)"')
FAB_NAME_RE = re.compile(r"\b([A-Za-z0-9_.-]+\.fab)\b")
CAPTION_MODE_RE = re.compile(r"\$ faber (run --device cpu|run|test|check)\b")
CAPTION_TO_MODE = {"run --device cpu": "run-cpu", "run": "run", "test": "test", "check": CHECK_MODE}

ENGLISH_COMMENT_WORDS_RE = re.compile(r"\b[A-Za-z]{3,}\b")
QUOTED_STRING_OR_GUILLEMET_RE = re.compile(r'«[^»]*»|"(?:\\.|[^"\\])*"')
CANONICAL_DECL_RE = re.compile(r"^\s*(?:fn|kernel|class)\s+([A-Za-z][A-Za-z0-9_]{2,})\b", re.M)
CANONICAL_BIND_RE = re.compile(
    r"\b(?:let|mut)\s+[^\n←↤=]+?\b([a-z][a-z0-9_]*)\s*(?:←|↤|=)",
)
CANONICAL_PARAM_SNAKE_RE = re.compile(r"\b(?:string|i32|u32|f32|f64|list<[^>]+>)\s+([a-z][a-z0-9]*_[a-z0-9_]+)\b")
# Names and abbreviations that are also idiomatic in these locales, or universal
# technical labels. Keep exceptions scoped to the canonical snippet and locale.
SHARED_OUTPUT_LABELS = {
    "04-math.fab": {"de": {"euler", "hyp", "trig"}, "es": {"euler", "trig"},
                    "fr": {"euler", "hyp", "trig"}, "la": {"hyp", "trig"},
                    "pt-BR": {"euler", "trig"}, "vi": {"euler"}},
    "05-numerics.fab": {"*": {"ieee"}, "la": {"prob", "nonneg"}, "pt-BR": {"prob"}},
    "09-systems.fab": {"*": {"sha256"}, "es": {"prio"}, "fr": {"prio"},
                       "la": {"prio"}, "pt-BR": {"prio"}},
}
SHARED_BINDINGS = {("pt-BR", "08-web.fab"): {"doc"}}
LOCALIZATION_HINT = (
    "run Pass 2 native-language localization (user-defined identifiers, comments, and strings; "
    "see `scripts/generate-i18n.py`)"
)


@dataclass(frozen=True)
class Snippet:
    name: str
    mode: str
    source: str


@dataclass(frozen=True)
class Failure:
    page: str
    snippet: str
    step: str
    detail: str

    def format(self) -> str:
        return f"FAIL {self.page}/{self.snippet} [{self.step}]: {self.detail}"


@dataclass
class PageResult:
    page: str
    verified: list[str] = field(default_factory=list)
    skipped: int = 0
    failures: list[Failure] = field(default_factory=list)

    def summary(self) -> str:
        status = "OK  " if not self.failures else "FAIL"
        parts = [f"{status}  {self.page:<8}", " ".join(self.verified) or "(no Faber snippets)"]
        if self.skipped:
            parts.append(f"· skipped {self.skipped} non-Faber block(s)")
        return "  ".join(parts)


def load_sync_i18n():
    """Import scripts/sync-i18n.py (hyphenated name) for the canonical LOCALES registry."""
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


def strip_tags(markup: str) -> str:
    return html.unescape(TAG_RE.sub("", markup))


def diagnostic_excerpt(output: str) -> str:
    """First and last lines of a compiler diagnostic (the root cause and the test summary)."""
    lines = output.splitlines()
    if len(lines) <= 2 * DIAGNOSTIC_LINES:
        return "\n".join(lines)
    return "\n".join([*lines[:DIAGNOSTIC_LINES], "…", *lines[-DIAGNOSTIC_LINES:]])


def extract_snippets(
    page_html: str,
    *,
    include_external: bool = False,
) -> tuple[list[Snippet], int]:
    """Return the Faber snippets of a page in document order and the count of skipped blocks."""
    snippets: list[Snippet] = []
    skipped = 0
    prev_end = 0
    for index, match in enumerate(PRE_RE.finditer(page_html), start=1):
        attrs, inner = match.group(1), match.group(2)
        head_start = page_html.rfind('class="code-block"', 0, match.start())
        in_code_block = head_start > prev_end
        context = strip_tags(page_html[head_start:match.start()]) if in_code_block else ""
        prev_end = match.end()
        source = strip_tags(inner)

        code_open = CODE_OPEN_RE.match(inner)
        explicit = DATA_VERIFY_RE.search(attrs) or (
            DATA_VERIFY_RE.search(code_open.group(1)) if code_open else None
        )
        title = FAB_NAME_RE.search(context)
        if explicit is not None:
            mode = explicit.group(1)
            if mode not in MODES:
                raise ValueError(
                    f"block {index}: data-faber-verify={mode!r} must be one of {', '.join(MODES)}"
                )
            if mode == EXTERNAL_MODE and not include_external:
                skipped += 1
                continue
        elif source.lstrip().startswith("$ ") or title is None:
            skipped += 1
            continue
        else:
            caption = CAPTION_MODE_RE.search(context)
            mode = CAPTION_TO_MODE[caption.group(1)] if caption else CHECK_MODE

        name = title.group(1) if title else f"snippet-{index}.fab"
        snippets.append(Snippet(name=name, mode=mode, source=source))
    return snippets, skipped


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


def run_faber(cmd: tuple[str, ...]) -> tuple[int, str, str]:
    try:
        proc = subprocess.run(
            cmd, capture_output=True, text=True, errors="replace", timeout=COMMAND_TIMEOUT_S
        )
    except subprocess.TimeoutExpired:
        return 124, "", f"timed out after {COMMAND_TIMEOUT_S}s"
    except OSError as exc:
        return 127, "", str(exc)
    return proc.returncode, proc.stdout, proc.stderr


def _faber_section_lines(source: str) -> list[str]:
    """Return only lines inside `+++ faber` / `+++ faber test` sections (or whole file if unsectioned)."""
    lines = source.splitlines()
    if not any(line.startswith("+++ ") for line in lines):
        return lines
    active = False
    kept: list[str] = []
    for line in lines:
        if line.startswith("+++ "):
            header = line[4:].strip()
            active = header == "faber" or header.startswith("faber ")
            continue
        if active:
            kept.append(line)
    return kept


def _extract_comment_lines(source: str) -> set[str]:
    comments: set[str] = set()
    for line in _faber_section_lines(source):
        stripped = line.strip()
        if stripped.startswith("#") and len(ENGLISH_COMMENT_WORDS_RE.findall(stripped)) >= 3:
            comments.add(stripped)
    return comments


ENGLISH_WORD_RE = re.compile(r"\b[A-Za-z]{2,}\b")


def _extract_prose_strings(source: str) -> set[str]:
    strings: set[str] = set()
    for line in _faber_section_lines(source):
        if line.strip().startswith("#"):
            continue
        for match in QUOTED_STRING_OR_GUILLEMET_RE.finditer(line):
            raw = match.group(0)
            if not raw.startswith('"'):
                continue
            value = raw[1:-1]
            if len(value) < 12 or "§" in value or "{" in value:
                continue
            if value.startswith(("faber:", "@", "http", "SPDX-")):
                continue
            if value.count(" ") >= 1 and len(ENGLISH_WORD_RE.findall(value)) >= 2:
                strings.add(value)
    return strings


def _extract_output_labels(source: str) -> set[str]:
    labels: set[str] = set()
    for line in _faber_section_lines(source):
        if line.strip().startswith("#"):
            continue
        for match in QUOTED_STRING_OR_GUILLEMET_RE.finditer(line):
            value = match.group(0)[1:-1]
            if "§" in value:
                labels.update(re.findall(r"(?<![\w])([A-Za-z][A-Za-z0-9_]{1,})\s*=\s*§", value))
                # Also compare prose prefixes, not just key=value labels.
                prefix = value.split("§", 1)[0].strip()
                if len(prefix) >= 4 and len(ENGLISH_WORD_RE.findall(prefix)) >= 2:
                    labels.add(prefix)
    return labels


def check_snippet_localization(page: str, snippet: Snippet, canonical_source: str) -> list[Failure]:
    """Verify a non-English snippet completed Pass-2 native-language localization."""
    if page in ("en", "examples"):
        return []

    problems: list[str] = []

    canon_comments = _extract_comment_lines(canonical_source)
    page_comments = _extract_comment_lines(snippet.source)
    untranslated_comments = sorted(canon_comments & page_comments)
    if untranslated_comments:
        problems.append(f"untranslated English comment(s): {untranslated_comments[0]!r}")

    canon_strings = _extract_prose_strings(canonical_source)
    page_strings = _extract_prose_strings(snippet.source)
    untranslated_strings = sorted(canon_strings & page_strings)
    if untranslated_strings:
        sample = ", ".join(repr(s) for s in untranslated_strings[:3])
        problems.append(f"untranslated English string(s): {sample}")

    shared_labels = SHARED_OUTPUT_LABELS.get(snippet.name, {})
    labels = sorted((_extract_output_labels(canonical_source) & _extract_output_labels(snippet.source))
                    - shared_labels.get("*", set()) - shared_labels.get(page, set()))
    if labels:
        problems.append(f"untranslated output label(s): {', '.join(labels)}")

    canon_faber = "\n".join(_faber_section_lines(canonical_source))
    page_faber = "\n".join(_faber_section_lines(snippet.source))

    # Strip `#` comments and string literals before scanning identifier occurrences.
    code_only_lines = [
        re.sub(r'"(?:\\.|[^"\\])*"|«[^»]*»|\'(?:\\.|[^\'\\])*\'', '""', line.split("#", 1)[0])
        for line in page_faber.splitlines()
    ]
    code_only = "\n".join(code_only_lines)

    canon_decls = sorted(set(CANONICAL_DECL_RE.findall(canon_faber)))
    leftover_decls = [
        name for name in canon_decls if re.search(rf"(?<![.\w]){re.escape(name)}(?![\w])", code_only)
    ]
    if leftover_decls:
        problems.append(f"untranslated canonical declaration(s): {', '.join(leftover_decls)}")

    canon_bindings = sorted(
        (set(CANONICAL_BIND_RE.findall(canon_faber)) | set(CANONICAL_PARAM_SNAKE_RE.findall(canon_faber)))
        - set(canon_decls) - SHARED_BINDINGS.get((page, snippet.name), set())
    )
    leftover_bindings = [
        name for name in canon_bindings if re.search(rf"(?<![.\w]){re.escape(name)}(?![\w])", code_only)
    ]
    if leftover_bindings:
        problems.append(f"untranslated canonical binding(s): {', '.join(leftover_bindings)}")

    if not problems:
        return []
    detail = "; ".join(problems) + f" — {LOCALIZATION_HINT}"
    return [Failure(page=page, snippet=snippet.name, step="localize", detail=detail)]


def verify_snippet(
    faber: str,
    page: str,
    snippet: Snippet,
    path: Path,
    *,
    library_home: str | None = None,
) -> list[Failure]:
    """Run `faber check --deny-warnings` plus the snippet's execution mode; stops at the first failure."""
    check_cmd: list[str] = [faber, "check", "--deny-warnings"]
    if library_home and snippet.mode == EXTERNAL_MODE:
        check_cmd.extend(["--library-home", library_home])
    check_cmd.append(str(path))

    steps: list[tuple[str, tuple[str, ...]]] = [("check --deny-warnings", tuple(check_cmd))]
    if snippet.mode == "run":
        steps.append(("run", (faber, "run", str(path))))
    elif snippet.mode == "test":
        steps.append(("test", (faber, "test", str(path))))
    elif snippet.mode == "run-cpu":
        steps.append(("run --device cpu", (faber, "run", "--device", "cpu", str(path))))

    for step, cmd in steps:
        rc, stdout, stderr = run_faber(cmd)
        # Temp paths are redacted so diagnostics read `<page>/<snippet>` like the summary does.
        output = (stdout + stderr).replace(str(path), f"{page}/{snippet.name}").rstrip()
        excerpt = diagnostic_excerpt(output)
        if rc != 0:
            detail = f"`faber {step}` exited {rc}"
        elif step == "run" and not stdout.strip():
            detail = "`faber run` produced no output"
        elif step == "test" and not TEST_OK_RE.search(stdout + stderr):
            detail = "`faber test` did not report every inline test passing"
        elif step == "run --device cpu" and KERNEL_OUTPUT not in stdout:
            detail = f"`faber run --device cpu` did not print {KERNEL_OUTPUT}"
        else:
            continue
        if excerpt:
            detail += f"\n{excerpt}"
        return [Failure(page=page, snippet=snippet.name, step=step, detail=detail)]
    return []


def verify_page(
    faber: str,
    page: str,
    snippets: list[Snippet],
    skipped: int,
    workdir: Path,
    *,
    canonical_sources: dict[str, str] | None = None,
    external_snippets: list[Snippet] | None = None,
    library_home: str | None = None,
) -> PageResult:
    """Write every snippet to `<workdir>/<page>/<name>` and verify it; flags missing execution coverage."""
    result = PageResult(page=page, skipped=skipped)
    snippet_dir = workdir / page
    snippet_dir.mkdir(parents=True, exist_ok=True)
    for snippet in snippets:
        path = snippet_dir / snippet.name
        path.write_text(snippet.source, encoding="utf-8")
        result.verified.append(f"{snippet.name}({snippet.mode})")
        result.failures.extend(verify_snippet(faber, page, snippet, path, library_home=library_home))
        if canonical_sources and snippet.name in canonical_sources:
            result.failures.extend(
                check_snippet_localization(page, snippet, canonical_sources[snippet.name])
            )
    for ext in external_snippets or ():
        if canonical_sources and ext.name in canonical_sources:
            result.failures.extend(
                check_snippet_localization(page, ext, canonical_sources[ext.name])
            )
        if library_home:
            path = snippet_dir / ext.name
            path.write_text(ext.source, encoding="utf-8")
            result.verified.append(f"{ext.name}(external)")
            result.failures.extend(verify_snippet(faber, page, ext, path, library_home=library_home))
    verified = " ".join(result.verified)
    missing = [mode for mode in EXEC_MODES if f"({mode})" not in verified]
    if missing:
        detail = f"page has no {', '.join(missing)} snippet"
        result.failures.append(Failure(page=page, snippet="*", step="coverage", detail=detail))
    return result


def example_snippets(examples_dir: Path) -> tuple[list[Snippet], int]:
    snippets: list[Snippet] = []
    skipped = 0
    for path in sorted(examples_dir.glob("*.fab")):
        mode = EXAMPLE_MODES.get(path.name, CHECK_MODE)
        if mode == EXTERNAL_MODE:
            skipped += 1
            continue
        snippets.append(
            Snippet(
                name=path.name,
                mode=mode,
                source=path.read_text(encoding="utf-8"),
            )
        )
    return snippets, skipped


def all_canonical_sources(examples_dir: Path) -> dict[str, str]:
    if not examples_dir.is_dir():
        return {}
    return {path.name: path.read_text(encoding="utf-8") for path in sorted(examples_dir.glob("*.fab"))}


def verify(
    faber: str,
    i18n_dir: Path = I18N_DIR,
    examples_dir: Path = EXAMPLES_DIR,
    locales: list[str] | None = None,
    *,
    library_home: str | None = None,
) -> tuple[list[PageResult], list[Failure]]:
    """Verify the canonical examples and every live locale page.

    Returns the per-page results and the flattened failures; when setup fails, the results are
    empty and the second element holds the setup errors.
    """
    sync_i18n = load_sync_i18n()
    live = sync_i18n.discover_live_locales(i18n_dir)
    errors: list[str] = []
    if locales:
        for code in locales:
            if code not in sync_i18n.LOCALE_BY_CODE:
                errors.append(f"unknown locale {code!r} (not registered in scripts/sync-i18n.py)")
            elif code not in live:
                errors.append(f"locale {code!r} has no live {sync_i18n.locale_page_path(i18n_dir, code)}")
        live = {code for code in locales if code in live}
    if not live and not errors:
        errors.append(
            f"no live locale pages found in {i18n_dir} (discovered via scripts/sync-i18n.py LOCALES)"
        )
    examples, skipped_examples = example_snippets(examples_dir) if examples_dir.is_dir() else ([], 0)
    canonical_map = all_canonical_sources(examples_dir)
    if not examples:
        errors.append(f"no *.fab examples found in {examples_dir}")
    if errors:
        return [], [Failure(page="*", snippet="*", step="setup", detail=error) for error in errors]

    external_examples = [
        Snippet(name=name, mode=EXTERNAL_MODE, source=src)
        for name, src in canonical_map.items()
        if EXAMPLE_MODES.get(name) == EXTERNAL_MODE
    ]

    locale_order = [loc.code for loc in sync_i18n.LOCALES]
    results: list[PageResult] = []
    with tempfile.TemporaryDirectory(prefix="faber-i18n-verify-") as tmp:
        workdir = Path(tmp)
        results.append(
            verify_page(
                faber,
                "examples",
                examples,
                skipped_examples if not library_home else 0,
                workdir,
                external_snippets=external_examples if library_home else None,
                library_home=library_home,
            )
        )
        for code in sorted(live, key=locale_order.index):
            page_path = sync_i18n.locale_page_path(i18n_dir, code)
            try:
                page_text = page_path.read_text(encoding="utf-8")
                all_snippets, base_skipped = extract_snippets(page_text, include_external=True)
            except (OSError, ValueError) as exc:
                failure = Failure(page=code, snippet="*", step="extract", detail=str(exc))
                results.append(PageResult(page=code, failures=[failure]))
                continue
            regular = [s for s in all_snippets if s.mode != EXTERNAL_MODE]
            external = [s for s in all_snippets if s.mode == EXTERNAL_MODE]
            skipped = base_skipped + (0 if library_home else len(external))
            results.append(
                verify_page(
                    faber,
                    code,
                    regular,
                    skipped,
                    workdir,
                    canonical_sources=canonical_map,
                    external_snippets=external,
                    library_home=library_home,
                )
            )
    return results, [failure for result in results for failure in result.failures]


def main(
    argv: list[str] | None = None,
    *,
    i18n_dir: Path = I18N_DIR,
    examples_dir: Path = EXAMPLES_DIR,
) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__.split("\n\n", 1)[0],
        epilog="Verifies the Faber blocks of live /examples/ pages and scripts/i18n-examples/*.fab.",
    )
    parser.add_argument(
        "--faber", default=None, help="faber binary path (default: faber on PATH, else ~/.faber/bin/faber)"
    )
    parser.add_argument("--locale", nargs="+", metavar="CODE", help="only verify these live locales")
    parser.add_argument(
        "--library-home",
        default=None,
        metavar="DIR",
        help="optional provider directory to also check data-faber-verify=\"external\" snippets",
    )
    args = parser.parse_args(argv)

    try:
        faber = resolve_faber(args.faber)
    except FileNotFoundError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    results, failures = verify(
        faber,
        i18n_dir=i18n_dir,
        examples_dir=examples_dir,
        locales=args.locale,
        library_home=args.library_home,
    )
    if not results:
        for failure in failures:
            print(f"ERROR: {failure.detail}", file=sys.stderr)
        return 2
    for result in results:
        print(result.summary())
    sys.stdout.flush()  # keep the summary ahead of the stderr diagnostics when output is captured
    if failures:
        print(f"\n{len(failures)} failing snippet(s):", file=sys.stderr)
        for failure in failures:
            print("  " + failure.format().replace("\n", "\n  "), file=sys.stderr)
        return 1
    pages = ", ".join(r.page for r in results)
    print(f"\nOK: {pages} verified against `{args.faber or DEFAULT_FABER}`")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
