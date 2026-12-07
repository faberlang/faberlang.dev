+++
title = "The faber CLI"
section = "toolchain"
order = 1
sources = [
  "radix/crates/faber/src/cli/mod.rs",
  "radix/crates/faber/src/exit_status.rs",
  "radix/crates/faber/src/commands/shell.rs",
  "faber 1.32.0 --help output",
]
+++

## Faber build tool

The `faber` CLI (v1.32.0) is the primary entry point for creating, checking,
building, running, scripting, testing, formatting, and migrating Faber code.
Every package command (`init`, `check`, `build`, `run`, `test`, `format`,
`convert`, `doc`, `cost`, `migrate`, `library verify`) defaults `[PATH]` to `.`
when omitted. Commands that accept `stdin` (`check`, `emit`, `format`,
`convert`, `shell`, `debug <phase>`) require explicit `-`.

### Core commands {#core-commands}

| Command | Purpose |
|---|---|
| `faber init [path]` | Create a new package (`faber.toml`, `src/main.fab`, `src/main.proba`) |
| `faber check [path]` | Semantic analysis without writing output (`--target`, `--device`, `--partitions`, `--lower`, `--air`, `--verify-hir`) |
| `faber build [path]` | Compile a file or package to disk (default target: `clif`, native executable via Cranelift) |
| `faber run [path]` | Compile in memory on Cranelift JIT (`clif-jit`) and run in-process; `--target` picks another engine, `--device` picks kernel execution |
| `faber shell` (`fsh`) | Run Faber scripts, inline snippets (`-c`, `-e`), piped stdin, or interactive paste-first TTY sandbox on `clif-jit` |
| `faber test [path]` | Run `+++ faber test` sections, test-only `.fab` files, and `*.proba` suites on `clif-jit` (one process per case) |
| `faber repl` | Interactive MIR interpreter REPL (source builds with `--features interpreter` only) |
| `faber format [path]` | Report (or `--write`) canonical formatting at the source's own locale (`--width N` wraps) |
| `faber convert [path] --to <locale>` | Convert source between reader-locale surfaces (report-only unless `--write`) |
| `faber emit <path>` | Compile a file or package to a target surface on stdout (or `-o`) |
| `faber doc [path]` | Render exported declarations and doc comments (`faber doc norma`, `faber doc norma:<module>`, `--json`) |
| `faber explain <term>` | Explain a glyph, keyword, type, grammar term, or diagnostic code (`--list`, `--codes`, `--search`, `--json`) |
| `faber skill <subcmd>` | List, read, or install embedded Faber skills (`list`, `read`, `install`) |
| `faber cost [path]` | Report static runtime-cost classes (`C0`–`C3`, `F`, `U`) over lowered MIR (`--min-class`, `--json`) |
| `faber library <subcmd>` | Check a library from `--library-home` (`check <name>`) or verify target binding manifests (`verify [path]`) |
| `faber corpus [subcmd\|path]` | Browse (`list`, `search`, `show`, `emit`) or verify (`run`) embedded or on-disk corpus cases |
| `faber perf [path]` | Benchmark scenarios, corpus suites, or `.fab` files across targets and thread counts |
| `faber targets` | Show supported targets and live capability flags |
| `faber doctor` | Show resolved library home, probing provenance, and per-library availability |
| `faber host manifest` | Script host introspection (registered kernel modules and verbs) |
| `faber model inspect <path>` | Inspect safetensors model file header metadata |
| `faber worker --config <file>` | Execute prepared device entries as a cluster worker |
| `faber migrate [path]` | Migrate source across deprecations and editions (`--list`, `--id`, `--to-edition`, `--write`) |
| `faber update` | Check for (`--check`) or install the latest release, `--edge` rolling build, or `--version <V>` |
| `faber versions` | List installed `faber` versions and mark the active one |
| `faber uninstall` | Remove installed managed `faber` versions (`--version`, `--edge`, `--all`) |
| `faber debug <phase>` | Hidden developer group (`lex`, `parse`, `hir`, `mir`, `cli-ir`, `abi`, `device-kernels`) |

### Building a package {#building}

