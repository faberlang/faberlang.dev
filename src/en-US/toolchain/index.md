+++
title = "Toolchain"
section = "toolchain"
order = 0
sources = []
+++

One binary does everything: `faber` (targeting **Faber 1.32.0**). It bundles the
Radix compiler, the embedded `norma:*` standard library, a Cranelift native
backend and in-memory JIT, a formatter, a locale converter, a test runner, a
script shell (`fsh`), and language documentation tools. There is no separate
build tool to install.

## The commands you will actually use {#daily}

```bash
faber init my-app           # create a package (faber.toml, src/main.fab, src/main.proba)
faber check my-app/         # typecheck, no output written
faber run my-app/           # compile in memory on Cranelift JIT (clif-jit) and run
faber build my-app/         # build a native executable via Cranelift (default: clif)
faber build my-app/ -t rust # compile to another target (e.g. rust, ts, go, c)
faber test my-app/          # run inline and .proba tests on clif-jit
faber format my-app/        # report files that would change (--write applies)
faber shell -c 'let int n ← 1 + 2'  # or `fsh -c ...` for quick snippets
faber explain return        # explain a keyword, glyph, type, or diagnostic code
```

`check` is the one you run constantly — it runs the full frontend (lex, parse,
resolve, typecheck, analysis) with nothing written to disk.

## Everything `faber` exposes {#all-commands}

### Package and execution

| Command | Does |
|---|---|
| `init` | create a new Faber package (`faber.toml`, `src/main.fab`, `src/main.proba`) |
| `check` | semantic analysis on a file or package (supports `--target`, `--device`, `--lower`, `--air`, `--verify-hir`) |
| `build` | compile a file or package and write output to disk (default target: `clif`) |
| `run` | compile in memory on Cranelift JIT (`clif-jit`) and run in-process; `--target` selects another engine, `--device` selects kernel execution |
| `shell` (`fsh`) | run Faber scripts, inline snippets (`-c`, `-e`), piped stdin, or an interactive paste-first TTY sandbox on `clif-jit` |
| `test` | run `+++ faber test` sections, test-only `.fab` files, and `*.proba` suites on `clif-jit` (no Cargo or `rustc`) |
| `repl` | interactive MIR interpreter REPL (source builds with `--features interpreter` only) |

### Source and reference

| Command | Does |
|---|---|
| `format` | report (or `--write`) canonical formatting at the source's own locale (`--width N` for opt-in wrapping) |
| `convert` | convert source between reader-locale surfaces (`--to <locale>`) |
| `emit` | compile a file or package to a target surface on stdout or `-o` |
| `doc` | render exported declarations and doc comments for a package, `norma`, or `norma:<module>` |
| `explain` | explain a glyph, keyword, type, grammar term, or diagnostic code (`E0051`, `W0064`, …) |
| `skill` | list, read, or install embedded Faber language skills |
| `cost` | report static runtime-cost classes (`C0`–`C3`, `F`, `U`) over lowered MIR |

### Library and verification

| Command | Does |
|---|---|
| `library` | check a library from `--library-home` (`library check`) or verify target binding manifests (`library verify`) |
| `corpus` | list, search, show, emit, or verify embedded or on-disk corpus cases and suites |
| `perf` | benchmark scenarios, corpus suites, or single `.fab` files across targets and thread counts |
| `targets` | list supported compilation targets and their live capability flags |

### Toolchain and runtime

| Command | Does |
|---|---|
| `doctor` | show resolved library home, probing provenance, and per-library availability |
| `host` | script host introspection (`host manifest`) |
| `model` | inspect safetensors model header metadata (`model inspect`) |
| `worker` | run a cluster device worker from an explicit membership config |
| `migrate` | migrate Faber source across deprecations and editions (`--list`, `--id`, `--to-edition`) |
| `update` | check for (`--check`) or install a newer stable release, `--edge` rolling build, or pinned `--version` |
| `versions` | list installed `faber` versions and the active one |
| `uninstall` | remove installed managed `faber` versions (`--version`, `--edge`, `--all`) |
| `debug` | hidden developer group (`debug lex`, `parse`, `hir`, `mir`, `cli-ir`, `abi`, `device-kernels`) |

`faber` is the user-facing package and execution tool. `radix` is the
developer-only single-file compiler inspection binary — see
[Inside Radix](/toolchain/radix.html).

## Run, or build {#two-lanes}

| Command | What happens | When |
|---|---|---|
| `faber run` / `faber shell` (`fsh`) | frontend → MIR → Cranelift JIT (`clif-jit`) in memory, executed in-process; `--target` builds and runs via another backend; `--device` selects GPU/CPU kernel execution | iterating, scripting, interactive tests |
| `faber build` | frontend → MIR → Cranelift native executable (`clif`, default), or `-t <target>` for Rust, TypeScript, Go, C, WebAssembly, and shader/IR targets | shipping standalone binaries and target packages |

Both run the exact same frontend, so `run`, `shell`, and `test` typecheck as
strictly as `build`. On the default `clif-jit` path, nothing is written to disk
and no external compiler or linker is needed.

### Official release binaries and the MIR interpreter {#interpreter-note}

Official release binaries ship with **Cranelift (`clif` / `clif-jit`)** and omit
the MIR interpreter to keep the binary lean and avoid silent slow fallbacks.
Commands that explicitly require the MIR interpreter — `--device interpreter`,
`faber -c`, and `faber repl` — are only available in a source build compiled
with `--features interpreter`. On an official release binary they fail closed
with exit status `69` (`E0051`). For inline snippets and interactive
experimentation on a release binary, use `faber shell` / `fsh` (`fsh -c`,
`fsh -e`, or bare `fsh` on a TTY), which run directly on `clif-jit`.

## Where the rest lives {#deeper}

| Page | What it covers |
|---|---|
| [The faber CLI](/toolchain/cli.html) | every command in depth, `fsh`, device execution, migrations, and exit codes |
| [Compiling and targets](/toolchain/compiling.html) | the HIR/AIR/MIR/KIR pipeline, Cranelift, and what each backend supports |
| [Target matrix](/toolchain/target-matrix.html) | generated: every corpus term × every backend |
| [Packages and faber.toml](/toolchain/packages.html) | `faber.toml`, editions (`balbus` / `hyginus`), `--library-home`, and embedded `norma:*` |
| [Inside Radix](/toolchain/radix.html) | compiler architecture, workspace crates, and runtime boundaries |
