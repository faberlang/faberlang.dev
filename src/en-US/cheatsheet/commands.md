+++
title = "Commands"
section = "cheatsheet"
order = 42
sources = []
+++

The `faber` CLI in 1.32.0, as a command index. For full flag detail, open
[The faber CLI](/toolchain/cli.html) or run `faber <subcommand> --help`.

## Daily loop {#daily-loop}

| Command | Use it for |
|---|---|
| `faber check <path>` | Fast front-end validation: lex, parse, type check, and optional target/device checks |
| `faber run <path>` | Compile and run on the in-memory `clif-jit` engine (fail-closed; never falls back to an interpreter) |
| `fsh -c '<stmts>'` | Run inline snippets or scripts on `clif-jit` (`faber shell`) |
| `faber test <path>` | Run test cases on `clif-jit` (one isolated process per case) |
| `faber build <path> -t <target>` | Emit or compile a package artifact (`rust`, `clif`, `c`, `go`, `ts`, `wasm`, …) |
| `faber format <path>` | Report layout drift (`--write` to apply, `--width N` to wrap) |
| `faber explain <term\|code>` | Read a glyph, keyword, method, or `[EWI]nnnn` diagnostic reference |
| `faber update --check` | Check for a newer release (`faber update` installs it) |

Start with `faber check`. It is the cheapest command and the one to run before
trusting generated code.

## All subcommands {#subcommands}

| Group | Subcommands |
|---|---|
| **Package & Execution** | `init` (scaffold package), `check`, `build`, `run`, `shell` / `fsh` (scripts, `-c`, `-e`, paste TTY sandbox), `test`, `repl` (interpreter source builds only) |
| **Source & Reference** | `format`, `convert`, `emit`, `doc` (`faber doc norma`, `faber doc norma:fs`), `explain`, `skill` (`list`, `read`, `install`), `cost` (static MIR cost classes), `migrate` (deprecation & edition rewrites) |
| **Library & Verification** | `library` (`check`, `verify`), `corpus` (`list`, `search`, `show`, `emit`, `run`), `perf` (benchmarks), `targets` (supported targets and capability matrix) |
| **Toolchain & Runtime** | `doctor` (library home & availability), `host` (kernel manifest introspection), `model` (safetensors metadata), `worker` (device worker process), `update`, `versions`, `uninstall`, `debug` (`lex`, `parse`, `hir`, `mir`, `cli-ir`) |

## Check {#check}

```bash
faber check .
faber check path/to/package
faber check --target rust .
faber check --lower .
faber check --verify-hir .
faber check --air .
faber check --no-diagnostics .
```

- `--target <T>` runs the same target refusal rules as `faber build -t <T>` so a
  passing check will not be rejected at build time.
- `--lower` lowers to MIR without running, surfacing lowering-only diagnostics.
- `--verify-hir` runs HIR integrity checks.
- `--air` prints an advisory AIR-lane kernel compatibility report.
- `--no-diagnostics` switches from the default expanded message + help format to
  compact `error[E####]` + source-line output.

## Run and `fsh` {#run}

```bash
faber run .
faber run . --target clif-jit
faber run . --target go
fsh script.fab --flag value
fsh -c 'let int n ← 1 + 2'
fsh -e 'import from "norma:console"
main { console.print("hi") }'
```

`faber run` compiles the package to native code in memory on `clif-jit`. It
never silently falls back: a program that `clif-jit` declines is refused with
`E0051` (exit `69`), and a CPU kernel without a native executor is refused with
`E0052`.

Explicit `--target` values on `faber run` are `clif-jit`, `c`, `go`, `ts`,
`swift`, and `python` (each with no fallback). `faber run --device interpreter`
selects the sequential MIR interpreter oracle, which exists only in source
builds compiled with cargo feature `interpreter`; official release binaries omit
it and exit `69` (`E0051`). Use `fsh -c` / `fsh -e` (`faber shell`) for inline
snippets and scripts on release binaries.

## Build and format {#build-format}

```bash
faber build . -t rust
faber build . -t clif
faber format path/to/file.fab           # report drift (exit 1 if changes needed)
faber format path/to/file.fab --write
faber format path/to/file.fab --width 100 --write
```

Generated Rust and C outputs are compiler artifacts, not source of truth; edit
the Faber source and rebuild. `faber format` preserves the file's reader locale
and keeps lines unwrapped unless `--width N` (or `[format] width = N` in
`faber.toml`) is given.

## Explain diagnostics {#explain}

```bash
faber explain E0877
faber explain --codes
faber explain --list
faber explain --search return
faber explain fn
```

Diagnostics use flat, stable `[EWI]nnnn` codes (`E` errors, `W` warnings, `I`
placement/advisory info). Cite the flat code (for example `E0877`) in bug
reports and documentation. `--codes` lists every registered diagnostic code;
`--list` lists every keyword, glyph, and grammar term in the reader's locale.

## Reader-locale commands {#reader-locale}

```bash
faber convert --to la path/to/file.fab
faber convert --to th-TH path/to/file.fab
faber convert --to zh-Hans --write path/to/file.fab
```

`faber convert` translates complete source files across the thirteen reader
locales (`ar`, `de`, `en`, `es`, `fr`, `hi`, `la`, `pt-BR`, `ru`, `th-TH`, `vi`,
`zh-Hans`, `zh-Hant`). It is report-only by default; pass `--write` to update in
place or `--stdout` to print a single file. `faber format` never translates — it
canonicalizes layout at the file's own locale.

## Device execution {#device}

Packages carrying a `kernel` run on an explicitly selected device, fail-closed —
a named GPU device never silently falls back to CPU.

```bash
faber run --device metal <package>
faber run --device cuda <package>
faber run --device amd <package>
faber run --device auto <package>
faber run --device cpu --threads 4 --partitions 2 <package>
faber run --device interpreter <package>   # interpreter-enabled source builds only
```

Precedence is `--device`, then `[device] device` in `faber.toml`, then `auto`
(which admits a unique GPU and never falls back to CPU). `--device cpu` runs
kernels through the same device launch pipeline on worker threads (`--threads N`
and `--partitions N`).

Device execution flags shared across `check`, `build`, `run`, and `test`:

- `--safe` (or `[device] safe = true`): lowers every `relaxed` or `unsafe` kernel
  to the default IEEE-checked tier.
- `--deterministic` (or `[device] deterministic = true`): forbids FMA
  contraction and reduction reordering in lowered kernels.
- `--providers auto|none` (or `[device] providers`): enables native routine
  providers (`auto`) or forces KIR implementations only (`none`).

`faber check --device cpu|metal|cuda|amd` builds the device image without
running it and emits `I0001`–`I0007` placement advisories (serialized kernels,
partitioning notes, single-lane kernels, and device eligibility — advisory only,
not errors).

Inside a kernel, `i64`, `u64`, `wrapping<u64>`, `saturating<u64>`, `d64`, and
`f64` are legal values. Native `f64` runs on `--device cpu` and `--device cuda`;
Metal, WGSL, and AMD refuse `f64` by name without silent narrowing or software
emulation.

Related: [Cheat sheet](/cheatsheet/) · [Testing](/cheatsheet/testing.html) ·
[Start](/start/)