```bash
faber build my-package/              # native executable via Cranelift (default: clif)
faber build my-package/ --release    # release profile
faber build my-package/ -t rust      # Cargo/Rust project (requires cargo)
faber build my-package/ -o dist/     # place build output in dist/
```

The `-t` / `--target` flag selects the codegen target. `faber targets` lists
the live targets and capability flags compiled into your binary. Installed
external emitters that fail capability discovery remain visible as unavailable,
with their discovery paths. Unsupported build and package routes are refused
before input preparation. Odin, COBOL, Pascal, Fortran, Haskell, BASIC, EVM,
and WGSL emission uses external `faber-emit` plugins. Directory MIR support
is negotiated independently of stdin MIR support. Validated module-local MIR
bodies and embedded arenas are available to external emitters; device KIR
emission also supports CLI operand packages. FHIR bundles validate their
bundled source, schema, paths, and manifests and preserve import-aware freshness
markers. Library bundle reuse checks resolved interface freshness and consumer
analysis policy; missing, stale, unusable, or unproven caches fall back to
source analysis. Without `-t`,
`faber build` uses `[build] target` from `faber.toml` when declared, and
defaults to **`clif`** otherwise — producing a native host executable linked
against `runtime/clif` with no Rust toolchain required. A package `clif` build
without `-o` writes under `target/faber/clif`.

Diagnostic enforcement flags work across `check`, `build`, `run`, `test`,
`format`, `convert`, `emit`, `doc`, and `cost`:

- `--deny-warnings` promotes all warnings to errors (leaving info advisories as info)
- `--deny-deprecated` promotes all deprecation diagnostics (`deprecated` group, including info advisories) to errors
- `--allow <CODE|GROUP>`, `--warn <CODE|GROUP>`, and `--deny <CODE|GROUP>` override individual flat catalog codes (`W0064`, `I0010`, …) or named groups (repeatable)

`--threads N` bakes a worker count into emitted host targets (`python`, `c`,
`swift`, `go`, `ts`). Without it, `[device] threads` is used when configured;
otherwise the generated program uses half the host's cores at runtime (minimum
one). `--format` and `--linter` optionally run the target language's formatter
and linter before writing emitted files.

### Scripting and interactive shell (`faber shell` / `fsh`) {#shell}

`faber shell` — and its multi-call symlink `fsh` — runs scripts, one-liners,
piped stdin, and an interactive paste sandbox directly on the Cranelift JIT
(`clif-jit`), with clean stderr (no engine or device-receipt banners):

```bash
fsh script.fab arg1 arg2               # run a script; trailing args go straight to process.argv()
fsh -c 'let int n ← 1 + 2'             # wrap statements in the locale entry block (`main`)
fsh -e 'import from "norma:console"
main { console.print("hi") }'          # execute a complete program verbatim
fsh -                                  # execute a complete program from stdin
fsh                                    # interactive paste-first TTY sandbox
```

Pre-source options (`-l`/`--locale`, `--library-home`, `--device auto|cpu|metal|cuda|amd`)
stop at the first source selector (`<SCRIPT>`, `-c`, `-e`, `-`, or `--`); every
token after that passes verbatim to `norma:process.argv()` without needing `--`.

When invoked bare on a TTY (`fsh` or `faber shell`), it starts a paste-first
sandbox designed for pasting multi-line or LLM-generated Faber snippets:
bracketed paste mode is enabled automatically, fenced markdown blocks are
stripped cleanly, snippet shape is classified automatically (complete program,
wrapped statements, or test-only), and each paste executes in an isolated child
process on `clif-jit`. Plain-ASCII meta-commands control the session:
`:rerun [args]`, `:save <path>`, `:test`, `:locale [id]`, `:paste`, `:help`,
and `:quit`.

### Device execution (CPU / Metal / CUDA / AMD) {#device-execution}

`faber run` executes a package's `@ kernel` / `kernel` declarations on a real
device. A package carries a device program when its source declares a `kernel`
(and optionally configures `[device]` in `faber.toml`):

