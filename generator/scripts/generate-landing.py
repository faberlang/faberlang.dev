#!/usr/bin/env python3
"""
generate-landing.py — Generate the Faber landing page at /.

The page answers "what is this?" before anything else, in this order:

    1. claim + the agent pass: the one install call to action is a link a
       human hands to a model (/install.md), with copy buttons
    2. the one program, in every reader locale, with its real output
    3. locale strip: English docs and per-language reader-pack mappings
    4. GPU kernels and typed tensors: one kernel + tensor program compiled
       straight to Apple Metal MSL and NVIDIA PTX, plus CPU & Metal run output
       and capability highlights (tensors, KIR, Gradus autograd, Proof/Demos)
    5. why it suits models: mechanical grammar, explicit types, math operators
    6. libraries & benchmarks (Norma, Gradus, Proof, Demos, Tela, Triga)
    7. the grammar, sized from the generated EBNF
    8. native execution & optional targets: Cranelift native + GPU backends
       first, optional source backends below, parsed from `faber targets`
    9. where to go; machine surfaces

Theme: the "instrument" theme at full intensity (generator/www/speculum.css,
section 14 frame + section 16 landing). The frame furniture is shared with
generate-portal.py; the two scripts duplicate the small head/HUD/ticker
helpers on purpose rather than import across hyphenated script names.

Every code panel is compiler output captured by capture-landing-panels.sh —
never hand-authored. Run that script after a compiler or reader-pack change,
then rebuild. Counts (grammar productions, targets), the release version,
platforms and license, and the target capability table are read from their
sources at generation time so they cannot drift. Every ticker item is one of
those derived facts or a plain true statement about the page.

CLI:
    generate-landing.py <output.html> [--landing path] [--ebnf path]
                        [--css /speculum.css]
"""

from __future__ import annotations

import argparse
import html as html_mod
import re
from pathlib import Path

# The agent pass is shared with the Start page (inject-pass.py).
from agent_pass import load_pass_strings, read_release, render_pass
from site_assets import experimental_banner_html

# Reader-pack axis. Order is the argument: English reader surface, canonical
# Latin, then the human packs. `site` is the docs home the locale strip links
# to; language doors lead to mapping pages, with English leading to the docs.
LOCALES: list[dict[str, str]] = [
    {"id": "en", "name": "English", "code": "en", "script": "", "site": "en-US",
     "note": "English reader surface — the base spelling for everyday source"},
    {"id": "la", "name": "Latin", "code": "la", "script": "", "site": "la",
     "note": "Latin — the classical surface the language is named for"},
    {"id": "ar", "name": "العربية", "code": "ar", "script": "ar", "site": "ar",
     "note": "Arabic — right-to-left, bidi isolated", "rtl": "1"},
    {"id": "de", "name": "Deutsch", "code": "de", "script": "", "site": "de",
     "note": "German"},
    {"id": "es", "name": "Español", "code": "es", "script": "", "site": "es",
     "note": "Spanish"},
    {"id": "fr", "name": "Français", "code": "fr", "script": "", "site": "fr",
     "note": "French"},
    {"id": "hi", "name": "हिन्दी", "code": "hi", "script": "hi", "site": "hi",
     "note": "Hindi — Devanagari"},
    {"id": "pt-BR", "name": "Português", "code": "pt-BR", "script": "", "site": "pt-BR",
     "note": "Brazilian Portuguese"},
    {"id": "ru", "name": "Русский", "code": "ru", "script": "", "site": "ru",
     "note": "Russian — Cyrillic"},
    {"id": "th-TH", "name": "ภาษาไทย", "code": "th-TH", "script": "th", "site": "th-TH",
     "note": "Thai — spaceless script"},
    {"id": "vi", "name": "Tiếng Việt", "code": "vi", "script": "", "site": "vi",
     "note": "Vietnamese"},
    {"id": "zh-Hans", "name": "简体中文", "code": "zh-Hans", "script": "zh", "site": "zh-Hans",
     "note": "Simplified Chinese"},
    {"id": "zh-Hant", "name": "繁體中文", "code": "zh-Hant", "script": "zh", "site": "zh-Hant",
     "note": "Traditional Chinese"},
]

