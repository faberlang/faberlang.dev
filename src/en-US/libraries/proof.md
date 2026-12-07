+++
title = "Proof"
section = "libraries"
order = 5
sources = []
+++

**Proof** is Faber's public benchmark, simulation, and workload suite
([github.com/faberlang/proof](https://github.com/faberlang/proof)). It hosts
real-world Faber programs, physical and numerical simulations, SmolLM2-360M
inference, autograd and training workloads, CPU/GPU benchmarks, and technical
papers verified against prebuilt `faber` binaries.

Like Faber itself, Proof is experimental until Faber 2; workloads and
interfaces evolve alongside the language and compiler.

## Suite layout {#layout}

| Directory | Contents |
|-----------|----------|
| `simulations/` | **10 end-to-end physical and numerical simulations** with compact reference oracles and per-simulation `README.md` and `PROVENANCE.md` |
| `inference/` | SmolLM2-360M inference throughput rungs paired with Python `f64` references |
| `training/` | Autograd and training throughput rungs |
| `stencil/` | Finite-volume shallow-water stencil throughput rungs |
| `bench/` | Cross-target fixed-work benchmarks driven by `faber perf bench` |
| `bench-gpu/` | GPU and external-baseline performance scenarios comparing Faber against NumPy, Numba, SciPy, MLX, and PyTorch |
| `workloads/` | Curated end-to-end showcase workloads (`cad-slicer`, `bio-align`, `bio-md`, `qr-static`, `video-decode`, `fuse-filesystem`, `numpy-bench`, `db-hardening`) |
| `workload_profiles/` | Cloud GPU workload profile definitions |
| `papers/` | Numbered technical paper series, beginning with [Paper 00: Introducing Faber](https://faberlang.github.io/proof/papers/00-introducing-faber.pdf), published at [faberlang.github.io/proof](https://faberlang.github.io/proof/) |

## Simulations {#simulations}

The `simulations/` suite holds 10 complete Faber programs with self-contained
smokes and compact reference oracles (previously hosted in the compiler
repository, now maintained in `faberlang/proof`):

| Simulation | Distinctive work | Routes |
|------------|------------------|--------|
| `a2-flood` | Regional shallow-water flood solver with runtime-extent stencil kernels, a device-resident clock fed by `reduce via max`, open-edge characteristic ghosts, and 20 adaptive steps pinned against an independent binary64 reference | `cpu`, `metal`, `cuda` |
| `chemical-diffusion` | Coupled spatial chemistry using shifted `edge<wrap>()` stencil views and `do device`, checked against an independent reference | `cpu`, `metal`, `cuda` |
| `drone-mission` | Branchy aircraft mission evaluation where each GPU lane flies a complete mission (`relaxed` tier with `--safe` verification) | `cpu`, `metal`, `cuda` |
| `fusion-containment` | Particle orbits authored in Latin Faber (`fac machina`, `laxus` tier, on-device reductions), compared across CPU, Metal, and CUDA | `cpu`, `metal`, `cuda` |
| `global-flood` | Whole-sphere binary64 cubed-sphere flood solver built by device kernels with geometric ghost and seam tables and terrain on cell faces (`C8` aquaplanet reference) | `cpu` (threaded), `cuda` |
| `h264-encoder` | Constrained-baseline H.264 encoder on native multicore CPU workers (no GPU acceleration claimed) | host (`clif-jit`, `--target rust`) |
| `rocket-nozzle-flow` | Quasi-one-dimensional compressible nozzle flow: geometry, HLLE/SSP-RK2 host solver, and `f32` device primitives | `cpu`, `metal`, `cuda` |
| `schelling-nd` | Deterministic *d*-dimensional Schelling segregation on a torus with `do device` lane kernels and `reduce via argmin` | `cpu`, `metal`, `cuda` |
| `structural-fea` | Three-dimensional linear elasticity on 8-node hexahedral elements (`Hex8`), matrix-free Jacobi CG, and Gauss stress recovery | host (`clif-jit`, `--target rust`), `cpu`/`metal` |
| `swarm-decimal` | Deterministic many-actor simulation in `d64` fixed-point decimal arithmetic | `cpu`, `metal`, `cuda` |

## Running suites and benchmarks {#running}

Install a prebuilt `faber` binary from
[faberlang/releases](https://github.com/faberlang/releases/releases/latest) and
ensure `faber` is on your `PATH` (or set `FABER_BIN=/path/to/faber`):

```bash
# Smoke check across the Phase 1 suites
./scripta/check-smoke --device cpu
./scripta/check-smoke --device metal

# Run individual corpus suites
faber corpus bench --target clif-jit --device cpu
faber corpus simulations --target clif-jit --device cpu
faber corpus inference --target clif-jit --device metal
faber corpus training --target clif-jit --device metal

# Cross-target fixed-work timing
faber perf bench

# Throughput ramp and MLX ceiling comparison (macOS with MLX)
./scripta/corpus-ramp --suite inference --device metal
./scripta/corpus-ramp --suite training --device metal --json /tmp/training-ramp.json
./scripta/training-ceiling --compare /tmp/training-ramp.json
```

## Source and license {#source}

[github.com/faberlang/proof](https://github.com/faberlang/proof) — dual-licensed
under **MIT OR Apache-2.0**.
