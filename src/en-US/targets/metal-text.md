+++
title = "Metal"
description = "Metal target (Metal MSL): Apple GPU compute shader source (MSL) from KIR; executed in process via `faber run --device metal`."
section = "targets"
order = 78
sources = []
+++

Apple GPU compute shader source (MSL) from KIR; executed in process via `faber run --device metal`.

Part of the [GPU lane](/targets/gpu.html). Every panel below is compiler output.

## How to read it {#reading}

Buffer bindings, threadgroup indexing, and bounds guards generated from one `kernel` declaration. Compare it beside the PTX output below.

## Measured support {#support}

`metal-text` is a **device-kernel emitter**, not a general-language target. It lowers `kernel` declarations and related GPU views, and deliberately nothing else, so it is not scored against the general corpus — a percentage there would read as a completion score it is not. Its measured support is the [device kernel support summary](/toolchain/target-matrix.html#device-kernel-support).

## A compute kernel {#nucleum}

A `kernel` declaration. Device lanes only — this is a different kind of source, not a variant of the programs above.

**Faber source**

```faber locale-tabs
@ publica
nucleum saxpy(tf32[4] a, tf32[4] b, varia tf32[4] out, f32 alpha) → vacuum {
    itera ex a apud [i] filum lane sit x {
        out[i] ← alpha * x + b[i]
    }
}

incipit {
    sit tf32[4] a ↤ [1.0, 2.0, 3.0, 4.0]
    sit tf32[4] b ↤ [10.0, 20.0, 30.0, 40.0]
    varia tf32[4] out ↤ [0.0, 0.0, 0.0, 0.0]
    saxpy(a, b, varia out, 3.0)
}
```

**Metal** — 13 lines in, 33 out (2.5×)

```metal-text
// Generated from KIR by the Metal printer. Do not edit.
#include <metal_stdlib>
using namespace metal;

kernel void kir_k0(
    device const float* b_b0 [[buffer(0)]],
    device const float* b_b1 [[buffer(1)]],
    device float* b_b2 [[buffer(2)]],
    constant uint2* k_stage [[buffer(3)]],
    uint3 kir_tid [[thread_position_in_threadgroup]],
    uint3 kir_gid [[threadgroup_position_in_grid]],
    uint3 kir_gsz [[threads_per_threadgroup]],
    uint kir_sl [[thread_index_in_simdgroup]])
{
    long v3;
    float v5;
    const ulong v0 = ((((ulong)kir_gid.x) * ((ulong)kir_gsz.x)) + ((ulong)kir_tid.x));
    if ((((((ulong)kir_gid.x) * ((ulong)kir_gsz.x)) + ((ulong)kir_tid.x)) >= 4ul)) {
        return;
    } else {
        v3 = ((long)((((ulong)kir_gid.x) * ((ulong)kir_gsz.x)) + ((ulong)kir_tid.x)));
        const float v4 = b_b0[v0];
        v5 = v4;
        const float v6 = (*(constant float*)((constant uchar*)k_stage + 0));
        const float v7 = (v6 * v5);
        const float v8 = v7;
        const float v9 = b_b1[v3];
        const float v10 = (v8 + v9);
        const float v11 = v10;
        b_b2[v3] = v11;
        return;
    }
}
```

---

[All targets](/targets/) · [Measured support per term](/toolchain/target-matrix.html)
