"""Apply the site's checked English reference corrections to the matching release only.

The compiler supplies the registry, grammar, chapter ordering and LaTeX. The
agent pages carry the reviewed syntax, examples, and (where the release text
disagrees with execution) a Usage section shared by both human formats.
"""
from __future__ import annotations

import re
from pathlib import Path

REFERENCE = Path(__file__).resolve().parents[1] / "site/agents/reference"


def apply_reference_edits(export: dict, reference: Path = REFERENCE) -> None:
    if (export["version"], export["locale"]) != ("1.45.0", "en"):
        return
    for entry in export["entries"]:
        slug = entry["slug"]
        if not re.fullmatch(r"[a-z0-9-]+", slug):
            raise ValueError(f"Invalid reference slug: {slug!r}")
        text = (reference / f"{slug}.md").read_text(encoding="utf-8")
        header, sep, content = text.partition("\n## Syntax\n")
        title, summary, _ = header.strip().split("\n\n", 2)
        syntax = re.match(r"\s*```\n(.+?)\n```\n", content, re.S)
        example = re.search(r"\n## Example\n\n(.*?```fab\n.*?\n```)(?:\n|$)", content, re.S)
        if not sep or title != "# " + entry["term"] or not syntax or not example:
            raise ValueError(f"Malformed 1.45.0 reference page: {slug}")
        entry["summary"] = summary
        entry["syntax"] = syntax.group(1)
        entry["body"] = example.group(1) + "\n"
        usage = re.search(r"\n## Usage\n\n(.*?)\n## ", content, re.S)
        if usage:
            entry["usage_md"] = usage.group(1).strip()
        # Several legacy glyph records in the binary inherit unrelated rules.
        # Their pages explain the spelling without claiming a grammar rule.
        if "\n## Grammar\n" not in content:
            entry["grammar_rules"] = []


def edit_chapter(version: str, skill: str, filename: str, text: str) -> str:
    if version != "1.45.0":
        return text
    if (skill, filename) == ("faber", "IDIOMS.md"):
        return text.replace(
            "Every example here passes `faber check` (and runnable examples pass `faber run`), "
            "and every proposed rewrite should be checked with the installed compiler before it is recommended.",
            "Positive examples pass `faber check`. Examples marked `reject` demonstrate the indicated "
            "diagnostic. Check proposed rewrites with the installed compiler.",
        )
    if (skill, filename) == ("faber", "README.md"):
        return text.replace(
            "The clearest case of a value with no width until it is stored is `π`. "
            "It is an exact real, rounded once, into whatever stores it:",
            "The compiler supplies a finite decimal approximation of `π`. "
            "The destination determines the stored precision:",
        )
    if skill == "faber-norma":
        return (text.replace("User-facing modules (26)", "Selected application modules")
                .replace("`websocket`, `db`, `machine`", "`websocket`, `channel`, `db`, `machine`")
                .replace("also lists 9 compiler-tooling namespaces", "also lists compiler-tooling namespaces")
                .replace("ordinary applications only need the 26 user-facing modules above",
                         "the table above focuses on application code")
                .replace("9 compiler/IR/emitter namespaces for tooling alongside the 26 user-facing modules",
                         "Compiler and emitter modules support tools that process Faber programs"))
    return text
