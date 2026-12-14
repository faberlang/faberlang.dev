#!/usr/bin/env python3
"""Run Pass 1 (automatic `faber convert`) for /examples/ reader-locale snippets.

Zero external dependencies (stdlib Python 3.11+).

Usage:
  python3 scripts/generate-i18n.py --locale zh-Hans
  python3 scripts/generate-i18n.py --locale de fr --output-dir /tmp/i18n-gen
  python3 scripts/generate-i18n.py --all --output-dir /tmp/i18n-gen
  python3 scripts/generate-i18n.py --locale zh-Hans --example 04-math.fab --format html

Pass 1 runs `faber convert --to <locale> --stdout` over the canonical English
`scripts/i18n-examples/*.fab` files (and uses `faber lsp` via `scripts/highlight-faber.py`
when `--format html` is requested). Automatic compiler conversion translates keywords,
built-in types, and localized built-in method names, but intentionally preserves
user-defined identifiers, comments, and string literals.

Always follow Pass 1 with Pass 2 (native-language localization of user-defined
identifiers, comments, strings, and captions), re-highlight with
`python3 scripts/highlight-faber.py --rehighlight-examples`, and verify with
`python3 scripts/verify-i18n-code.py`.
"""

from __future__ import annotations

import argparse
import importlib.util
import shutil
import subprocess
import sys
from contextlib import nullcontext
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "scripts"
EXAMPLES_DIR = SCRIPTS_DIR / "i18n-examples"
DEFAULT_FABER = "faber"
HOME_FABER = Path.home() / ".faber" / "bin" / "faber"
COMMAND_TIMEOUT_S = 120


def _load_sibling(module_name: str, filename: str):
    mod = sys.modules.get(module_name)
    if mod is not None:
        return mod
    path = SCRIPTS_DIR / filename
    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = mod
    spec.loader.exec_module(mod)
    return mod


def load_sync_i18n():
    """Import scripts/sync-i18n.py for the canonical LOCALES registry."""
    return _load_sibling("sync_i18n", "sync-i18n.py")


def load_highlight_faber():
    """Import scripts/highlight-faber.py for `faber lsp` semantic highlighting."""
    return _load_sibling("highlight_faber", "highlight-faber.py")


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


def convert_example(faber: str, example_path: Path, locale: str) -> str:
    """Run `faber convert --to <locale> --stdout <example_path>`."""
    cmd = (faber, "convert", "--to", locale, "--stdout", str(example_path))
    try:
        proc = subprocess.run(
            cmd, capture_output=True, text=True, errors="replace", timeout=COMMAND_TIMEOUT_S
        )
    except subprocess.TimeoutExpired as exc:
        raise RuntimeError(f"`faber convert --to {locale}` timed out on {example_path.name}") from exc
    if proc.returncode != 0:
        detail = (proc.stderr or proc.stdout).strip()
        raise RuntimeError(
            f"`faber convert --to {locale} {example_path.name}` exited {proc.returncode}:\n{detail}"
        )
    return proc.stdout


def format_post_conversion_notice(locales: list[str], count: int) -> str:
    """Build the mandatory Pass-2 LLM localization notice printed after automatic conversion."""
    locale_list = ", ".join(locales)
    return (
        "\n"
        "================================================================================\n"
        "NOTICE: AUTOMATIC CONVERSION COMPLETE — SECOND (LLM) LOCALIZATION PASS REQUIRED\n"
        "================================================================================\n"
        f"Converted {count} snippet(s) across locale(s): {locale_list}\n"
        "\n"
        "`faber convert` only performs Pass 1 (automatic compiler surface conversion):\n"
        "keywords, built-in types, and localized built-in method names are translated,\n"
        "but user-defined identifiers, comments, string literals, and captions remain in\n"
        "English.\n"
        "\n"
        "Before publishing to `site/examples/<locale>/index.html`, run Pass 2 (an LLM or\n"
        "native-speaker localization pass) over EVERY generated snippet:\n"
        "\n"
        "  TRANSLATE (Faber accepts native-language identifiers everywhere):\n"
        "    - User-defined bindings (`let` / `mut`), parameters, and loop variables\n"
        "    - User-defined function, class, kernel, method, and field names\n"
        "    - CLI `@ option` / `@ operand` `binding` names and `main args <name>`\n"
        "    - Import aliases (`import from \"faber:console\" let <local_alias>`, etc.)\n"
        "    - Comments (`# ...`), string literals, error strings, test names, output\n"
        "      labels, `.code-caption` previews, and `03-sections.fab` explain/IR/Lean\n"
        "\n"
        "  KEEP UNTRANSLATED (compiler/library contracts without locale aliases yet):\n"
        "    - Module specifiers (`\"faber:console\"`, `\"faber:crypto\"`, `\"faber:json\"`,\n"
        "      `\"@faberlang/...\"`)\n"
        "    - Unlocalized stdlib / imported library methods & fields (`.out`, `.exp()`,\n"
        "      `.abs()`, `cos(...)`, `.nan()`, `.flatten()`, `crypto.digest<... sha256>`,\n"
        "      `json.parse`, `pagina.*`, `cf.*`)\n"
        "    - External library annotation contracts (`@ Position`, `@ Vertex`,\n"
        "      `@ Fragment`) and route URIs (`'@faberlang/cloudflare:http/request'`,\n"
        "      `'@demo/frame:inspect'`)\n"
        "    - Fixed-width numeric shorthands (`i32`, `u32`, `f64`, `cf64`, `tf32`,\n"
        "      `vf32`, `b8`, `b32`, `inf`)\n"
        "\n"
        "  FORMAT, HIGHLIGHT & VERIFY AFTER PASS 2:\n"
        "    python3 scripts/highlight-faber.py --rehighlight-site --format\n"
        "    python3 scripts/verify-i18n-code.py\n"
        "    python3 scripts/sync-i18n.py --check\n"
        "  (`highlight-faber.py --format` runs `faber format` in preserve mode and\n"
        "  highlights every `.fab` block via `faber lsp`; `verify-i18n-code.py`\n"
        "  enforces `--deny-warnings`, runtime/test/CPU checks, and flags any\n"
        "  untranslated English comments, declarations, or bindings.)\n"
        "================================================================================\n"
    )


