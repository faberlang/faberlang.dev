+++
title = "Compiling and targets"
section = "toolchain"
order = 2
sources = [
  "faber 1.32.0 targets output",
  "radix/crates/radix-kir/src/lib.rs",
  "radix/crates/radix-mir-clif/src/lib.rs",
  "radix/crates/radix-kir-ptx/src/lib.rs",
]
+++

## Codegen targets

Faber has one language and many compilation contracts. Not every feature must
lower to every target. This page documents the four-IR pipeline, the live
**Faber 1.32.0** target table, Cranelift native compilation, and KIR device
execution.

### Policy verbs {#policy-verbs}

| Verb | Meaning |
|---|---|
| **Support** | Lowers with intended semantics |
| **Erase** | Typechecks; codegen drops target-specific semantics |
| **Warn** | Legal Faber; no effect or degraded behaviour on target |
| **Reject** | Check or emit fails with explicit diagnostic |
| **Defer** | Parses/binds; lowering not implemented for any target |
| **Limited** | Stable contract with explicit subset gates |

### Target table {#target-table}

Live capability matrix matching `faber targets` in **Faber 1.32.0**:

| Target | IR | Available | Build | Run | Package | Policy / Notes |
|---|---|---|---|---|---|---|
| `clif` | MIR | yes | yes | no* | no | **Support** — default `faber build` target; native host object linked against `runtime/clif`. In-process execution runs via `clif-jit` (`faber run`, `faber test`, `faber shell`) |
| `rust` | HIR | yes | yes | no | yes | **Support** — full Cargo package build via `faber build -t rust`; `faber run` uses `clif-jit` rather than invoking Cargo |
| `ts` | HIR | yes | yes | yes | yes | **Support** — file emission; package build writes a self-contained Node project (`tsc` + `node`); `faber run --target ts` builds and runs it |
| `go` | HIR | yes | yes | yes | yes | **Erase** (borrow modes) — file emission; package build writes a self-contained Go module (`go`); `faber run --target go` builds and runs it |
| `c` | HIR | yes | yes | yes | yes | **Preview** — readable C11 from checked HIR; package build emits one translation unit per module and links via `cc`/`gcc`/`clang`; `faber run --target c` builds and runs it |
| `python` | HIR | yes | yes | yes | no | **Support** — self-contained Python emission and `faber run --target python`; package compilation not yet supported |
| `swift` | HIR | yes | yes | yes | no | **Support** — Swift emission and `faber run --target swift`; package compilation not yet supported |
| `haskell` | HIR | yes | yes | no | no | **Limited** — file emission supported; package compilation not yet supported |
| `faber` | HIR | yes | yes | no | no | **Support** — canonical Faber HIR re-emission (`faber format`, `faber convert`) |
| `fhir` | HIR | yes | yes | no | yes | **Support** — portable FHIR package envelope via `faber build --target fhir` (`faber run` does not load it) |
| `wasm` / `wasm-text` | MIR | yes | yes | no | yes | **Limited** — package-aware module set + link manifest (`.wat` / `.wasm`, external `wasm-tools` and external host) |
| `metal-text` | MIR / KIR | yes | yes | yes* | yes | **Limited** (device-kernel subset) — Metal Shading Language; real GPU execution via `faber run --device metal`; `-t metal-text` is emit-only |
| `wgsl-text` | MIR | yes | yes | no | no | **Limited** (device-kernel subset) — WGSL compute shader + reflection sidecar; validated externally via `naga`; not a GPU launch runtime |
| `stablehlo` | AIR | yes | no | no | no | **Limited** — AIR-backed StableHLO MLIR (`check` / `emit` only; not an executable or package runtime) |
| `sexp` | MIR | yes | yes | no | no | **Limited** — Racket S-expression validation target (run externally via `racket`) |
| `pascal`, `cobol`, `fortran` | HIR | no | no | no | no | **Novelty** — scalar/small subsets behind default-off Cargo features (`hir-pascal`, `hir-cobol`, `hir-fortran`) |
| `basic`, `evm` | MIR | no | no | no | no | **Novelty / Experimental** — line-numbered BASIC (`mir-basic`) and Shanghai EVM deployment bytecode (`mir-evm`), default-off |

In addition, four **emit-only** surfaces are accepted by `faber emit -t <target>`
(and `faber debug`) rather than `faber build`:

