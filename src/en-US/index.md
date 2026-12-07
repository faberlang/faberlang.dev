+++
title = "Faber Documentation — Site Index"
section = "home"
order = 0
sources = []
+++

**Faber Romanus** (Faber `1.32.0`) is a statically typed, type-first programming language with explicit error channels, first-class tensors and GPU kernels, and **13 sealed reader locales** over one grammar. Programs run in memory on the **Cranelift JIT** (`clif-jit`, powering `faber run`, `faber test`, and `fsh`) and compile to native Cranelift executables, Rust, TypeScript, Go, C, Swift, Python, WebAssembly, Metal, and CUDA PTX.

> **Using an AI coding agent?** Point it at [`/install.md`](/install.md) or run `faber skill list` and `faber doc norma` once installed. Machine surfaces live at [`/llms.txt`](/llms.txt), [`/agents/index.md`](/agents/index.md), and [`/.well-known/agent-skills/index.json`](/.well-known/agent-skills/index.json).

---

## Table of Contents {#toc}

### Start & Releases {#start}

- [Start here](/start/) — Install `faber` (`install.sh`, Homebrew, npm, PyPI, Cargo), `fsh`, and run your first program
- [Releases](/releases/) — Every Faber (`1.32.0` down to `1.0.0`) and Radix release, pinned downloads, and release notes
- [Open source](/open-source.html) — MIT / Apache-2.0 licensing, public repositories, and what the official release adds

### The Language {#language}

- [Language guide](/language/) — Entry tour: type-first syntax, glyphs, and sealed locales
- [Overview](/language/overview.html) — One program, what the language gives you, and where it compiles
- **Behavior guides**
  - [Types before names](/language/behavior/type-first.html) — `T name`, `_` type hole, `?` name hole, bindings
  - [The glyph law](/language/behavior/glyph-law.html) — Runtime arrows (`←`, `↤`, `↢`, `⇇`, `→`, `⇥`) vs. compile-time `=` and `:`
  - [Math in the ether](/language/behavior/numeric-widths.html) — Exact host arithmetic, parameterized widths, policies, and ranges
  - [Sealed reader locales](/language/behavior/sealed-locales.html) — One locale per file across 13 packs
  - [A program is a package](/language/behavior/packages.html) — Single files, `faber.toml` packages, and imports
  - [Errors as values, tests as declarations](/language/behavior/errors-and-tests.html) — `⇥`, `⊥`, `do`/`catch`, `test`, and `+++ faber test`
- **Deep dives**
  - [Types & values](/language/types.html) — Primitives, `signed[W]`/`unsigned[W]`/`bits[W]`/`float[S,E,M]`/`decimal[W,S]`/`complex`, collections, bounded buffers, records, classes, unions
  - [Functions & control flow](/language/functions.html) — Functions, closures (`capture`/`static`), loops (`while`/`until`/`with`/`∞`), `match`/`switch`, generics (`size`/`via`/numeric)
  - [Errors & testing](/language/errors.html) — `⇥` channels, `⊥` recovery, `do`/`catch`/`trap`, `panic`, `describe`/`test`, `+++ faber test`
  - [Glyphs & Latin](/language/glyphs.html) — Complete glyph table, canonical vs. sugar forms, formatting rules
  - [Capabilities & effects](/language/capabilities.html) — Native leaves (`fs`, `stdio`, `db`, `http`, `machine`, …) and `@ answer` handlers
  - [Tensor compute & kernels](/language/tensor-compute.html) — `kernel` declarations, `relaxed`/`unsafe` tiers, `reduce`/`carry`/`scan`, `thread lane`/`group`, CPU/Metal/CUDA/AMD execution

### Grammar & Reference {#reference}

- [Reference hub](/reference/) — Grammar, CLI explain, corpus, and design notes
- [Grammar overview](/reference/grammar.html) — All 344 EBNF productions organized by family
  - [Programs, regions & imports](/reference/grammar/program.html)
  - [Declarations & bindings](/reference/grammar/declarations.html)
  - [Annotations & directives](/reference/grammar/annotations.html)
  - [Types & contracts](/reference/grammar/types.html)
  - [Statements & control flow](/reference/grammar/statements.html)
  - [Expressions & operators](/reference/grammar/expressions.html)
  - [Patterns & destructuring](/reference/grammar/patterns.html)
  - [Error channel](/reference/grammar/errors.html)
  - [Lexical structure & glyphs](/reference/grammar/lexical.html)
- [Terms A–Z](/corpus/az.html) — Alphabetical index of every corpus keyword, type, and operator page
- [Design notes](/reference/design.html) — Design commandments, numeric & memory principles, and history

### Cheat Sheet {#cheatsheet}

- [Cheat sheet index](/cheatsheet/) — Quick-reference worked examples across all 13 reader locales
  - [Bindings](/cheatsheet/bindings.html) · [Types](/cheatsheet/types.html) · [Control flow](/cheatsheet/control-flow.html) · [Loops & reductions](/cheatsheet/loops.html)
  - [Conversions](/cheatsheet/conversions.html) · [Errors](/cheatsheet/errors.html) · [Generics](/cheatsheet/generics.html) · [Imports](/cheatsheet/imports.html)
  - [Entry points](/cheatsheet/entry-points.html) · [Testing](/cheatsheet/testing.html) · [Commands](/cheatsheet/commands.html)