# GPU kernel targets shown as live KIR emission on the landing page.
KERNEL_TARGETS: list[dict[str, str]] = [
    {"id": "metal-text", "name": "Metal (MSL)", "hint": "metal-text",
     "note": "Apple Silicon MSL shader lowered directly from KIR; executes in-process via faber run --device metal"},
    {"id": "ptx-text", "name": "CUDA (PTX)", "hint": "ptx-text",
     "note": "NVIDIA PTX lowered directly from KIR — zero nvcc, CUDA SDK, or cuBLAS; executes via faber run --device cuda"},
]

# Capability table rows: (target id in `faber targets`, display name, what it is).
# The yes/no cells come from the toolchain (`faber 1.32.0 targets`).
CAPABILITY_GROUPS: list[tuple[str, list[tuple[str, str, str]]]] = [
    ("Native execution & GPU backends", [
        ("clif", "Cranelift native", "Default `faber build` native executable and default `faber run` / `faber test` JIT (`clif-jit`)."),
        ("metal-text", "Metal (Apple GPU)", "MSL shader source (`-t metal-text`) and in-process Apple Silicon GPU execution (`--device metal`)."),
        ("wgsl-text", "WGSL (WebGPU)", "WebGPU compute shader source lowered from MIR."),
        ("stablehlo", "StableHLO", "AIR-backed StableHLO MLIR text for tensor graphs."),
        ("wasm-text", "WebAssembly", "Package-aware WAT module set and link manifest (`faber build -t wasm`)."),
    ]),
    ("Optional source backends", [
        ("c", "C", "Readable C11 units linked into a native binary with the host C compiler."),
        ("rust", "Rust", "Cargo package emission via `faber build -t rust`."),
        ("ts", "TypeScript", "Node package emission (`faber build -t ts`, `faber run --target ts`)."),
        ("go", "Go", "Go module emission (`faber build -t go`, `faber run --target go`)."),
        ("swift", "Swift", "Single-file emission and execution (`faber run --target swift`)."),
        ("python", "Python", "Single-file emission and execution (`faber run --target python`)."),
        ("haskell", "Haskell", "Single-file source emission."),
    ]),
    ("Portable package images", [
        ("fhir", "FHIR", "A portable analyzed-HIR package envelope (`faber build -t fhir`)."),
    ]),
]

# Libraries: honest one-line status, verified against each repo's own README /
# AGENTS.md / source. Status wording is deliberately plain.
LIBRARIES: list[dict[str, str]] = [
    {"name": "Norma", "href": "/en-US/libraries/norma.html", "status": "the standard library",
     "desc": "The embedded standard library: console, text, JSON, TOML, CSV, SQLite, "
             "files, HTTP, WebSockets, time, crypto, math and tensors, imported as <code>norma:*</code>."},
    {"name": "Gradus", "href": "/en-US/libraries/gradus.html", "status": "autograd and ML",
     "desc": "Automatic differentiation, losses, optimizers, LoRA fine-tuning, 39 quantization "
             "formats and neural-network primitives written in pure Faber."},
    {"name": "Proof", "href": "/en-US/libraries/proof.html", "status": "benchmarks and workloads",
     "desc": "Public benchmark and simulation suite: 10 physics simulations, SmolLM2 inference "
             "and training ladders, stencils, and cross-target performance suites."},
    {"name": "Demos", "href": "/en-US/libraries/demos.html", "status": "hardware showcases",
     "desc": "Self-contained, reproducible GPU demonstrations compiled straight from .fab to "
             "PTX on 1× and 8× NVIDIA B300 hardware with metered receipts and costs."},
    {"name": "Tela", "href": "/en-US/libraries/tela.html", "status": "early; UI and view protocol",
     "desc": "Typed HTML and SVG view values with fail-closed validation and deterministic "
             "HTML and CSS output. The static renderer comes first."},
    {"name": "Triga", "href": "/en-US/libraries/triga.html", "status": "optional; scene graph and geometry",
     "desc": "Optional three.js-shaped scene graph, materials and geometry contracts written in Faber."},
]


def esc(s: str) -> str:
    return html_mod.escape(s)


def favicon_href(gen: Path) -> str:
    from site_assets import FAVICON_HREF
    return FAVICON_HREF


def ticker(items: list[str]) -> str:
    """Bottom ticker: mono facts separated by accent squares, the group twice
    so the marquee loops. Decorative for assistive tech (aria-hidden)."""
    group = ('<div class="ticker-group">'
             + "<i></i>".join(f"<span>{esc(i)}</span>" for i in items)
             + "<i></i></div>")
    return f'<div class="ticker"><div class="ticker-track">{group}{group}</div></div>'


