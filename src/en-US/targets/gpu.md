+++
title = "GPU — the device lane (KIR)"
section = "targets"
order = 63
sources = []
+++

A `kernel` declaration lowers through KIR (Kernel IR) to in-process CPU, Metal, CUDA (direct PTX), and AMD (HIP) device sessions, plus WGSL compute shader text.

The shader text below is the lowering surface. Real device execution — `faber run --device metal|cuda` — is the narrower product proof, recorded in the [device kernel support summary](/toolchain/target-matrix.html#device-kernel-support).

## Targets {#targets}

| Target | Emits | Scenarios shown |
|---|---|---|
| [Metal](/targets/metal-text.html) | Metal MSL | 1 of 1 |
| [CUDA PTX](/targets/ptx-text.html) | NVIDIA PTX | 1 of 1 |
| [WGSL](/targets/wgsl-text.html) | WGSL compute shader | 0 of 1 |

A target showing fewer scenarios than the others is not broken. It means the emitter declines that shape, which the pages state directly rather than hiding.

## Measured support {#support}

Device-kernel emitters are not scored against the general corpus — they lower a kernel surface and nothing else. Their measured support is the [device kernel support summary](/toolchain/target-matrix.html#device-kernel-support).

---

[All targets](/targets/) · [Measured support per term](/toolchain/target-matrix.html)