```bash
faber run --device metal <package>              # Apple Metal (Apple Silicon)
faber run --device cuda  <package>              # NVIDIA CUDA (direct PTX via driver)
faber run --device amd   <package>              # AMD ROCm/HIP (libamdhip64, gfx942)
faber run --device auto  <package>              # resolve: exactly one admitted GPU
faber run --device cpu   <package>              # processor cores via device session
faber run --device cpu --threads 6 --partitions 3 <package>
faber run --device interpreter <package>        # sequential MIR oracle (source builds only)
```

Device selection precedence is CLI `--device` > manifest `[device] device` >
`auto`. Explicit GPU requests never silently fall back to CPU: unavailable
runtimes, bad descriptors, and entry/dtype/shape mismatches fail closed with
stable diagnostics (`E0471`–`E0483`, `E0495`–`E0496`) and codes
(`E_DEVICE_UNAVAILABLE`, `E_DEVICE_NONE_ADMITTED`, `E_NO_DEVICE_PROGRAM`).
Kernel-free programs open no device.

- **`cpu`** runs kernels through the same device session and KIR launch
  pipeline as GPUs, backed by Cranelift native lane code across `--threads N`
  workers (or `[device] threads`, default half the host cores) and
  `--partitions N` logical partitions sharing one worker pool.
- **`metal`** runs compiled Metal Shading Language (MSL) in-process on Apple
  GPUs. Multiple `--partitions` share one command queue and buffer store.
- **`cuda`** runs direct KIR-emitted PTX through the NVIDIA driver API. With
  `--partitions N`, each partition claims a physical GPU (respecting
  `CUDA_VISIBLE_DEVICES`).
- **`amd`** runs in-process through the HIP runtime (`libamdhip64`), building a
  gfx942 code object at run time (using `[device] amd_device_libs`, else
  `ROCM_PATH`, else `/opt/rocm` for math device libraries). `amd` currently runs
  one partition (`--partitions` above 1 is refused).
- **`interpreter`** runs kernels as plain sequential functions on the MIR
  interpreter (the reference oracle). Official release binaries omit this
  runner; it requires a source build with `--features interpreter` (otherwise
  exit `69`, `E0051`).
- **`--cluster <TOPOLOGY>`** (paired with `faber worker --config <FILE>`)
  places logical device work across explicit worker processes.
- **`--providers auto|none`** overrides `[device] providers` to allow native
  routine providers or force KIR implementations only.
- **`--stream-chunk-bytes <BYTES>`** overrides `[device] stream_chunk_bytes`
  for host/device streaming transfers.

**Kernel numeric types.** Kernels require explicit integer widths (`i32`,
`u32`, `i64`, `u64`, `wrapping<u64>`, `saturating<u64>`, `d64`); bare `int` is
refused in a kernel (`E0680`). Whether a device carries 64-bit integers or
`f64` is a per-target fact: `cpu` and `cuda` carry `f64` natively, while Metal
and WGSL refuse `f64` by name (`E0676` / `E0496`) rather than silently
narrowing it. Write `i32` and `f32` to keep a kernel portable across every
device:

```faber locale=en
@ public
kernel scale(tf32[4] a, i32 k) → tf32[4] {
    return a * (k ↦ f32)
}
```

### Kernel safety tiers and determinism {#kernel-tiers}

A kernel runs at one of three ordered safety tiers. The tier word follows the
parameter list of the `kernel` head:

| Tier | Written | Float math | Index checks |
|---|---|---|---|
| default | `kernel name(…)` | IEEE-correct; FMA contraction, reordered reductions, and library transcendentals within published bounds | every check the compiler cannot prove stays |
| relaxed | `kernel name(…) relaxed` | adds approximate `/` and `sqrt`, fast transcendentals, flushing denormals to zero, and reassociating float expressions | as default |
| unsafe | `kernel name(…) unsafe` | includes `relaxed` | also drops index checks the compiler cannot prove; out-of-range access is undefined behavior |

```faber locale=en
@ public
kernel scale_default(f32 x) → f32 {
    return x * 2.0
}

@ public
kernel scale_relaxed(f32 x) relaxed → f32 {
    return x * 2.0
}

@ public
kernel scale_unsafe(f32 x) unsafe → f32 {
    return x * 2.0
}
```

