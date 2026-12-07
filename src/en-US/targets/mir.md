+++
title = "MIR — the systems lane"
section = "targets"
order = 62
sources = []
+++

MIR is where meaning takes execution-shaped form: Cranelift native (`clif`) and in-memory JIT (`clif-jit`, the default for `faber build`, `faber run`, `faber test`, and `fsh`), plus WebAssembly text (`wasm-text`) and Racket `sexp` validation.

Cranelift compiles directly to host machine code (relocatable object files or in-memory JIT), so it has no text dump panel below; WebAssembly text shows the lowered MIR form in readable stack-machine syntax.

## Targets {#targets}

| Target | Emits | Scenarios shown |
|---|---|---|
| [WebAssembly text](/targets/wasm-text.html) | WebAssembly text | 3 of 3 |

A target showing fewer scenarios than the others is not broken. It means the emitter declines that shape, which the pages state directly rather than hiding.

## Measured support {#support}

| Target | Capable | Analyzable | Coverage |
|---|---|---|---|
| [WebAssembly text](/targets/wasm-text.html) | 523 | 642 | 81% |

The matrix also measures `interpreter`, `sexp`, `sexp-struct`, `wasm` — MIR emit surfaces with no page here yet.

---

[All targets](/targets/) · [Measured support per term](/toolchain/target-matrix.html)