def select_examples(examples_dir: Path, names: list[str] | None) -> list[Path]:
    all_examples = sorted(examples_dir.glob("*.fab"))
    if not names:
        return all_examples
    by_name = {p.name: p for p in all_examples}
    selected: list[Path] = []
    for name in names:
        key = name if name.endswith(".fab") else f"{name}.fab"
        if key not in by_name:
            raise FileNotFoundError(f"example not found in {examples_dir}: {name}")
        selected.append(by_name[key])
    return selected


def generate(
    faber: str,
    locales: list[str],
    *,
    examples_dir: Path = EXAMPLES_DIR,
    example_names: list[str] | None = None,
    output_dir: Path | None = None,
    output_format: str = "fab",
) -> dict[str, dict[str, str]]:
    """Convert canonical `.fab` examples for each requested locale."""
    examples = select_examples(examples_dir, example_names)
    if not examples:
        raise FileNotFoundError(f"no *.fab examples found in {examples_dir}")

    highlighter_ctx = (
        load_highlight_faber().FaberLspHighlighter(faber)
        if output_format == "html"
        else nullcontext(None)
    )

    results: dict[str, dict[str, str]] = {}
    with highlighter_ctx as highlighter:
        for locale in locales:
            locale_map: dict[str, str] = {}
            for example_path in examples:
                converted = convert_example(faber, example_path, locale)
                if output_format == "html":
                    assert highlighter is not None
                    rendered = (
                        '<pre class="code-pre"><code>'
                        + highlighter.highlight(converted, name=example_path.name)
                        + "</code></pre>\n"
                    )
                else:
                    rendered = converted
                locale_map[example_path.name] = rendered
                if output_dir is not None:
                    dest_dir = output_dir / locale
                    dest_dir.mkdir(parents=True, exist_ok=True)
                    ext_name = example_path.name + (".html" if output_format == "html" else "")
                    (dest_dir / ext_name).write_text(rendered, encoding="utf-8")
            results[locale] = locale_map
    return results


def main(
    argv: list[str] | None = None,
    *,
    examples_dir: Path = EXAMPLES_DIR,
) -> int:
    sync_i18n = load_sync_i18n()
    non_en_locales = [loc.code for loc in sync_i18n.LOCALES if loc.code != "en"]

    parser = argparse.ArgumentParser(
        description=__doc__.split("\n\n", 1)[0],
        epilog="Runs Pass 1 (`faber convert`) and prints the Pass-2 native-language localization checklist.",
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--locale", nargs="+", metavar="CODE", help="target non-English locale code(s)")
    group.add_argument("--all", action="store_true", help="convert all registered non-English locales")
    parser.add_argument(
        "--example", nargs="+", metavar="NAME", help="only convert these canonical example filename(s)"
    )
    parser.add_argument(
        "--faber", default=None, help="faber binary path (default: faber on PATH, else ~/.faber/bin/faber)"
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=None,
        help="write converted files to <DIR>/<locale>/<example> instead of stdout",
    )
    parser.add_argument(
        "--format",
        choices=("fab", "html"),
        default="fab",
        help="emit raw `.fab` source (default) or `faber lsp`-highlighted `<pre><code>` HTML",
    )
    parser.add_argument(
        "--no-notice",
        action="store_true",
        help="suppress the post-conversion Pass-2 localization notice on stderr",
    )
    args = parser.parse_args(argv)

    if args.all:
        locales = non_en_locales
    else:
        invalid = [code for code in args.locale if code not in sync_i18n.LOCALE_BY_CODE or code == "en"]
        if invalid:
            print(
                f"ERROR: invalid target locale(s): {', '.join(invalid)} "
                f"(expected one of: {', '.join(non_en_locales)})",
                file=sys.stderr,
            )
            return 2
        locales = args.locale

    try:
        faber = resolve_faber(args.faber)
        results = generate(
            faber,
            locales,
            examples_dir=examples_dir,
            example_names=args.example,
            output_dir=args.output_dir,
            output_format=args.format,
        )
    except (FileNotFoundError, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    total = sum(len(files) for files in results.values())
    if args.output_dir is None:
        for locale, files in results.items():
            for name, content in files.items():
                print(f"=== {locale}/{name} ===")
                print(content, end="" if content.endswith("\n") else "\n")
    else:
        print(f"Wrote {total} converted snippet(s) under {args.output_dir} ({', '.join(locales)}).")

    if not args.no_notice:
        sys.stdout.flush()
        print(format_post_conversion_notice(locales, total), file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