The tiers are one ordered choice, not combinable flags: specifying multiple
tiers is `E0345`, a tier on a non-kernel function is `E0352`, and an unknown
tier word is `E0354`. Integer results remain exact at every tier, and explicit
checks written by the author (`trapping` stores, `x.finite()`, explicit bounds
guards) always run. A backend that cannot honor a looser tier runs the default
tier instead.

Two command/manifest policy flags tighten kernel execution globally:

- **`--safe`** (or `[device] safe = true` in `faber.toml`) forces every kernel
  to the default tier regardless of `relaxed` or `unsafe` annotations. It can
  only lower a tier, and no environment variable sets it.
- **`--deterministic`** (or `[device] deterministic = true` in `faber.toml`)
  requests bit-reproducible floating-point evaluation on a single target
  (including across partitions): it forbids FMA contraction, enforces defined
  float reduction fold orders, and refuses atomic float accumulation.

### Device admission {#device-mode}

`--device-mode explicit|eligible` on `faber check`, `build`, `run`, `emit`, and
`test` sets the compile-time device admission policy. `explicit` (default)
admits declared kernels and their verified local helpers; `eligible` records
eligible admission policy on compiled device bodies.

### Device output and exit status {#device-output}

Device selection diagnostics go to standard error so standard output carries
only program output. A kernel fault exits with status `70` consistently across
devices. `faber run --stats` and `--stats-file <PATH>` report runtime and
device-buffer statistics (`device.runtime`: allocations, releases, pool hits,
and pooled bytes). `--debug` prints developer device-driver counters to stderr
without changing program output.

### Checking without emitting {#checking}

```bash
faber check my-package/
faber check --target go my-package/
faber check --lower my-package/
faber check --device cuda --partitions 2 my-package/
faber check --air --json my-package/
faber check --verify-hir dual.fab
```

Runs the full frontend without writing output artifacts:

- **`--target <T>`** validates against target `T` using the same refusal logic
  as `faber build --target T`. Without it, `[build] target` from `faber.toml`
  is checked if declared.
- **`--lower`** additionally lowers to validated MIR without running, surfacing
  lowering refusals that frontend typechecking alone cannot see.
- **`--device <cpu|metal|cuda|amd>`** (optionally with **`--partitions <N>`**)
  builds the device image without executing and emits `info` advisories
  (`I0001`–`I0007`) reporting callable device eligibility, single-lane or
  serialized kernels, unplaced kernels, runtime-dependent partition splits, and
  (for CUDA with `--partitions > 1`) avoidable cross-partition syncs.
- **`--air`** prints an advisory AIR-lane compatibility census
  (`ADMISSIBLE-KERNEL`, `ADMISSIBLE-ONE-AWAY`, `WOULD-REJECT`, `NOT-A-TARGET`),
  optionally formatted as JSON Lines with `--json`.
- **`--verify-hir`** independently verifies a dual `.fab` file's cached
  `+++ sexp hir` section against fresh source analysis.
- **`--edition <balbus|hyginus>`** overrides the language edition for that
  check without editing `faber.toml`.
- **`--complexity-budget <N>`** and **`--kernel-complexity-budget <N>`**
  override cyclomatic complexity warning budgets.

Borrow-region inference is total and fail-closed: constructs it cannot yet
prove are refused explicitly (`E0735`) rather than approximated.

### Running tests {#testing-command}

```bash
faber test my-package/
faber test . --filter smoke         # substring filter on case path or title
faber test . --skip slow            # exclude matching cases
faber test . --include math         # load only matching *.proba files
faber test . --exclude 'nested/*'   # skip matching *.proba files
faber test . --name my_case         # select by test name
faber test . --suite suite/path     # select by suite path
faber test . --tag fast             # select by tag modifier
faber test . --forbid-only          # reject any `only` test instead of focusing
faber test . --device cpu --threads 4 --partitions 2
faber test . --json --fail-fast --test-timeout 30
```

`faber test` runs every test case on the **Cranelift JIT (`clif-jit`)** in its
own isolated process — no Cargo or `rustc` is invoked for the package.

