+++
title = "CUDA PTX"
description = "CUDA PTX target (NVIDIA PTX): NVIDIA PTX assembly printed directly from KIR (no LLVM/clang/nvcc); executed in process via `faber run --device cuda`."
section = "targets"
order = 79
sources = []
+++

NVIDIA PTX assembly printed directly from KIR (no LLVM/clang/nvcc); executed in process via `faber run --device cuda`.

Part of the [GPU lane](/targets/gpu.html). Every panel below is compiler output.

## How to read it {#reading}

Direct PTX emission targeting `sm_80+` that the NVIDIA driver JIT-compiles straight to GPU SASS, with zero CUDA toolkit dependency.

## Measured support {#support}

`ptx-text` is a **device-kernel emitter**, not a general-language target. It lowers `kernel` declarations and related GPU views, and deliberately nothing else, so it is not scored against the general corpus — a percentage there would read as a completion score it is not. Its measured support is the [device kernel support summary](/toolchain/target-matrix.html#device-kernel-support).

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

**CUDA PTX** — 13 lines in, 68 out (5.2×)

```text
// Generated from KIR by the PTX printer. Do not edit.
.version 7.8
.target sm_80
.address_size 64

.visible .entry kir_k0(
    .param .u64 kir_k0_p0,
    .param .u64 kir_k0_p1,
    .param .u64 kir_k0_p2,
    .param .u64 kir_k0_p3__radix_constants
)
.maxntid 64, 1, 1
{
    .reg .pred %p<2>;
    .reg .b32 %r<9>;
    .reg .f32 %f<7>;
    .reg .b64 %rd<28>;
    ld.param.u64 %rd1, [kir_k0_p0];
    cvta.to.global.u64 %rd2, %rd1;
    ld.param.u64 %rd3, [kir_k0_p1];
    cvta.to.global.u64 %rd4, %rd3;
    ld.param.u64 %rd5, [kir_k0_p2];
    cvta.to.global.u64 %rd6, %rd5;
    ld.param.u64 %rd7, [kir_k0_p3__radix_constants];
    cvta.to.global.u64 %rd8, %rd7;
    ld.global.f32 %f1, [%rd8+0];
    mov.u32 %r1, %ctaid.x;
    mov.u32 %r2, %ntid.x;
    mov.u32 %r4, %tid.x;
    cvt.u64.u32 %rd10, %r1;
    cvt.u64.u32 %rd11, %r2;
    mul.lo.u64 %rd12, %rd10, %rd11;
    cvt.u32.u64 %r3, %rd12;
    add.u32 %r5, %r3, %r4;
    cvt.u64.u32 %rd13, %r1;
    cvt.u64.u32 %rd14, %r2;
    mul.lo.u64 %rd15, %rd13, %rd14;
    cvt.u64.u32 %rd16, %r4;
    add.u64 %rd17, %rd15, %rd16;
    mov.u64 %rd18, 4;
    setp.ge.u64 %p1, %rd17, %rd18;
    @!%p1 bra $L__BB2;
    ret;
    bra $L__BB1;
$L__BB2:
    cvt.u64.u32 %rd19, %r1;
    cvt.u64.u32 %rd20, %r2;
    mul.lo.u64 %rd21, %rd19, %rd20;
    cvt.u64.u32 %rd22, %r4;
    add.u64 %rd23, %rd21, %rd22;
    mov.s64 %rd9, %rd23;
    cvt.u64.u32 %rd24, %r5;
    cvt.u32.u64 %r6, %rd24;
    mad.wide.u32 %rd25, %r6, 4, %rd2;
    ld.global.f32 %f3, [%rd25];
    mov.f32 %f2, %f3;
    mul.f32 %f4, %f1, %f2;
    cvt.u32.u64 %r7, %rd9;
    mad.wide.u32 %rd26, %r7, 4, %rd4;
    ld.global.f32 %f5, [%rd26];
    add.f32 %f6, %f4, %f5;
    cvt.u32.u64 %r8, %rd9;
    mad.wide.u32 %rd27, %r8, 4, %rd6;
    st.global.f32 [%rd27], %f6;
    ret;
$L__BB1:
    ret;
}
```

---

[All targets](/targets/) · [Measured support per term](/toolchain/target-matrix.html)