def hud(label: str, facts: list[str]) -> str:
    """Grain, four registration marks, corner labels, tick ruler, ticker."""
    return f"""\
<div class="grain" aria-hidden="true"></div>
<div class="hud" aria-hidden="true">
  <i class="c tl"></i><i class="c tr"></i><i class="c bl"></i><i class="c br"></i>
  <span class="lbl l1">{esc(label)}</span><span class="lbl l2" id="hud-clock">UTC --:--:--</span>
  <i class="ruler"></i>
  {ticker(facts)}
</div>
"""


def assert_no_external_requests(page: str, name: str) -> None:
    """The ticker says "zero external requests". Make that true by construction:
    no script, image or stylesheet may point off-site."""
    bad = re.findall(r'<(?:script|img)\b[^>]*\bsrc="https?://[^"]*"', page)
    bad += re.findall(r'<link\b[^>]*\brel="(?:stylesheet|preconnect|preload)"[^>]*\bhref="https?://[^"]*"', page)
    if bad:
        raise SystemExit(f"{name}: external request found: {bad[0]}")


def ebnf_productions(path: Path) -> int:
    """Count grammar productions in the generated EBNF so the page's size claim
    is read from the grammar, not typed in."""
    text = path.read_text(encoding="utf-8")
    return len(re.findall(r"^# \[\d+\] ", text, re.M))


def read_targets(path: Path) -> dict[str, dict[str, str]]:
    """Parse `faber targets` rows: `key available=yes check=yes build=yes ...`."""
    out: dict[str, dict[str, str]] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        key, _, rest = line.partition(" ")
        row = {m.group(1): m.group(2) for m in re.finditer(r"(\w+)=(\S+)", rest.split(" note=")[0])}
        if key and row:
            out[key] = row
    return out


def yn(v: str | None) -> str:
    """A measured cell: `yes` (st-ok) or an em dash (st-defer). The word or
    dash stays; colour only reinforces it."""
    if v == "yes":
        return '<td class="st-ok">yes</td>'
    return '<td class="st-defer">—</td>'


def capability_table(targets: dict[str, dict[str, str]]) -> str:
    rows = ""
    for group, items in CAPABILITY_GROUPS:
        rows += f'        <tr class="fl-cap-group"><th colspan="5" scope="colgroup">{esc(group)}</th></tr>\n'
        for tid, name, sentence in items:
            t = targets.get(tid)
            if t is None or t.get("available") != "yes":
                raise SystemExit(f"capability table: `{tid}` is not an available target in `faber targets`")
            rows += (
                f'        <tr><td><strong>{esc(name)}</strong></td>'
                f'{yn(t.get("build"))}{yn(t.get("package"))}'
                f'{yn(t.get("run"))}<td>{esc(sentence)}</td></tr>\n'
            )
    return f"""\
    <div class="fl-cap-wrap">
    <table class="fl-cap">
      <caption>What each target does today. The first three columns are read from <code>faber targets</code>.</caption>
      <thead><tr><th>Target</th><th>Emits</th><th>Package</th><th>Runs</th><th>In practice</th></tr></thead>
      <tbody>
{rows}      </tbody>
    </table>
    </div>
"""


def demo_tabs(*, root_id: str, file_label: str, tablist_label: str,
              panels: list[dict[str, str]]) -> str:
    tabs = bodies = ""
    for i, p in enumerate(panels):
        pid = f"{root_id}-p-{p['id']}"
        tabs += (
            f'    <button class="fdt-tab" role="tab" id="{root_id}-t-{p["id"]}" '
            f'data-panel="{pid}" data-name="{p["name"]}" aria-controls="{pid}" '
            f'title="{p["hint"]}" '
            f'aria-selected="{"true" if i == 0 else "false"}" '
            f'tabindex="{"0" if i == 0 else "-1"}">{p["tab"]}</button>\n'
        )
        bodies += (
            f'    <div class="fdt-panel{" active" if i == 0 else ""}" id="{pid}" '
            f'role="tabpanel" aria-labelledby="{root_id}-t-{p["id"]}">'
            f'<div class="fdt-panel-label">{p["label"]}</div>'
            f'<pre{p.get("script_class", "")}{p.get("dir", "")}>'
            f'<code class="lang-{p["lang"]}">{p["code"]}</code></pre></div>\n'
        )
    return f"""\
  <div class="faber-demo-tabs fdt-hero" data-fdt>
    <div class="fdt-bar">
      <span class="fdt-mark" aria-hidden="true">←</span>
      <span class="fdt-file">{file_label}</span>
      <button class="fdt-copy" type="button">Copy</button>
    </div>
    <div class="fdt-tabs" role="tablist" aria-label="{tablist_label}">
{tabs}    </div>
{bodies}  </div>
"""