- **`--device cpu`** (with `--threads` and `--partitions`) dispatches kernel
  tests through a CPU device session.
- **`--device auto`** (default) opens no device and refuses any test case that
  invokes a kernel.
- **`--device interpreter`** and GPU devices (`metal`, `cuda`, `amd`) are
  refused before any test runs. (`--list` executes nothing and requires no
  device.)

A source file can carry inline tests in a `+++ faber test` section after its
program (seeing `@ public` items as a sibling file would). A file whose only
Faber section is tests — or a colocated `*.proba` file — is a test-only source:
`faber test` runs it, while `check`, `run`, and `build` refuse it as a program
entry and package builds exclude it. See [Inline testing](/language/errors.html).

### Formatting and locale conversion {#formatting}

```bash
faber format my-package/              # check drift, exit 1 if any file would change
faber format my-package/ --write      # rewrite in place
faber format my-package/ --width 100  # opt-in line wrap at 100 display columns
faber format file.fab --stdout        # print formatted result to stdout
faber convert file.fab --to la --stdout
```

`faber format` re-emits canonical Faber through the HIR at each file's own
reader locale (frontmatter → manifest `[locale]` → default `en`). Output is not
line-wrapped by default; **`--width N`** (or `[format] width = N` in
`faber.toml`, with CLI winning) opts in to wrapping lines wider than `N` display
columns at legal token boundaries without breaking tokens, strings, comments, or
newline-sensitive forms.

Formatting preserves whichever kernel declaration head a file uses; normalizing
legacy `@ kernel fn` heads to `kernel` is handled by
`faber migrate --id normalize-kernel-heads`. Formatting also writes file
sections in canonical order (`+++ toml`, program, `+++ faber test`, then stdin,
stdout, and stderr) and spaces range glyphs in types (`0 ‥ 8`).

`faber convert --to <locale>` translates complete source units between reader
locales (`en`, `la`, `zh-Hans`, `th-TH`, …) and updates frontmatter `locale`.

### Migrations (`faber migrate`) {#migrations}

```bash
faber migrate --list
faber migrate --id normalize-kernel-heads --write
faber migrate --to-edition hyginus --check
faber migrate --to-edition hyginus --write
```

`faber migrate` replaces ad-hoc codemods with a registry of verified rewrites
(report-only by default; `--write` applies verified changes, `--stdout` prints
a single migrated file):

| Migration ID | Tier | Target edition | Purpose |
|---|---|---|---|
| `diagnostic-fixes` | `text-edit` | — | Apply all machine-applicable diagnostic fixes |
| `deprecated-spellings` | `text-edit` | — | Rewrite deprecated locale keyword, type, intrinsic, and member spellings |
| `radix-to-faber` | `text-edit` | `hyginus` | Rewrite deprecated `@ radix` annotation heads to `@ faber` |
| `retired-glyphs` | `text-edit` | `hyginus` | Rewrite deprecated/retired operator glyphs to canonical Unicode glyphs |
| `normalize-kernel-heads` | `hir-normalize` | `hyginus` | Rewrite legacy `@ kernel fn` heads to `kernel` declaration heads |

### Documentation, skills, explain, and cost {#reference-commands}

```bash
faber skill list                    # list embedded language skills
faber skill read faber              # read core syntax skill (also faber-types, faber-kernels, …)
faber skill install --all <dir>     # install embedded skills to a directory

faber doc                           # document exported API of current package
faber doc norma                     # list all norma:* stdlib modules
faber doc norma:console             # render norma:console signatures and doc comments
faber doc norma:fs --json           # versioned machine-readable JSON doc surface

faber explain return                # keyword reference (English default)
faber explain E0051                 # flat diagnostic code reference
faber explain ≡                     # glyph reference
faber explain --codes               # list all diagnostic codes in selected locale
faber explain --search slice        # ranked search across explain entries

faber cost my-package/              # static MIR runtime-cost classes (C0..C3, F, U)
faber cost my-package/ --min-class C1 --json
```

