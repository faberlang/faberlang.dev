#!/usr/bin/env python3
"""Run Pass 1 (automatic `faber convert`) for /examples/ reader-locale snippets.

Zero external dependencies (stdlib Python 3.11+).

Usage:
  python3 scripts/generate-i18n.py --locale zh-Hans
  python3 scripts/generate-i18n.py --locale de fr --output-dir /tmp/i18n-gen
  python3 scripts/generate-i18n.py --all --output-dir /tmp/i18n-gen
  python3 scripts/generate-i18n.py --locale zh-Hans --example 04-math.fab --format html

Pass 1 runs `faber convert --to <locale> --stdout` over the canonical English
`scripts/i18n-examples/*.fab` files. Automatic compiler conversion translates
keywords, built-in types, and localized built-in method names, but intentionally
preserves user-defined identifiers, comments, and string literals.

Always follow Pass 1 with Pass 2 (native-language localization of user-defined
identifiers, comments, strings, and captions), then verify with
`python3 scripts/verify-i18n-code.py`.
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
EXAMPLES_DIR = SCRIPTS_DIR / "i18n-examples"
DEFAULT_FABER = "faber"
HOME_FABER = Path.home() / ".faber" / "bin" / "faber"
COMMAND_TIMEOUT_S = 120

FIXED_TYPES: frozenset[str] = frozenset({
    "i8", "i16", "i32", "i64", "i128", "i256", "i512",
    "u8", "u16", "u32", "u64", "u128", "u256", "u512",
    "f16", "bf16", "f32", "f64", "cf32", "cf64", "d64",
    "b8", "b16", "b32", "b64", "b128", "b256", "b512",
    "tf32", "tf64", "vf32", "vf64", "inf", "json", "Int",
})

LEAN_KEYWORDS: frozenset[str] = frozenset({
    "def", "theorem", "by", "unfold", "omega", "example", "lemma",
})

OPERATORS: tuple[str, ...] = (
    "←", "↤", "→", "⇥", "⊥", "⇇", "≡", "≢", "≺", "≻", "≼", "≽",
    "≤", "≥", "≈", "≉", "≅", "≇", "√", "∛", "∜", "÷", "⊔", "⊓",
    "⌊", "⌋", "⌈", "⌉", "∑", "∏", "∀", "∃", "⋅", "⊺", "⊙", "⊑",
    "⊏", "⊐", "⊒", "∈", "∉", "⊂", "⊆", "⊃", "⊇", "…", "‥", "∴",
    "↦", "↑", "↓", "⁇", "ⅈ", "¬", "∼", "@",
)

OP_RE = re.compile("|".join(re.escape(op) for op in OPERATORS))
TOKEN_RE = re.compile(
    r"(?P<str>\"(?:\\.|[^\"\\])*\"|«[^»]*»|'(?:\\.|[^'\\])*')"
    r"|(?P<num>\b0x[0-9A-Fa-f]+\b|\b\d+(?:\.\d+)?(?:e[+-]?\d+)?\b|π|∞)"
    r"|(?P<op>" + "|".join(re.escape(op) for op in OPERATORS) + r")"
    r"|(?P<word>[^\W\d_][\w\u0300-\u036F\u0900-\u097F\u0E00-\u0E7F\u0590-\u05FF\u0600-\u06FF\u4E00-\u9FFF\u3400-\u4DBF\u00C0-\u024F\u1E00-\u1EFF]*)",
    re.U,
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


def load_locale_vocab(faber: str, locale: str) -> tuple[frozenset[str], frozenset[str]]:
    """Query `faber explain --locale <locale> --export` for keyword and type token sets."""
    cmd = (faber, "explain", "--locale", locale, "--export")
    try:
        proc = subprocess.run(
            cmd, capture_output=True, text=True, errors="replace", timeout=COMMAND_TIMEOUT_S
        )
    except (subprocess.TimeoutExpired, OSError):
        return frozenset(), FIXED_TYPES
    if proc.returncode != 0:
        return frozenset(), FIXED_TYPES
    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError:
        return frozenset(), FIXED_TYPES

    keywords: set[str] = set()
    types: set[str] = set(FIXED_TYPES)
    word_only = re.compile(
        r"^[^\W\d_][\w\u0300-\u036F\u0900-\u097F\u0E00-\u0E7F\u0590-\u05FF\u0600-\u06FF\u4E00-\u9FFF\u3400-\u4DBF\u00C0-\u024F\u1E00-\u1EFF]*$",
        re.U,
    )
    for entry in data.get("entries", []):
        term = entry.get("term", "")
        if not isinstance(term, str) or not word_only.match(term):
            continue
        kind = entry.get("kind", "")
        category = entry.get("category", "")
        if kind == "type" or category == "type":
            types.add(term)
        elif kind in ("keyword", "annotation", "modifier", "literal", "conversion", "operator", "concept"):
            keywords.add(term)
    # Include quoted single-word terminals from the live grammar projection.
    grammar_blob = json.dumps(data.get("grammar", ""), ensure_ascii=False)
    for m in re.finditer(r"'([^'\\]{1,32})'", grammar_blob):
        tok = m.group(1)
        if word_only.match(tok) and tok not in types:
            keywords.add(tok)
    # Remove any accidental English identifier collisions on non-English locales.
    if locale != "en":
        keywords -= {"alias", "faber", "half", "total", "note", "line", "name", "page", "unit"}
    return frozenset(keywords), frozenset(types)


def highlight_faber_line(
    line: str,
    section: str,
    keywords: frozenset[str],
    types: frozenset[str],
) -> str:
    """Syntax-highlight one line of a `.fab` document using `silicon.css` token spans."""
    if line.startswith("+++ "):
        return f'<span class="tok-kw">{html.escape(line)}</span>'
    if section in ("license", "latex", "text", "sexp"):
        return html.escape(line)
    if section == "toml":
        if "=" in line:
            lhs, rhs = line.split("=", 1)
            return (
                f"{html.escape(lhs)}"
                f'<span class="tok-op">=</span>'
                f"{highlight_faber_line(rhs, 'faber', frozenset(), frozenset())}"
            )
        return html.escape(line)

    # Split trailing `#` comment outside quotes for faber sections.
    code_part = line
    comment_part = ""
    if section == "faber":
        in_str: str | None = None
        escaped = False
        for i, ch in enumerate(line):
            if escaped:
                escaped = False
                continue
            if in_str == '"' and ch == "\\":
                escaped = True
                continue
            if in_str is None:
                if ch in ('"', "'"):
                    in_str = ch
                elif ch == "«":
                    in_str = "«"
                elif ch == "#":
                    code_part, comment_part = line[:i], line[i:]
                    break
            else:
                if (in_str == "«" and ch == "»") or (in_str in ('"', "'") and ch == in_str):
                    in_str = None

    active_kw = LEAN_KEYWORDS if section == "lean" else keywords
    active_ty = frozenset({"Int"}) if section == "lean" else types

    out: list[str] = []
    pos = 0
    for match in TOKEN_RE.finditer(code_part):
        if match.start() > pos:
            out.append(html.escape(code_part[pos:match.start()]))
        tok = match.group(0)
        esc = html.escape(tok)
        kind = match.lastgroup
        if kind == "str":
            out.append(f'<span class="tok-str">{esc}</span>')
        elif kind == "num":
            out.append(f'<span class="tok-num">{esc}</span>')
        elif kind == "op":
            out.append(f'<span class="tok-op">{esc}</span>')
        elif kind == "word":
            prev_ch = code_part[match.start() - 1] if match.start() > 0 else ""
            if tok in active_ty and prev_ch != ".":
                out.append(f'<span class="tok-ty">{esc}</span>')
            elif tok in active_kw and prev_ch != ".":
                out.append(f'<span class="tok-kw">{esc}</span>')
            else:
                out.append(esc)
        pos = match.end()
    if pos < len(code_part):
        out.append(html.escape(code_part[pos:]))
    if comment_part:
        out.append(f'<span class="tok-cm">{html.escape(comment_part)}</span>')
    return "".join(out)


def highlight_faber(
    source: str,
    keywords: frozenset[str],
    types: frozenset[str],
) -> str:
    """Syntax-highlight a complete `.fab` source document into HTML spans."""
    section = "faber"
    rendered: list[str] = []
    for line in source.rstrip("\n").splitlines():
        if line.startswith("+++ "):
            header = line[4:].strip().split()
            section = header[0] if header else "faber"
            rendered.append(f'<span class="tok-kw">{html.escape(line)}</span>')
        else:
            rendered.append(highlight_faber_line(line, section, keywords, types))
    return "\n".join(rendered)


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
        "  VERIFY AFTER PASS 2:\n"
        "    python3 scripts/verify-i18n-code.py\n"
        "    python3 scripts/sync-i18n.py --check\n"
        "  (`verify-i18n-code.py` enforces `--deny-warnings`, runtime/test/CPU checks,\n"
        "  and flags any untranslated English comments, declarations, or bindings.)\n"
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

    results: dict[str, dict[str, str]] = {}
    for locale in locales:
        vocab: tuple[frozenset[str], frozenset[str]] | None = None
        if output_format == "html":
            vocab = load_locale_vocab(faber, locale)
        locale_map: dict[str, str] = {}
        for example_path in examples:
            converted = convert_example(faber, example_path, locale)
            if output_format == "html":
                assert vocab is not None
                rendered = (
                    '<pre class="code-pre"><code>'
                    + highlight_faber(converted, vocab[0], vocab[1])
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
        help="emit raw `.fab` source (default) or syntax-highlighted `<pre><code>` HTML",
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