def build_locale_panels(d: Path) -> list[dict[str, str]]:
    panels = []
    for loc in LOCALES:
        f = d / "locales" / f"{loc['id']}.fab"
        if not f.is_file():
            raise SystemExit(f"missing locale panel {f}; run capture-landing-panels.sh")
        name = (f'<span class="{loc["script"]}">{esc(loc["name"])}</span>'
                if loc["script"] else esc(loc["name"]))
        panels.append({
            "id": esc(loc["id"]), "name": esc(loc["name"]),
            "tab": name, "hint": esc(loc["code"]),
            "label": f'<code>faber convert --to {esc(loc["code"])}</code> '
                     f'<span class="fdt-note">— {esc(loc["note"])}</span>',
            "code": esc(f.read_text(encoding="utf-8").strip()),
            # The panel names its own reader locale so highlight-code.py paints
            # each pack in its own spellings; the landing page is locale-less at
            # the site root and has no page locale to inherit.
            "lang": f'faber locale={esc(loc["code"])}',
            "script_class": f' class="{loc["script"]}"' if loc["script"] else "",
            "dir": ' dir="rtl"' if loc.get("rtl") else "",
        })
    return panels


def build_kernel_panels(d: Path) -> list[dict[str, str]]:
    panels = []
    for t in KERNEL_TARGETS:
        f = d / "kernel" / f"out.{t['id']}.txt"
        if not f.is_file():
            raise SystemExit(f"missing kernel panel {f}; run capture-landing-panels.sh")
        body = f.read_text(encoding="utf-8").strip()
        panels.append({
            "id": esc(t["id"]), "name": esc(t["name"]),
            "tab": esc(t["name"]), "hint": esc(t["hint"]),
            "label": f'<code>faber emit --target {esc(t["id"])} affine_relu.fab</code> '
                     f'<span class="fdt-note">— {esc(t["note"])}</span>',
            "code": esc(body),
            "lang": esc(t["id"]),
        })
    return panels