### Reader Locales (13 Languages) {#locales}

- [Reader locales](/language/reader-locales.html) — How packs work, frontmatter / manifest selection, and sealed surfaces
- [Localization rationale](/localization.html) — Why each language pack was chosen and what Unicode axes it stresses
- [Keyword reference](/language/locales/keywords.html) — Index of all 13 installed packs
- [Locale examples](/language/locales/examples.html) — One program rendered across all 13 surfaces
- [Diagnostics by locale](/language/locales/diagnostics.html) — `E0064` captured live across all 13 packs
- **Per-locale mapping tables:**
  [Latin (`la`)](/language/locales/la.html) ·
  [Arabic (`ar`)](/language/locales/ar.html) ·
  [German (`de`)](/language/locales/de.html) ·
  [Spanish (`es`)](/language/locales/es.html) ·
  [French (`fr`)](/language/locales/fr.html) ·
  [Hindi (`hi`)](/language/locales/hi.html) ·
  [Portuguese (`pt-BR`)](/language/locales/pt-BR.html) ·
  [Russian (`ru`)](/language/locales/ru.html) ·
  [Thai (`th-TH`)](/language/locales/th-TH.html) ·
  [Vietnamese (`vi`)](/language/locales/vi.html) ·
  [Simplified Chinese (`zh-Hans`)](/language/locales/zh-Hans.html) ·
  [Traditional Chinese (`zh-Hant`)](/language/locales/zh-Hant.html)

### Toolchain & Targets {#toolchain}

- [Toolchain overview](/toolchain/) — The `faber` binary, `fsh` script runner, and compiler pipeline
- [CLI reference](/toolchain/cli.html) — `init`, `check`, `build`, `run`, `shell`/`fsh`, `test`, `format`, `convert`, `emit`, `doc`, `explain`, `skill`, `cost`, `library`, `corpus`, `perf`, `targets`, `doctor`, `migrate`, `update`
- [Compiling & execution](/toolchain/compiling.html) — Cranelift `clif`/`clif-jit`, HIR/AIR/MIR/KIR lanes, and `--device cpu|metal|cuda|amd`
- [Packages and `faber.toml`](/toolchain/packages.html) — Editions (`balbus`, `hyginus`), manifest tables, and `--library-home`
- [Radix compiler](/toolchain/radix.html) — Workspace crates, four-IR architecture, and runtime boundaries
- [Target matrix](/toolchain/target-matrix.html) — Measured grammar × target compatibility across the corpus
- [All target lanes](/targets/) — Source beside live captured compiler output
  - **Application · HIR** ([overview](/targets/hir.html)): [Rust](/targets/rust.html) · [TypeScript](/targets/ts.html) · [Go](/targets/go.html) · [C](/targets/c.html) · [Swift](/targets/swift.html) · [Python](/targets/python.html) · [Faber](/targets/faber.html)
  - **Systems · MIR** ([overview](/targets/mir.html)): [WebAssembly text](/targets/wasm-text.html) *(Cranelift `clif`/`clif-jit` compiles directly to machine code)*
  - **Device · GPU / KIR** ([overview](/targets/gpu.html)): [Metal](/targets/metal-text.html) · [CUDA PTX](/targets/ptx-text.html) · [WGSL](/targets/wgsl-text.html)

### Libraries, Benchmarks & Demos {#libraries}

- [Libraries & proofs hub](/libraries/) — Embedded stdlib, pure-Faber libraries, benchmarks, and hardware showcases
- [Norma](/libraries/norma.html) — Embedded standard library (28 top-level modules, `norma:*`)
- [Gradus](/libraries/gradus.html) — Pure-Faber autograd, ML primitives, LoRA SFT, and 39 quantization formats
- [Proof](/libraries/proof.html) — Public benchmark suite: 10 physics simulations, SmolLM2 inference/training ladders, stencils, and technical papers
- [Demos](/libraries/demos.html) — Reproducible GPU hardware showcases compiled straight from `.fab` to PTX on 1× and 8× NVIDIA B300
- [Tela](/libraries/tela.html) — Typed HTML/SVG view protocol and deterministic static serializer
- [Triga](/libraries/triga.html) — Optional scene graph, materials, and geometry library
- [The corpus](/libraries/corpus.html) — 8,300+ reference, behavior, and device programs backing compiler verification and `faber corpus`

### Compiler Internals {#internals}

- [Compiler overview](/compiler/) — Four-IR spine (HIR, AIR, MIR, KIR), Seam 2 locale wall, and public crate map
- [HIR](/compiler/hir.html) — Typed high-level IR, presentation sidecar, and source emitters
- [MIR](/compiler/mir.html) — Checked mid-level IR, Cranelift lowering, KIR handoff, and oracle interpreter
- [Adding a target](/compiler/adding-a-target.html) — Wiring a built-in HIR/MIR backend, capability tables, and hygiene tests
- [Documentation standard](/compiler/documentation-standard.html) — Module and crate header contract

---

## Quick Example {#example}

```faber locale=en
import from "norma:console"

fn divide(int a, int b) → int ⇥ string {
    if b ≡ 0 then throw "division by zero"
    return a / b
}

main {
    let int q ← divide(10, 2) ⊥ 0
    console.print("quotient = §"(q))
}
```

```bash
faber check main.fab
faber run main.fab
fsh -c 'import from "norma:console"; console.print("§"(-7 / 2))'
```