- `ptx-text` — direct KIR → NVIDIA PTX assembly for device kernels (no LLVM or `clang` required)
- `hir` — canonical portable HIR `.fab` document (`+++ toml` + `+++ sexp hir`)
- `mir` — canonical MIR S-expression document
- `kir` — canonical KIR program S-expression document for a selected `--kir-target` profile

*\*`clif-jit` is the default in-process execution engine for `faber run`,
`faber test`, and `faber shell` (`fsh`). GPU device execution runs via
`faber run --device metal`, `--device cuda`, `--device amd`, or `--device cpu`
(see [Device execution](#device-execution)).*

Only **public** `kernel` declarations are launchable device entries — a private
`kernel` remains a module-internal helper with no entry row. A closure inside a
kernel follows the device-safe contract: device-safe signature types, no error
channel, no host effects, and no escapes out of the closure.

### Target maturity {#maturity}

Measured against the Faber corpus and live **1.32.0** backend surface (for
real-world benchmarks, simulations, and inference/training workloads, see the
**Proof** and **Demos** repositories):

| Target | `-t` / Route | Output | Role |
|---|---|---|---|
| **Native & Execution** | | | |
| Cranelift JIT | default (`faber run`, `test`, `shell`) / `-t clif-jit` | native machine code compiled in memory | default in-process execution engine; zero external toolchain |
| Cranelift AOT | `clif` (default `faber build`) | host native object linked with `runtime/clif` | default standalone native executable build |
| MIR interpreter | `--device interpreter` (source builds with `--features interpreter`) | sequential in-process MIR evaluation | reference oracle; omitted from official release binaries |
| Faber | `faber` | canonical Faber in the source's locale (`format`, `convert`) | HIR round-trip formatting and locale translation |
| FHIR | `fhir` | portable analyzed HIR package envelope | inspectable / portable package HIR artifact |
| **Application languages (HIR)** | | | |
| Rust | `rust` | Rust source or full Cargo project | full package build surface with `faber-runtime` |
| TypeScript | `ts` | TypeScript source or self-contained Node project | `build` + `run` + `package` (`tsc` and `node` on `PATH`) |
| Go | `go` | Go source or self-contained Go module | `build` + `run` + `package` (`go` on `PATH`); borrow modes erased |
| C | `c` | readable C11 + header runtime, native binary via `cc`/`gcc`/`clang` | `build` + `run` + `package`; preview surface |
| Python | `python` | self-contained Python | file emission and `faber run --target python` |
| Swift | `swift` | Swift source | file emission and `faber run --target swift` |
| Haskell | `haskell` | Haskell source | file emission (subset) |
| **Systems & IR (MIR / AIR)** | | | |
| WebAssembly | `wasm`, `wasm-text` | WAT text + package module set & link manifest | `build` + `package`; external `wasm-tools` and host runtime |
| StableHLO | `stablehlo` | StableHLO MLIR from pure AIR functions | emit-only MLIR exchange surface |
| Racket | `sexp` | Racket S-expressions | MIR validation target |
| **Device kernels (KIR / MIR)** | | | |
| CPU device | `--device cpu` (`radix-kir-clif`) | Cranelift native lane code on a multicore worker pool | portable parallel kernel execution on any host |
| Metal | `--device metal` / `-t metal-text` (`radix-kir-msl`) | Metal Shading Language compute shaders | in-process Apple Silicon GPU execution |
| CUDA | `--device cuda` / `-t ptx-text` (`radix-kir-ptx`) | direct PTX assembly (no LLVM or `clang`) | in-process NVIDIA GPU execution via CUDA Driver API |
| AMD | `--device amd` (`radix-kir-llvm`) | AMDGCN code object via HIP (`libamdhip64`, gfx942) | in-process AMD GPU execution |
| WGSL | `wgsl-text` | WebGPU compute / graphics shaders + reflection JSON | validated via external `naga`; paired with [Triga](/libraries/triga.html) |
| **Default-off novelty / experimental** | | | |
| Pascal, COBOL, Fortran, BASIC, EVM | `pascal`, `cobol`, `fortran`, `basic`, `evm` | subset source or EVM deployment bytecode | default-off Cargo features (`available=no` in release binaries) |

### Pipeline routing {#pipeline-routing}

```text
Source → Lex → Parse → Collect → Resolve → HIR Lower → Typecheck → Analysis
                                                                      ↓
                                          ┌───────────────────────────┴───────────────────────────┐
                                          │                                                       │
                                    HIR backends                                        AIR / MIR / KIR
                                          │                                                       │
                 rust · faber · ts · go · c · python · swift · haskell · fhir     ┌───────────────┴───────────────┐
                                                                                  │                               │
                                                                             AIR detour                      MIR backends
                                                                      (AD, fusion, stablehlo)                     │
                                                                                  └──────────► clif / clif-jit · wasm · wgsl · sexp
                                                                                                                  │
                                                                                                                  ▼
                                                                                                             KIR printers
                                                                                               cpu (clif) · metal (msl) · cuda (ptx) · amd (hip)
```

### Application lane (HIR) {#application-lane-hir}

| Target | Role |
|---|---|
| `rust` | Full Cargo package product path (`faber-runtime`, CLI generation, failable `Result` lowering, borrow modes). |
| `faber` | Canonical source re-emission and locale conversion (`format`, `convert`). |
| `ts` | Self-contained Node/TypeScript project build and run (`faber build -t ts`, `faber run -t ts`); also serves `[product]` browser controllers with [Tela](/libraries/tela.html). |
| `go` | Self-contained Go module build and run (`faber build -t go`, `faber run -t go`); borrow modes erased. |
| `c` | Readable C11 translation units compiled to a native binary with the host C compiler (`faber build -t c`, `faber run -t c`). |
| `python` / `swift` | Single-file emission and `faber run -t python\|swift`. |
| `haskell` / `fhir` | Haskell source emission; portable FHIR package envelope (`faber build -t fhir`). |

### Systems and device lanes (MIR / KIR / AIR) {#systems-lane-mir}

| Target | IR | Role |
|---|---|---|
| `clif` / `clif-jit` | MIR | Default native build (`clif`) and default in-process execution (`clif-jit`) via Cranelift + `runtime/clif`. |
| `wasm` / `wasm-text` | MIR | Package-aware WebAssembly module set and WAT output with `faber_*` host imports. |
| `sexp` | MIR | Racket S-expression validation target. |
| `wgsl-text` | MIR | Device-kernel compute and graphics WGSL source + reflection JSON (validated with `naga`). |
| `stablehlo` | AIR | Pure-functional StableHLO MLIR emission for XLA/TPU toolchains. |
| `cpu`, `metal`, `cuda` (`ptx-text`), `amd` | KIR | Structured kernel IR lowered to Cranelift CPU lanes, Metal MSL, direct NVIDIA PTX, or AMD HIP. |

**Do not read Metal/WGSL low percentages on the [target matrix](/toolchain/target-matrix.html) as product completeness.** Those
rows score *full-language corpus terms* against *kernel-only* emitters. Device
execution runs through `faber run --device cpu|metal|cuda|amd` (see
[Device execution](#device-execution)).

For the device-kernel summary see
[Target matrix · Device kernel support](/toolchain/target-matrix.html#device-kernel-support).
For live capability flags in your installed binary, run `faber targets`.

### Full lowerability matrix {#full-matrix}

The large term × target tables live on the
[Target compatibility](/toolchain/target-matrix.html) page. That matrix is
generated from compiler measurements and reports **term lowerability only** —
not erase/warn policy, and not GPU product health.

## Compilation lanes

Faber has a single shared frontend — lex, parse, collect, resolve, HIR lower,
typecheck, and analysis — and then branches across four intermediate
representations (**HIR**, **AIR**, **MIR**, and **KIR**) depending on what the
target needs.

### Pipeline overview {#overview}

```text
Source (.fab) → Lex → Parse → Collect → Resolve → HIR Lower → Typecheck → Analysis
                                                                    │
                                                          HIR (semantic core)
                             ┌──────────────────────────────────────┼──────────────────────────────────────┐
                             │                                      │                                      │
                       Reader locales                       HIR-direct backends                       AIR / MIR
                      (format / convert)       (rust, ts, go, c, python, swift, haskell, fhir)             │
                                                                                              ┌────────────┴────────────┐
                                                                                              │                         │
                                                                                          AIR detour               MIR lowering
                                                                                    (reverse AD / fusion         (ValidatedMir)
                                                                                       / stablehlo)                     │
                                                                                              └────────────►┌───────────┴───────────┐
                                                                                                            │                       │
                                                                                                       Host MIR                 KIR lowering
                                                                                              (clif / clif-jit, wasm,         (device kernels)
                                                                                               wgsl-text, sexp, interp)             │
                                                                                                                        ┌───────┬───┴───┬───────┐
                                                                                                                        │       │       │       │
                                                                                                                       cpu    metal   cuda     amd
                                                                                                                    (clif)   (MSL)   (PTX)   (HIP)
```

After semantic analysis produces the typed HIR, the compiler selects a route:

- **HIR-direct** — emit directly from typed HIR for language-shaped backends (`rust`, `faber`, `ts`, `go`, `c`, `python`, `swift`, `haskell`, `fhir`)
- **HIR → MIR** — lower to execution-shaped `ValidatedMir` for Cranelift (`clif` / `clif-jit`), WebAssembly, WGSL, Racket S-expressions, and optional interpreter execution
- **HIR → AIR → MIR** — detour pure functions through AIR for reverse-mode autodiff, fusion, or StableHLO emission, then rejoin MIR
- **MIR → KIR** — lower `@ kernel` / `kernel` programs to structured Kernel IR and print directly to `cpu` (Cranelift), `metal` (MSL), `cuda` (direct PTX), or `amd` (AMDGCN/HIP)

### HIR — High-Level Intermediate Representation {#hir}

HIR is the semantic truth. It is a typed, source-preserving IR that carries
declarations, resolved identities (`DefId`), types, and structural
relationships. Every Faber program, regardless of reader locale or target
backend, passes through HIR.

#### Reader locale integration {#reader-locale-integration}

Reader locales operate at the HIR boundary. A file written in English (`en`,
the default), Latin (`la`), Thai (`th-TH`), or Chinese (`zh-Hans`) lowers into
the exact same HIR.

- **Input:** localized source → normalized HIR
- **Output:** HIR → localized source (`faber convert --to <locale>`)

`faber format` re-emits through the same HIR at the file's own locale without
translating.

#### HIR-direct backends {#hir-direct-backends}

These targets emit directly from typed HIR without lowering to MIR, preserving
source-level structure for language-shaped output:

| Target | Build | Run | Package | Role |
|---|---|---|---|---|
| `rust` | yes | no | yes | Full Cargo package surface (`faber-runtime`). One projection of HIR — not the semantic center. |
| `ts` | yes | yes | yes | Self-contained Node/TypeScript project build and run (`tsc` + `node`). |
| `go` | yes | yes | yes | Self-contained Go module build and run (`go`); borrow modes erased. |
| `c` | yes | yes | yes | Readable C11 translation units compiled to a native binary (`cc`/`gcc`/`clang`). |
| `python` | yes | yes | no | Self-contained Python emission and run. |
| `swift` | yes | yes | no | Swift source emission and run. |
| `haskell` | yes | no | no | Haskell source emission. |
| `faber` | yes | no | no | Canonical Faber pretty-printer and locale converter. |
| `fhir` | yes | no | yes | Portable HIR package envelope. |

### MIR — Mid-Level Intermediate Representation {#mir}

MIR is the execution-shaped control-flow graph IR. It makes locals, explicit
places, calls, runtime intrinsics, branches, error edges (`TryCall`), layouts,
and device roles explicit. Every MIR unit passes a structural and type
validator (`ValidatedMir`) before any backend consumes it.

> **Semantic ownership.** Faber enforces type checking, definite assignment,
> store policies, and borrow-region analysis in HIR/MIR, while leaving target
> toolchain concerns (such as Rust borrow lifetimes or C/Go compilation) to
> downstream compilers.

### AIR detour {#air}

AIR (Autograd / AI Representation) is a pure-functional value graph detour off
the HIR → MIR path, entered by explicit annotation on individual functions:

```faber target=wasm-text locale=en
@ public
@ faber lane "air"
fn identity(bool value) → bool {
    return value
}
```

An AIR lane requires a MIR-backed target: `faber build -t wasm-text` (or
`clif`) accepts the function above, while a targetless `faber check` refuses it
with `E1667` (lane execution requires a MIR-backed target).

AIR-lane functions must satisfy a strict purity policy — no mutation, no
effects, no loops. After AIR performs reverse-mode automatic differentiation
and optional fusion, the result re-lowers to MIR and rejoins the standard MIR
pipeline (or emits StableHLO MLIR directly via `-t stablehlo`):

```text
HIR → AIR purity check → HIR→AIR lowering → AIR validation → reverse AD / fusion → AIR→MIR → MIR backend
                                                                                 └─► -t stablehlo (MLIR)
```

### Cranelift (`clif` and `clif-jit`) {#cranelift}

Cranelift is Faber's default native compilation and execution engine, requiring
no Rust toolchain, LLVM installation, or external compiler for day-to-day work:

- **`clif-jit`** (`faber run`, `faber test`, `faber shell` / `fsh`) — lowers
  `ValidatedMir` directly to native machine code in memory via `radix-mir-clif`
  and resolves runtime calls against the in-process `runtime/clif` symbol table.
  Nothing is written to disk and no linker runs. Constructs outside the
  Cranelift subset fail closed with `E0051` (exit `69`).
- **`clif`** (`faber build`, default when neither `-t` nor `[build] target` is
  set) — emits a relocatable native host object file from `ValidatedMir` and
  links it against the `runtime/clif` archive to produce a standalone native
  executable.

### KIR — Kernel Intermediate Representation {#kir}

KIR (`radix-kir`) is a structured, typed kernel IR sitting **below** MIR. Where
AIR sits above MIR and re-lowers back into it, KIR flows forward exclusively
into device printers and carries what MIR does not: thread and workgroup IDs,
memory spaces, vector widths and alignment proofs, reduction fold orders,
matrix tile fragments, staged launches, and shared scratch.

```text
MIR (ValidatedMir) → radix-kir-lower → KIR Program (validated)
                                            ├──► radix-kir-clif  → CPU device (Cranelift lanes)
                                            ├──► radix-kir-msl   → Metal (Apple Silicon MSL)
                                            ├──► radix-kir-ptx   → CUDA (direct PTX, no LLVM/clang)
                                            └──► radix-kir-llvm  → AMD (AMDGCN via HIP / libamdhip64)
```

- **CPU (`--device cpu`)** — `radix-kir-clif` compiles KIR directly into native
  Cranelift lane executors dispatched across a multicore worker pool
  (`--threads`, `--partitions`). CPU kernels execute the same KIR as GPU
  kernels.
- **Metal (`--device metal`)** — `radix-kir-msl` prints Metal Shading Language
  for Apple Silicon GPUs, compiled and launched in-process by
  `radix-device-metal`.
- **CUDA (`--device cuda`, `-t ptx-text`)** — `radix-kir-ptx` emits NVIDIA PTX
  text directly from KIR with **no LLVM and no `clang` at build time or run
  time**; the CUDA Driver API (`cuModuleLoadData` via `radix-device-cuda`)
  compiles the PTX directly on the GPU driver.
- **AMD (`--device amd`)** — `radix-kir-llvm` emits AMDGCN IR lowered to a
  gfx942 code object and launched in-process via `radix-device-amd`
  (`libamdhip64`).

KIR also owns per-program **safety tiers** (`default`, `relaxed`, `unsafe`,
tightened by `--safe`) and **determinism** (`Bounded` by default vs
`--deterministic`, which emits explicit `.rn` / non-contracting operations and
defined float fold orders for bit-reproducible per-target execution).

### Other MIR targets {#cpu}

#### WebAssembly {#wasm}

Faber emits WebAssembly text (`.wat`) and package-aware WebAssembly module sets
with a link manifest via `faber build --target wasm` (or `wasm-text`). Emitted
modules import compiler-owned `faber_*` runtime contracts and are validated
externally via `wasm-tools`.

| Format | CLI target | Output |
|---|---|---|
| `wasm-text` | `-t wasm-text` (alias `wat`) | WAT text format |
| `wasm` | `-t wasm` | Package module set + link manifest |

#### TypeScript, Go, and C (HIR-direct) {#typescript-go}

`ts`, `go`, and `c` are HIR-direct targets with full package `build` and `run`
routes (`faber build -t ts|go|c`, `faber run -t ts|go|c`), validating that
Faber's semantics compile cleanly across garbage-collected, browser, and manual
systems ecosystems.

### GPU and WebGPU lanes {#gpu}

#### WGSL (WebGPU) {#wgsl}

`wgsl-text` emits WGSL compute and graphics shader source plus a JSON
reflection sidecar through the MIR pipeline, validated externally via `naga`.
WGSL is a shader-emission surface rather than a `faber run --device` target;
[Triga](/libraries/triga.html) supplies typed geometry, scene, and resource
contracts for WebGPU hosts, and `[product]` in `faber.toml` packages compiled
shaders for browser apps.

#### Metal, CUDA, and AMD {#metal}

Metal (Apple Silicon), CUDA (NVIDIA), and AMD (ROCm/HIP) are Faber's in-process
GPU device-execution backends.

#### Device execution (`--device`) {#device-execution}

A package carries a device program when its source declares a `kernel` (and
optionally configures `[device]` in `faber.toml`).
`faber run --device auto|cpu|metal|cuda|amd|interpreter` executes kernels
through the device runtime and fails closed with stable codes
(`E_DEVICE_UNAVAILABLE`, `E_DEVICE_NONE_ADMITTED`, `E_NO_DEVICE_PROGRAM`)
rather than silently falling back to CPU.

- `cpu` runs kernels through a multicore Cranelift device session.
- `metal`, `cuda`, and `amd` run compiled device kernels in-process on the
  selected GPU.
- `interpreter` runs kernels sequentially on the MIR interpreter as the
  reference oracle (available in source builds with `--features interpreter`;
  official release binaries omit the interpreter and exit `69` / `E0051`).

### Architecture note {#comparison}

Radix embeds **Cranelift** directly for `clif` ahead-of-time builds,
`clif-jit` in-process execution, and `cpu` device kernels, and emits **direct
PTX** for CUDA with no LLVM dependency. For language-shaped targets (`rust`,
`ts`, `go`, `c`, `python`, `swift`, `haskell`) and external-ecosystem formats
(`wasm-text`, `wgsl-text`, `metal-text`, `stablehlo`), Radix emits clean,
inspectable source or text and delegates final compilation to the target's own
toolchain.

### Target summary {#matrix}

| Target | IR | Family | Build | Run | Package |
|---|---|---|---|---|---|
| `clif` (`clif-jit`) | MIR | CPU (native) | yes | yes (`clif-jit`) | no |
| `rust` | HIR | CPU | yes | no | yes |
| `ts` | HIR | CPU / Web | yes | yes | yes |
| `go` | HIR | CPU | yes | yes | yes |
| `c` | HIR | CPU | yes | yes | yes |
| `python` | HIR | CPU | yes | yes | no |
| `swift` | HIR | CPU | yes | yes | no |
| `haskell` | HIR | CPU | yes | no | no |
| `faber` | HIR | Source | yes | no | no |
| `fhir` | HIR | IR envelope | yes | no | yes |
| `wasm` / `wasm-text` | MIR | Wasm | yes | no | yes |
| `metal-text` | MIR / KIR | GPU (Apple) | yes | yes (`--device metal`) | yes |
| `ptx-text` (CUDA) | KIR | GPU (NVIDIA) | emit only | yes (`--device cuda`) | — |
| `amd` (HIP) | KIR | GPU (AMD) | — | yes (`--device amd`) | — |
| `wgsl-text` | MIR | GPU (WebGPU) | yes | no | no |
| `stablehlo` | AIR | MLIR / XLA | no (emit) | no | no |
| `sexp` | MIR | Validation | yes | no | no |

Full measured grammar × target lowerability:
[Target compatibility](/toolchain/target-matrix.html).

## Compiler performance

Radix's frontend scales roughly linearly with source size, in-process and
single-threaded.

### Frontend compile times {#frontend-compile-times}

| Program size | Source | Median compile |
|---|---|---|
| 100 functions / ~650 lines | ~10 KB | ~0.6 ms |
| 500 functions / ~3.3K lines | ~52 KB | ~3 ms |
| 1,000 functions / ~6.5K lines | ~105 KB | ~6 ms |
| 5,000 functions / ~32K lines | ~530 KB | ~37 ms |

### Backend costs (`clif` vs `rust`) {#backend-costs-rust-target}

On the default `clif-jit` / `clif` path, compilation stays in-process in
milliseconds with no Cargo or `rustc` overhead. When targeting `-t rust`,
wall-clock time is dominated by Cargo and `rustc`:

| Phase (Rust target) | Cost |
|---|---|
| Cold `faber` runtime dep compile (once per target dir) | ~2.8 s |
| Cold `tokio` dep compile (only when needed) | ~2.3 s |
| Warm per-program build (cached deps) | ~30–110 ms |
| Per-program Cargo invocation overhead | ~400 ms |

### Incremental compilation (Rust target) {#incremental-compilation}

When building with `-t rust`, `faber-runtime` compiles once per target
directory and is cached as `.rlib` artifacts:

| You change | `faber-runtime` crate | Your program |
|---|---|---|
| Your program source | cached | recompiles |
| `norma/src/*.fab` (Faber source) | cached | recompiles |
| `runtime/rust/src/*.rs` | recompiles once | recompiles |

Reuse a shared `--target-dir` when building multiple Rust-target packages to
keep cached `.rlib`s warm.