`faber skill list` includes descriptions; its JSON output also gives paths and
sizes. `faber skill read` resolves a file by path, name, or stem and lists the
available files on a miss. `faber doc norma` lists resolved module summaries in
text or JSON and suggests valid modules on lookup failures. Explain queries
cover built-in type methods, `<type>.<method>` and common aliases; unambiguous
cross-locale spellings can resolve after direct lookup. Corpus search accepts
multiple unquoted terms, ranks phrase matches first, and localizes displayed
results.

`--locale <locale>` chooses the **code reader locale** for terms and source;
`--diagnostics-locale <locale>` is independent and sets only the message
language for diagnostics. An invalid or unloadable frontmatter locale is always
an error (`E0087` / `E0088`), never silent English.

### Libraries, corpus, benchmarks, and environment {#library-corpus-perf}

```bash
faber doctor                        # show resolved library home and provider availability
faber library check gradus          # check a named library checkout from --library-home
faber library verify -t wgsl-text   # verify a library's target binding manifest

faber corpus list                   # list embedded corpus cases
faber corpus search tensor          # search embedded corpus by text/metadata
faber corpus show <id>              # display a corpus case in a reader locale
faber corpus emit -t rust <id>      # emit live target code for a corpus case
faber corpus run --domain gpu --device metal

faber perf my-scenario/ --size medium --json results.jsonl
faber perf suite/ --targets clif-jit,rust,c --threads 1,4
faber perf --compare base.json cand.json
faber perf --report run1.jsonl run2.jsonl -o gap.md
```

`faber corpus` verifies cases against the `+++ text stdout` (or `json`, `jsonl`,
`base64`), `stderr`, and `stdin` sections embedded inside each `.fab` file
(default target `clif-jit` on `--device cpu`). `faber perf` runs repeatable
benchmarks on scenario directories, corpus suites, or single `.fab` files,
including host preflight checks (`--require-host`, `--max-load`), receipt
comparisons (`--compare`), and Markdown gap reports (`--report`).

### Host, model, and worker utilities {#runtime-utilities}

- **`faber host manifest`** lists registered script-host kernel modules and
  verbs in registry order.
- **`faber model inspect <path>`** inspects safetensors header metadata (tensor
  names, shapes, dtypes, and byte offsets).
- **`faber worker --config <FILE>`** starts a device worker process configured
  with explicit cluster membership, device budgets, and mutual TLS identity,
  serving prepared device entries from `faber run --cluster <TOPOLOGY>`.

### Updating, versions, and uninstalling {#updating}

```bash
faber update --check                # check for newer stable release (exit 0 current, 1 available, 2 error)
faber update                        # install latest stable release and switch active symlink
faber update --edge                 # install latest rolling `faber-edge` build from main
faber update --edge --check         # compare embedded commit against latest edge build
faber update --version 1.32.0       # install or switch to an exact version (including rollback)
faber versions                      # list installed versions (`*` marks active)
faber uninstall --version 1.31.0    # remove a specific version
faber uninstall --edge              # remove the rolling edge slot
faber uninstall --all               # remove all managed binaries and the `faber` symlink
```

`faber update` installs versioned binaries (`faber-<version>` or `faber-edge`)
under `<PREFIX>/bin` (defaulting to the running binary's prefix when managed by
a `faber` symlink) and atomically updates the `faber` link.

## In-process execution

Alongside `faber build`, `faber run` executes Faber source directly in-process
without writing object files or invoking a linker.

### Usage {#usage}

```bash
faber run script.fab
faber run my-app/ -- --flag value
```

By default, `faber run` compiles the program to native machine code in memory
with **Cranelift (`clif-jit`)** and executes it in-process. There is no silent
fallback to an interpreter: if Cranelift lowering declines a construct, `faber
run` stops before anything runs with **`E0051`** and exit status `69`. A
program that traps or exits nonzero is never re-executed on another engine.

A program declaring kernels runs its host half on `clif-jit` against the
selected device. On `--device cpu`, kernels compile to native Cranelift lane
code through `radix-kir-clif`; a kernel declined for lane execution fails
closed (`E0052`).

