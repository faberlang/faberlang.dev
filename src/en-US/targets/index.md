+++
title = "Target lanes"
section = "targets"
order = 60
sources = []
+++

Faber compiles through lanes, and every target is a **projection** of the meaning the compiler holds — not a separate implementation. These pages put the source beside what it becomes.

Every generated panel is captured compiler output. If a page shows Rust, that is the Rust the compiler emits for the program above it.

## HIR — the application lane {#hir}

HIR is the semantic core. Every target in this lane is a projection of the meaning held there, emitted as source you can read.

[HIR lane overview](/targets/hir.html)

| Target | Emits | Scenarios shown |
|---|---|---|
| [Rust](/targets/rust.html) | Rust source | 3 of 3 |
| [TypeScript](/targets/ts.html) | TypeScript source | 3 of 3 |
| [Go](/targets/go.html) | Go source | 3 of 3 |
| [C](/targets/c.html) | C11 source | 2 of 3 |
| [Swift](/targets/swift.html) | Swift source | 2 of 3 |
| [Python](/targets/python.html) | Python source | 3 of 3 |
| [Faber](/targets/faber.html) | Canonical Faber | 3 of 3 |

## MIR — the systems lane {#mir}

MIR is where meaning takes execution-shaped form: Cranelift native (`clif`) and in-memory JIT (`clif-jit`, the default for `faber build`, `faber run`, `faber test`, and `fsh`), plus WebAssembly text (`wasm-text`) and Racket `sexp` validation.

[MIR lane overview](/targets/mir.html)

| Target | Emits | Scenarios shown |
|---|---|---|
| [WebAssembly text](/targets/wasm-text.html) | WebAssembly text | 3 of 3 |

## GPU — the device lane (KIR) {#gpu}

A `kernel` declaration lowers through KIR (Kernel IR) to in-process CPU, Metal, CUDA (direct PTX), and AMD (HIP) device sessions, plus WGSL compute shader text.

[GPU lane overview](/targets/gpu.html)

| Target | Emits | Scenarios shown |
|---|---|---|
| [Metal](/targets/metal-text.html) | Metal MSL | 1 of 1 |
| [CUDA PTX](/targets/ptx-text.html) | NVIDIA PTX | 1 of 1 |
| [WGSL](/targets/wgsl-text.html) | WGSL compute shader | 0 of 1 |

## Other lanes & execution routes {#other-lanes}

Several compiler lanes compile directly to native code, binary IR, or in-process device sessions rather than text panels:

- **Cranelift (`clif` / `clif-jit`)** — the default native object compiler for `faber build` and default in-memory JIT for `faber run`, `faber test`, and `fsh` (`faber shell`).
- **AIR (`stablehlo`)** — the autograd and fusion IR between typed HIR and MIR, emitting StableHLO MLIR via `faber emit -t stablehlo`.
- **Device sessions (`--device cpu|metal|cuda|amd`)** — KIR-backed kernel execution on CPU workers, Apple Metal, NVIDIA CUDA (direct PTX), and AMD HIP.
- **Packaging (`fhir`)** — portable analyzed-HIR package envelopes via `faber build -t fhir`, plus inspectable IR dumps (`-t hir`, `-t mir`, `-t kir`).
- **Reader locales** — renders the same program across thirteen reader surfaces (see [reader locales](/language/reader-locales.html)).

## The scenarios {#scenarios}

The same small programs run through every lane, so the pages compare like with like.

| Scenario | What it exercises |
|---|---|
| **Typed tensors** | Builds two shaped matrices, multiplies them, and reduces the product to a scalar. Exercises shape-bearing types and a reduction. |
| **The error channel** | A function that may fail, and a caller that catches. Shows how the `⇥` channel becomes each target's own error idiom. |
| **Collections and iteration** | A list folded to a total with `itera ex`. The plainest possible read on how loops lower. |
| **A compute kernel** | A `kernel` declaration. Device lanes only — this is a different kind of source, not a variant of the programs above. |

## Support is measured elsewhere {#support}

These pages *demonstrate*. For measurement — which grammar terms lower on which target, across the whole corpus — use the [target matrix](/toolchain/target-matrix.html). It is the numeric authority; this section is the worked example.
