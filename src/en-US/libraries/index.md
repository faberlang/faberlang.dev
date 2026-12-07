+++
title = "Libraries"
section = "libraries"
order = 0
sources = []
+++

**Norma** ships embedded in the `faber` binary and is available immediately.
**Gradus**, **Triga**, and **Tela** are optional libraries you point the
compiler at when you need automatic differentiation, graphics and geometry, or
typed views. **Proof** and **Demos** are public workload and hardware
demonstration repositories, and **the corpus** is the language's worked-example
tree.

## Norma — bundled {#norma}

The standard library. Imported as `norma:*`, with no installation step and no
configuration in `faber.toml`:

```faber locale=en
import from "norma:console"
import from "norma:text"

main {
    let list<b8> raw ← text.encode("ready")
    console.out ⇇ "ready (§ bytes)\n"(raw.length())
}
```

It covers I/O, collections, strings, math, wire codecs, SQLite, networking, and
system interaction. It is deliberately small — the surface that exists is
stable, rather than broad and provisional. [Norma →](/libraries/norma.html)

## Triga — opt in {#triga}

A native graphics and geometry engine written in Faber: math, scene graph,
materials, geometry, and resource types as `triga:*` modules. Point the compiler
at a checkout with `--library-home <DIR>` or `[paths] library_home` in
`faber.toml`.

Its shapes model the three.js abstractions so that models and people already
familiar with that vocabulary can move quickly — but Triga is **not** a binding
to three.js. These are native Faber types compiled to GPU shaders. The frames
on the [home page](/) were produced by it. [Triga →](/libraries/triga.html)

## Gradus — opt in {#gradus}

Automatic differentiation, losses, optimizers, quantization formats, LoRA
adapters, and neural-network primitives as `gradus:*` modules. Reverse-mode
gradients are a Radix compiler transform — a function annotated
`@ radix backward` gets a generated companion that computes its gradients — and
Gradus wraps that mechanism in a self-contained library surface so model code
calls functions instead of hand-writing annotations.

It is JAX-shaped: models are pure `(params, x) → y` functions with explicit
parameters, and there is no module class hierarchy or runtime tape. It is
experimental until Faber 2, with compile-validated contracts alongside executed
CPU training and resident Metal decode proofs.
[Gradus →](/libraries/gradus.html)

## Tela — opt in {#tela}

A view library: typed HTML and SVG values, a fail-closed serializer that turns
a valid tree into markup, and the DOM and Canvas2D contracts for a browser
host. Imported as `tela:*`. It is early; read its status page before
relying on it. [Tela →](/libraries/tela.html)

## Proof — workloads and benchmarks {#proof}

The public benchmark, simulation, and technical-paper suite
(`faberlang/proof`): 10 physical and numerical simulations, SmolLM2-360M
inference and autograd/training throughput rungs, shallow-water stencils,
cross-target and GPU baseline benchmarks, and end-to-end showcase workloads.
[Proof →](/libraries/proof.html)

## Demos — reproducible hardware runs {#demos}

Point-in-time, self-contained GPU hardware showcases (`faberlang/demos`)
compiled straight from `.fab` to PTX with zero `nvcc`, PyTorch, or cuBLAS —
complete with metered `faber --stats-file` JSON receipts, exact mathematical
oracles, and measured cloud costs on 1× and 8× NVIDIA B300 SXM6 GPUs.
[Demos →](/libraries/demos.html)

## The corpus — not a library {#corpus}

The **corpus** is the language's worked-example tree: single-file language
exempla, black-box behavior suites, device kernel tests, package fixtures, and
Norma proofs. It powers `faber explain` and `faber corpus`, generates the
[target matrix](/toolchain/target-matrix.html), and is browsable at
[/corpus/](/corpus/).

You do not import it. You read it when you want to know how a construct
actually behaves rather than how it is described.
[About the corpus →](/libraries/corpus.html)

## Using and writing external libraries {#your-own}

A library is a package with `[build] kind = "lib"` and `[library] provider` in
its `faber.toml` (for example `gradus`, `triga`, or `tela`). Place library
checkouts inside a parent **library home** directory
(`<DIR>/<provider>/src/**/*.fab`) and pass `--library-home <DIR>` on the CLI or
set `[paths] library_home = "/absolute/path/to/libs"` in `faber.toml`. Norma is
embedded in `faber` and needs no library-home entry.