In source builds compiled with `--features interpreter`, `faber run --device
interpreter` executes sequentially on the MIR interpreter (also required for
`.zip` source archives, `--shuffle-seed`, `faber -c`, and `faber repl`).
Official release binaries omit the MIR interpreter and exit `69` (`E0051`) if
`--device interpreter` is requested.

### Choosing the engine {#run-target}

`faber run --target <target>` selects the execution engine explicitly with no
fallback. `clif-jit` runs in-process; the other engines build the package for
that target and execute the result, forwarding arguments after `--` and passing
standard streams and exit status straight through:

| `--target` | What it runs | Needs on `PATH` |
|---|---|---|
| `clif-jit` | native machine code compiled in memory with Cranelift (default) | nothing else |
| `ts` | self-contained Node project, run with `node` | `tsc` and `node` |
| `go` | self-contained Go module, built and run | `go` |
| `c` | C11 translation units compiled to a native binary | `cc`, `gcc`, or `clang` |
| `python` | self-contained Python program | `python3` |
| `swift` | Swift program | `swift` / `swiftc` |

```bash
faber run --target ts my-app/ -- --flag value
faber run --target c my-app/
```

A missing external tool is refused by name. `faber build` and `faber emit`
refuse `--target clif-jit` (use `-t clif` for ahead-of-time native object
linking).

### How execution works {#how-it-works}

```text
Source → Lex → Parse → Collect → Resolve → HIR Lower → Typecheck → Analysis
                                                                      ↓
                                                                 MIR lowering
                                                                      ↓
                                           ┌──────────────────────────┴──────────────────────────┐
                                           ↓                                                     ↓
                              Cranelift JIT (`clif-jit`) + runtime/clif             KIR → Device runtime
                                        (host execution)                          (cpu / metal / cuda / amd)
```

### Latency {#latency}

The default `clif-jit` path runs the same linear frontend as `faber build`,
followed by fast in-memory Cranelift compilation:

| Phase | Cost |
|---|---|
| Frontend (100-line script) | ~0.6 ms |
| Cranelift JIT compile | Single-digit ms, in-memory, no linker |
| Execution | Native machine code |

Because `clif-jit` never invokes `rustc` or an external linker, startup is fast
enough for interactive CLI tools, `fsh` scripts, and per-process test suites.

### Exit codes {#exit-codes}

`faber` maps tool and compiler failures to `sysexits.h`-style exit classes:

| Status | Name | Meaning |
|---|---|---|
| `0` | success | Command succeeded (warnings alone are success) |
| `1` | `FAILURE` | Unclassified tool failure |
| `64` | `USAGE` | Invalid command-line arguments |
| `65` | `DATA_ERROR` | Source has error diagnostics |
| `66` | `NO_INPUT` | Missing or unreadable input file/path or stdin |
| `69` | `UNAVAILABLE` | Feature, runner, or target not compiled into this binary (e.g. `--device interpreter` on a release build) |
| `70` | `SOFTWARE` | Internal serialization, render, consistency, or device kernel fault |
| `73` | `CANT_CREATE` | Output file or directory cannot be created or written |
| `78` | `CONFIG` | Invalid `faber.toml` manifest key or unloadable locale pack |

Command-specific outcome statuses keep their documented meanings: `faber test`
exits `1` on a failed test, `faber format --check` (and default `format` /
`convert` / `migrate`) exits `1` on drift, and `faber update --check` exits `1`
when an update is available and `2` on lookup failure. When a Faber program
executes and exits or traps, the program's own exit status passes through
unchanged.

### Limitations {#limitations}

- `clif-jit` shares the MIR/Cranelift capability subset of `clif`; unsupported
  constructs fail closed with `E0051` (exit `69`).
- Official release binaries omit the MIR interpreter (`--device interpreter`,
  `faber -c`, `faber repl`, `.zip` archives, `--shuffle-seed`); use `fsh` for
  snippets or build from source with `--features interpreter` when the
  sequential oracle is needed.
- For shipping Rust/Cargo ecosystems or targets with specific host integrations,
  `faber build -t rust` (or `-t ts`, `-t go`, `-t c`) remains available
  alongside the default `clif` native build.