def locale_strip() -> str:
    tiles = ""
    for loc in LOCALES:
        if not loc["site"]:
            continue
        script = f' class="{loc["script"]}"' if loc["script"] else ""
        rtl = ' dir="rtl"' if loc.get("rtl") else ""
        href = ("/en-US/" if loc["id"] == "en" else
                f'/en-US/language/locales/{loc["id"]}.html')
        tiles += (
            f'      <a class="fl-loc" href="{href}" hreflang="{esc(loc["code"])}" '
            f'lang="{esc(loc["code"])}">'
            f'<span class="fl-loc-name"><span{script}{rtl}>{esc(loc["name"])}</span></span>'
            f'<span class="fl-loc-code">{esc(loc["code"])}</span></a>\n'
        )
    return f'    <div class="fl-locs" role="list" aria-label="Documentation by language">\n{tiles}    </div>\n'


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("output", type=Path)
    ap.add_argument("--landing", type=Path, default=None)
    ap.add_argument("--ebnf", type=Path, default=None)
    ap.add_argument("--css", type=str, default="/speculum.css")
    args = ap.parse_args()

    gen = Path(__file__).resolve().parent.parent
    args.landing = args.landing or gen / "landing"
    import upstream

    args.ebnf = args.ebnf or upstream.radix_root() / "grammar" / "EBNF.md"

    productions = ebnf_productions(args.ebnf)
    targets = read_targets(args.landing / "targets" / "faber-targets.txt")
    locale_panels = build_locale_panels(args.landing)
    kernel_panels = build_kernel_panels(args.landing)
    program_out = (args.landing / "program.out.txt").read_text(encoding="utf-8").strip()
    kernel_fab = (args.landing / "kernel" / "affine_relu.fab").read_text(encoding="utf-8").strip()
    kernel_out = (args.landing / "kernel" / "run.out.txt").read_text(encoding="utf-8").strip()

    read_tabs = demo_tabs(
        root_id="fl-loc", file_label="main.fab · reader locale",
        tablist_label="Reader locale", panels=locale_panels)
    kernel_tabs = demo_tabs(
        root_id="fl-gpu", file_label="affine_relu.fab → GPU IR (KIR)",
        tablist_label="GPU backend output", panels=kernel_panels)

    libs = "".join(
        f"""\
      <a class="fl-lib" href="{l['href']}">
        <strong>{esc(l['name'])}</strong>
        <em>{esc(l['status'])}</em>
        <span>{l['desc']}</span>
      </a>
""" for l in LIBRARIES)

    repo = gen.parent
    release = read_release(repo)
    icon = favicon_href(gen)
    n_targets = sum(1 for k, t in targets.items() if t.get("available") == "yes" and k != "device-runtime")

    # Ticker: every item is derived at generation time or a plain true
    # statement about this page. No invented numbers.
    facts = [
        f"Faber {release['version']}",
        str(release["license"]),
        f"{len(LOCALES)} reader locales",
        f"{n_targets} targets",
        f"{productions} grammar productions",
        "No accounts",
        "Experimental through version 1",
        "System fonts · zero external requests",
    ]

    title = "Faber Romanus — typed tensors, native GPU kernels, and 13 reader locales"
    desc = ("Faber Romanus is a statically typed systems and compute language with first-class "
            "shaped tensors, native GPU kernels compiled straight to Apple Metal and NVIDIA PTX, "
            "compiler autograd, native Cranelift execution, and thirteen reader-pack surfaces.")

    pass_html = render_pass(
        load_pass_strings("en-US"), release,
        hint_html="""<p class="hint">Your model reads that file, downloads the current release for
      your machine, verifies its checksum, installs the <code>faber</code> command, and runs
      <code>faber check</code> on a hello program. It all happens on your machine.</p>""")

    html = f"""\
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#0a0c0f" media="(prefers-color-scheme: dark)">
<meta name="theme-color" content="#e8e5db" media="(prefers-color-scheme: light)">
<link rel="icon" href="{icon}">
<link rel="canonical" href="https://faberlang.dev/">
<link rel="alternate" hreflang="x-default" href="https://faberlang.dev/">
<link rel="stylesheet" href="{esc(args.css)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://faberlang.dev/">
<meta name="twitter:card" content="summary">
</head>
<body class="landing">
<a class="skip-link" href="#top">Skip to content</a>
{hud(f"Faber · {release['version']}", facts)}
<header class="site-top">
  <a class="site-brand" href="/" aria-label="Faber home"><span class="site-brand-mark" aria-hidden="true">←</span><span>Faber</span></a>
  <nav class="site-nav" aria-label="Primary">
    <a href="/en-US/">Docs</a>
    <a href="/en-US/language/tensor-compute.html">Tensors &amp; GPU</a>
    <a href="/en-US/language/">Language</a>
    <a href="/en-US/reference/grammar.html">Grammar</a>
    <a href="/en-US/libraries/">Libraries</a>
    <a href="https://github.com/faberlang">GitHub ↗</a>
    <a href="/porta/">All languages</a>
  </nav>
</header>

{experimental_banner_html()}
<main class="fl-wrap" id="top">

  <section class="fl-hero" aria-label="Faber">
    <div class="fl-claim">
      <p class="kicker live"><i class="sq" aria-hidden="true"></i>Typed tensors · native GPU kernels · 13 reader locales · MIT OR Apache-2.0</p>
      <h1 class="hook">Written by models,<br>read in your language.</h1>
      <div class="rule" aria-hidden="true"></div>
      <p class="subhook">
        Faber Romanus is a statically typed systems and compute language built
        with first-class shaped tensors, native GPU kernels, automatic
        differentiation, and a mechanical grammar. One ~30&nbsp;MB binary runs
        code natively via Cranelift, compiles kernels straight to Apple Metal
        and NVIDIA PTX with no <code>nvcc</code> or framework glue, and renders
        the same source in thirteen reader-pack surfaces.
      </p>
      <p class="fl-no-model">
        No model? <a href="/en-US/start/#without-a-model">Install and run it yourself</a>
        with one command.
      </p>
    </div>

{pass_html}
    <p class="fl-open-source">
      The compiler front end, Cranelift and C codegens, standard library, and
      grammar are open source under <strong>MIT OR Apache-2.0</strong>. The
      official release also carries additional code generators that are not in
      the public source. Faber is experimental through version 1.
    </p>
  </section>

  <section class="fl-demo" aria-label="The program">
{read_tabs}    <div class="term fl-out brackets" role="group" aria-label="Output">
      <div class="term-bar">Output</div>
<pre><span class="p">$ </span>faber run
{esc(program_out)}</pre>
    </div>
    <p class="fl-note">
      One program, thirteen readings. Every tab is the compiler’s own rendering
      (<code>faber convert</code>), and each one runs. Keywords, types and
      diagnostics change; identifiers and string literals do not.
    </p>
  </section>

  <section class="fl-proof" id="languages">
    <div class="fl-proof-head">
      <p class="kicker"><i class="sq" aria-hidden="true"></i>Reader locales</p>
      <h2>Start in your own language</h2>
      <p>
        People should not need English to use a model for code, or to read what
        the model wrote. English is the maintained documentation tree; each reader locale has a
        mapping page, and source is written the same way: one reader locale per
        file, sealed against the others, so a Thai file contains Thai keywords
        and nothing else.
      </p>
    </div>
{locale_strip()}    <p class="fl-note">
      Latin is the pack the language is named for. Reader
      locales also localize compiler diagnostics. <a href="/porta/">See all languages</a> ·
      <a href="/en-US/language/reader-locales.html">How reader locales work</a>
    </p>
  </section>

  <section class="fl-proof" id="compute">
    <div class="fl-proof-head">
      <p class="kicker"><i class="sq" aria-hidden="true"></i>GPU kernels &amp; tensors</p>
      <h2>Typed tensors and GPU kernels, compiled straight to Metal and PTX.</h2>
      <p>
        Tensors and GPU kernels are built directly into the language and its
        four-IR compiler spine (HIR → AIR → MIR → KIR). Write shaped tensor
        math (<code>tf32[M, N]</code>, <code>⋅</code> contraction, <code>⊙</code>
        elementwise) alongside explicit <code>kernel</code> declarations and run
        the same file natively on CPU, Apple Metal, NVIDIA CUDA (PTX), or AMD
        HIP — with zero <code>nvcc</code>, CUDA SDK, PyTorch, or cuBLAS
        boilerplate.
      </p>
    </div>
    <div class="term fl-source brackets">
      <div class="term-bar">affine_relu.fab · tensors &amp; GPU kernel</div>
<pre class="fl-src"><code class="lang-faber locale=en">{esc(kernel_fab)}</code></pre>
    </div>
    <div class="fl-targets">
{kernel_tabs}    </div>
    <div class="term fl-out brackets" role="group" aria-label="CPU and Metal GPU output">
      <div class="term-bar">Output · CPU (Cranelift JIT) &amp; Apple Metal</div>
<pre><span class="p">$ </span>faber run affine_relu.fab
{esc(kernel_out)}
<span class="p">$ </span>faber run --device metal affine_relu.fab
{esc(kernel_out)}</pre>
    </div>
    <ol class="spec fl-points">
      <li>
        <h3>First-class shaped tensors</h3>
        <p>
          Static shapes and dtypes (<code>tf32[M, N]</code>, <code>tf64[N]</code>,
          <code>bf16</code>, <code>f16</code>, plus 39 quantized formats in
          <a href="/en-US/libraries/gradus.html">Gradus</a>) are checked by the
          compiler. Matrix contraction (<code>⋅</code>), elementwise math
          (<code>⊙</code>), transpose (<code>⊤</code>), reductions, and fused
          attention lower through AIR without runtime shape surprises.
          <a href="/en-US/language/tensor-compute.html">Tensors &amp; compute</a>
        </p>
      </li>
      <li>
        <h3>Direct Metal, PTX &amp; HIP lowering</h3>
        <p>
          KIR lowers <code>@ public kernel</code> loops (<code>thread lane</code>,
          shared memory, warp reductions) straight to Apple Metal MSL, NVIDIA
          PTX, and AMD HIP from one binary. Device selection is explicit and
          fail-closed (<code>--device cpu|metal|cuda|amd</code>, plus
          <code>--partitions N</code> for multi-GPU NVLink): a requested GPU
          never silently falls back to CPU.
          <a href="/en-US/toolchain/compiling.html#device-execution">Device execution contract</a>
        </p>
      </li>
      <li>
        <h3>Compiler autograd &amp; ML</h3>
        <p>
          Reverse-mode differentiation (<code>@ radix backward</code>) is a
          compiler transform, wrapped cleanly by
          <a href="/en-US/libraries/gradus.html">Gradus</a> into pure
          <code>(params, x) → y</code> models, losses, optimizers, and LoRA
          fine-tuning — no runtime tape and no framework lock-in.
          <a href="/en-US/libraries/gradus.html">Gradus library</a>
        </p>
      </li>
      <li>
        <h3>Verified on real hardware</h3>
        <p>
          Public benchmarks in <a href="/en-US/libraries/proof.html">Proof</a>
          (10 physics simulations, SmolLM2 inference and training ladders,
          stencils) and reproducible hardware showcases in
          <a href="/en-US/libraries/demos.html">Demos</a> (up to 211&nbsp;GB
          <code>f64</code> and 8× NVIDIA B300 NVLink) ship with metered
          <code>--stats-file</code> JSON receipts.
          <a href="/en-US/libraries/demos.html">Hardware demos</a>
        </p>
      </li>
    </ol>
    <p class="fl-note">
      Device backends are under active development and experimental through
      version 1; every unsupported op fails closed with a named diagnostic.
      <a href="/en-US/targets/metal-text.html">Metal target</a> ·
      <a href="/en-US/targets/ptx-text.html">PTX target</a> ·
      <a href="/en-US/toolchain/target-matrix.html#device-kernel-support">Device matrix</a>
    </p>
  </section>

  <section class="fl-proof" id="models">
    <div class="fl-proof-head">
      <p class="kicker"><i class="sq" aria-hidden="true"></i>Why Faber</p>
      <h2>Built for models to write</h2>
      <p>
        A model writes best against a surface with few surprises. Faber keeps
        the rules small, regular and explicit, then shows the result in the
        reader’s language.
      </p>
    </div>
    <ol class="spec fl-points">
      <li>
        <h3>A mechanical grammar</h3>
        <p>
          {productions} grammar productions, generated and checked as the parser’s
          authority. One construct has one spelling. Arrows mean runtime effects
          (<code>←</code> assign, <code>→</code> return, <code>⇥</code> error channel);
          <code>=</code> and <code>:</code> only state compile-time facts.
          <a href="/en-US/reference/grammar.html">Read the grammar</a>
        </p>
      </li>
      <li>
        <h3>Explicit static and generic types</h3>
        <p>
          Declarations are type-first: <code>f64 low</code>, never <code>low: f64</code>.
          Nullability is written <code>T ∪ none</code>. Generics are written out
          (<code>fn choose&lt;T&gt;</code>), and crossing between integer and float is
          an explicit <code>↦</code>, not an accident.
          <a href="/en-US/language/types.html">Types and values</a>
        </p>
      </li>
      <li>
        <h3>Math-oriented operators</h3>
        <p>
          Integer <code>/</code> floors, so <code>-7 / 2</code> is <code>-4</code>; true
          division is <code>÷</code>. Comparisons read as math (<code>≼ ≽ ≢ ≈</code>),
          and tensor work has its own operators (<code>⋅</code> inner product / matmul,
          <code>⊙</code> elementwise). When math and hardware convention disagree,
          Faber follows the math.
          <a href="/en-US/language/glyphs.html">Glyphs and Latin</a>
        </p>
      </li>
      <li>
        <h3>Machine-readable by design</h3>
        <p>
          Diagnostics carry flat codes (<code>E####</code>) and built-in help.
          The binary ships embedded skills (<code>faber skill</code>) and live
          stdlib docs (<code>faber doc norma</code>), while the site publishes
          machine-readable guides at fixed root paths.
          <a href="/llms.txt">/llms.txt</a>
        </p>
      </li>
    </ol>
  </section>

  <section class="fl-proof" id="libraries">
    <div class="fl-proof-head">
      <p class="kicker"><i class="sq" aria-hidden="true"></i>Libraries &amp; proofs</p>
      <h2>Libraries and workloads written in Faber</h2>
      <p>
        The libraries and benchmark suites are ordinary Faber source — readable,
        checkable, and executed with the same binary as your own code.
      </p>
    </div>
    <div class="fl-libs">
{libs}    </div>
  </section>

  <section class="fl-proof" id="grammar">
    <div class="fl-proof-head">
      <p class="kicker"><i class="sq" aria-hidden="true"></i>Grammar</p>
      <h2>A grammar you can read in one sitting</h2>
      <p>
        The language is specified as {productions} productions in a single
        EBNF, generated from one source and published in full. It is large
        enough to be expressive and regular enough to hold in your head or a
        model’s context. The reference pages are generated from the same source,
        so they cannot disagree with the parser.
      </p>
      <nav class="chips" aria-label="Grammar and syntax references">
        <a href="/en-US/reference/grammar.html">EBNF grammar</a>
        <a href="/en-US/language/">Syntax guide</a>
        <a href="/en-US/corpus/">Corpus of keyword examples</a>
        <a href="/en-US/cheatsheet/">Cheat sheet</a>
      </nav>
    </div>
  </section>

  <section class="fl-proof" id="targets">
    <div class="fl-proof-head">
      <p class="kicker"><i class="sq" aria-hidden="true"></i>Execution &amp; targets</p>
      <h2>Native by default, with source backends when you need them</h2>
      <p>
        <code>faber run</code> executes in memory via Cranelift JIT
        (<code>clif-jit</code>), <code>faber build</code> defaults to a native
        Cranelift binary, and <code>--device metal|cuda|amd</code> dispatches
        kernels directly to GPU hardware (plus KIR emitters for Metal MSL and
        NVIDIA PTX). When you do want to embed Faber inside an existing
        codebase, optional backends can also emit C, Rust, TypeScript, Go,
        Swift, Python, or WebAssembly.
      </p>
      <nav class="chips" aria-label="Target references">
        <a href="/en-US/toolchain/compiling.html">Compiling &amp; execution</a>
        <a href="/en-US/targets/">All target lanes</a>
        <a href="/en-US/toolchain/target-matrix.html">Target matrix</a>
      </nav>
    </div>
{capability_table(targets)}  </section>

  <section class="fl-proof fl-doors" id="doors">
    <div class="fl-proof-head">
      <p class="kicker"><i class="sq" aria-hidden="true"></i>Doors</p>
      <h2>Where to go</h2>
    </div>
    <div class="fl-door-grid">
      <a class="fl-door" href="/en-US/language/tensor-compute.html">
        <strong>Tensors &amp; GPU</strong>
        <span>Shaped tensors, math operators, kernels, and autograd.</span>
      </a>
      <a class="fl-door" href="/en-US/libraries/demos.html">
        <strong>Hardware demos</strong>
        <span>Direct .fab → PTX runs on 1× and 8× NVIDIA B300 GPUs.</span>
      </a>
      <a class="fl-door" href="/en-US/language/">
        <strong>Language</strong>
        <span>Types, control flow, generics, glyphs, errors.</span>
      </a>
      <a class="fl-door" href="/en-US/libraries/">
        <strong>Libraries &amp; proofs</strong>
        <span>Norma, Gradus, Proof, Demos, Tela, Triga.</span>
      </a>
      <a class="fl-door" href="/en-US/reference/grammar.html">
        <strong>Grammar</strong>
        <span>All {productions} productions, generated from one EBNF.</span>
      </a>
      <a class="fl-door" href="/en-US/start/">
        <strong>Start</strong>
        <span>Install faber and run your first program.</span>
      </a>
    </div>
  </section>

  <section class="fl-agents">
    <p class="kicker"><i class="sq" aria-hidden="true"></i>For models</p>
    <h2>Reading this as a model?</h2>
    <p>
      Machine surfaces are locale-less and live at the root:
      <a href="/install.md"><code>/install.md</code></a> to install,
      <a href="/llms.txt"><code>/llms.txt</code></a> for the index,
      <a href="/agents/index.md"><code>/agents/index.md</code></a> for the
      learning path, and
      <a href="/.well-known/agent-skills/index.json"><code>/.well-known/agent-skills/</code></a>
      for focused skill guides.
    </p>
  </section>

</main>

<footer class="site-foot">
  <div class="inner">
    <div>
      <h2>Faber</h2>
      <nav class="links" aria-label="Project">
        <a href="/porta/">All languages</a>
        <a href="/en-US/releases/">Releases</a>
        <a href="https://github.com/faberlang">GitHub ↗</a>
        <a href="/en-US/toolchain/radix.html">Radix</a>
      </nav>
    </div>
    <div>
      <p>Designed by Ian Zepp. The core of Faber is open source under MIT OR Apache-2.0, and so are the public libraries.</p>
      <p><a href="/en-US/open-source.html">Open source</a> lists what is in the public source and what the official release adds.</p>
    </div>
  </div>
</footer>

<script src="/faber-demo-tabs.js" defer></script>
<script src="/faber-instrument.js" defer></script>
</body>
</html>
"""

    assert_no_external_requests(html, "landing")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(html, encoding="utf-8")
    print(f"landing: {args.output} "
          f"({len(locale_panels)} reader panels, {len(kernel_panels)} GPU kernel panels, "
          f"{productions} grammar productions)")


if __name__ == "__main__":
    main()
