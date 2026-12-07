+++
title = "Demos"
section = "libraries"
order = 6
sources = []
+++

**Demos** ([github.com/faberlang/demos](https://github.com/faberlang/demos)) is
Faber's archive of point-in-time, self-contained, reproducible GPU hardware
demonstrations — complete with metered telemetry, exact mathematical oracles,
and actual dollar costs.

Every demo compiles straight from `.fab` source to NVIDIA PTX (`sm_80+`) with
**zero `nvcc`, zero PyTorch, zero cuBLAS, and no Rust build**. Each harness
uses Python 3 stdlib only, downloads a SHA-256 verified ~30 MB `faber` binary
from [faberlang/releases](https://github.com/faberlang/releases), and lets the
NVIDIA driver JIT directly to Blackwell `sm_103` SASS.

## Featured hardware runs {#featured}

| Demo | Target hardware | Measured result | Cost (`$9.29` / `$74.32` per hr) |
|------|-----------------|-----------------|----------------------------------|
| [`2026/12/b300-global-flood`](https://github.com/faberlang/demos/tree/main/2026/12/b300-global-flood) | `1× NVIDIA B300 SXM6` (`288 GB`) | **211.20 GB** native FP64 whole-Earth cubed-sphere (~1.13 km, **403M cells**), **173.3M cells/s**, `448 B` H2D, **`0 ppb` mass error** | **23.3¢** per `C8192` run (**\$1.09** sweep) |
| [`2026/12/b300-8x-nvlink-stencil`](https://github.com/faberlang/demos/tree/main/2026/12/b300-8x-nvlink-stencil) | `1×–8× NVIDIA B300 SXM6` (`2.31 TB`, `NV18`) | 2.15B-cell FP64 2D diffusion PDE via `--device cuda --partitions N` (zero MPI or NCCL boilerplate): **100.2 Gcells/s (1.60 TB/s)** on 1×; **14.55 TB** direct NVLink peer copies across 56 links (`13.6 KB` host-staged, **`0.0` seam error**) on 8× | **17.4¢–63.6¢** / run (**\$2.55** sweep) |

### Highlights {#highlights}

- **Direct `.fab` → PTX, zero toolchain:** No CUDA toolkit install, no C++
  compiler, no Python ML stack. One verified binary emits PTX directly.
- **High-memory FP64 scaling:** `b300-global-flood` scales a single CLI integer
  from `0.84 GB` (`C512`) up to `211.20 GB` (`C8192`) of native IEEE binary64
  (`f64`) on a single NVIDIA B300 SXM6.
- **Single-flag multi-GPU NVLink:** `b300-8x-nvlink-stencil` spans 1, 2, 4, or
  8 B300 GPUs in one process with `--device cuda --partitions N`, exercising
  all 56 `NV18` peer links with zero seam error.
- **Metered receipts:** Every published number is backed by committed
  `faber --stats-file` JSON receipts, exact oracles (`0 ppb` / `0.0` error),
  and real cloud billing from pod creation through teardown.

## Reproducing a run {#repro}

On any Ubuntu 24.04 machine with an NVIDIA driver (`>= 570`) — no `nvcc` or
third-party Python packages needed:

```bash
git clone https://github.com/faberlang/demos.git
cd demos/2026/12/b300-global-flood
./run.sh --preset full --hourly-rate 9.29
```

To adapt a demo to a smaller GPU or test locally on CPU:

```bash
# Auto-skip rungs above your GPU's VRAM (RTX 4090 / A100 / H100)
./run.sh --preset full --continue-on-oom

# Fast local CPU smoke check (C8, C16)
./run.sh --preset smoke --device cpu --threads 4 --steps-lo 5 --steps-hi 10

# Preview the VRAM ladder without executing
./run.sh --preset full --dry-run
```

## Archive contract {#archive-contract}

Each directory under `YYYY/MM/<slug>/` is a point-in-time snapshot designed for
long-term reproducibility rather than silent drift:

- **Self-contained workloads:** Every demo snapshots its own `sim/` package so
  later language or library changes never silently alter a published run.
- **Pinned provenance:** Exact `faber` commit and archive SHA-256 are recorded
  alongside each demo's `REPORT.md` and technical brief PDF.
- **Zero external dependencies:** Harness scripts rely strictly on Python 3's
  standard library and fetch prebuilt binaries from `faberlang/releases`.
- **Raw receipts:** Every benchmark table links back to its committed
  `faber --stats-file` JSON receipt and exact command line.

## Source and license {#source}

[github.com/faberlang/demos](https://github.com/faberlang/demos) — dual-licensed
under **MIT OR Apache-2.0**.
