+++
title = "Gradus — autograd and ML"
section = "libraries"
order = 3
sources = [
  "gradus/README.md",
  "gradus/docs/module-map.md",
  "gradus/src/",
]
+++

Gradus is Faber's native, self-contained library for automatic differentiation,
losses, optimizers, quantization formats, LoRA adaptation, neural-network
primitives, inference, and training mechanics. The name is the Latin for
*step, pace, degree* — the root of *gradient*. It is imported as `gradus:*`.

Gradus does not implement autograd itself. Reverse-mode differentiation is a
compiler transform inside Radix (`radix-air`): a function annotated
`@ radix backward` gets a generated companion function that computes its
gradients. Gradus wraps that mechanism in clean Faber source contracts so model
code calls library functions instead of writing compiler annotations by hand.

Gradus is **experimental until Faber 2** and follows a clean-break posture.
Read the [status](#status) section before planning work on it.

## Install {#install}

`faber` resolves `gradus:*` from a **library home** — a parent directory
containing this repository as `gradus/` (`<DIR>/gradus/src/**/*.fab`), passed
via `--library-home <DIR>` or configured under `[paths] library_home` in
`faber.toml`:

```bash
mkdir libs && git clone https://github.com/faberlang/gradus libs/gradus
faber doctor --library-home "$PWD/libs"
faber check --library-home "$PWD/libs" /path/to/your-package
```

Always pass an absolute path for `--library-home`, and keep only external
libraries inside it (Norma is embedded in `faber`, so a stale `norma/` checkout
beside `gradus/` would shadow the bundled copy).

```faber locale=en
import from "gradus:loss"
import from "norma:console"

main {
    let tensor<f32, [2, 2]> prediction ↤ [[1.0, 2.0], [3.0, 4.0]]
    let tensor<f32, [2, 2]> target ↤ [[1.0, 2.0], [3.0, 3.0]]
    let f32 value ← loss.mse(prediction, target)
    console.out ⇇ "§\n"(value)
}
```

## JAX-shaped, not PyTorch-shaped {#shape}

Models are pure functions of the form `(params, x) → y`. Parameters are
ordinary values you carry and pass; there is no module class hierarchy, no
implicit parameter registry, and no runtime tape. The backward pass is
generated code, not a replayed graph.

The practical consequence is that everything is explicit. A training step
takes the current parameters, the trainable gradients, and a learning rate,
and returns the updated parameters — nothing is mutated behind your back and
nothing is discovered at runtime.

Gradus is also **self-contained**: it imports nothing from Norma or any
sibling library, so a Gradus user imports only from `gradus:*` for ML logic.
Device residency, kernel fusion, and physical buffers belong to the compiler
and host runtimes, keeping Gradus device-neutral.

## Modules {#modules}

Each `gradus:<stem>` import resolves to `src/<stem>.fab`. Like Norma and
Triga, the layout is flat leaves with one concern per import path, and there
is no type re-export — import the leaf that owns the classes and functions you
use.

| Import | Owns |
|--------|------|
| `gradus:tensor` | Decoded F32 `NumericBlock` compute carrier, shape/dtype facts, value storage, element access. Plain values, **not** autograd-aware |
| `gradus:dtype` | Versioned `DType` tag (including `bf16` storage width) and casting contract |
| `gradus:shape` | Shape representation and rules: broadcast, reshape, expand with checked products |
| `gradus:storage` | Open opaque encoded numeric storage plus representation identity and block metadata |
| `gradus:math` | Pure operation families over tensors: elementwise, reduce, matmul, cast, concat/slice |
| `gradus:kernel` | Shape-parameterized BF16/F32 GEMV, normalization, attention, MLP, decode, prefill, and head device entries with F32 accumulation |
| `gradus:parameter` | Parameter identity and traversal |
| `gradus:serialize` | Versioned bytes wire format |
| `gradus:gradient` | The `@ radix backward` wrapper: forward call plus its companion gradient call |
| `gradus:loss` | Shape-generic `mse`, decoded-carrier `mse_carrier`, and masked next-token `cross_entropy` |
| `gradus:optimize` | Optimizers: SGD state/step, decoupled AdamW (`AdamWConfig`, `AdamWState`, `adamw_update`), and fused L2 gradient clipping (`adamw_update_clipped`) |
| `gradus:schedule` | Deterministic warmup and cosine learning-rate schedules |
| `gradus:random` | Deterministic seed state, xorshift64 draws, and RNG wire format |
| `gradus:checkpoint` | Versioned checkpoint envelope and save/load wire format |
| `gradus:metrics` | Defined metrics over tensor values (`accuracy`, `Metric`) |
| `gradus:data` | Deterministic shuffle and order-preserving batch slicing over rank-1 token-id tensors |
| `gradus:nn` | Differentiable primitives: `linear`, `gelu`, `layernorm`, `rmsnorm`, `silu`, `swiglu`, embedding, dropout |
| `gradus:attention` | Facade; the leaves are `gradus:attention/rope` and `gradus:attention/gqa` |
| `gradus:mlp` | Two-layer MLP forward and annotated training-path companion |
| `gradus:transformer` | Dense transformer blocks (RMSNorm, causal GQA + RoPE, SwiGLU MLP, residuals) |
| `gradus:lora`, `gradus:lora_block`, `gradus:lora_sft` | Frozen-base rank-R LoRA adapters (merge/unmerge, kernels, wire format), LoRA transformer block forward/backward, and multi-layer LoRA SFT trainer |
| `gradus:quant/*` | **39 quantization formats** in pure Faber kernels: MLX/Safetensors `GroupAffine` (`group_affine`), FP4/FP8 block formats (`block_fp4`, `block_fp8`, `dual_scaled_fp4`), legacy GGUF block quants (`q1_0`, `q2_0`, `q4_0`, `q4_1`, `q5_0`, `q5_1`, `q8_0`), K-quants (`q2_k`–`q6_k`), IQ* (`iq1_s`–`iq4_xs`), and ternary (`tq1_0`, `tq2_0`) |
| `gradus:calibration` | Residual-energy expert calibration bake (per-expert output-energy scores and K-recommendation curves) |
| `gradus:tokenizer` | Facade; the leaves are `tokenizer/identity`, `tokenizer/unicode`, `tokenizer/bpe` |
| `gradus:sampling`, `gradus:vocab_selection` | Token sampling policies (greedy, filters, draws) and on-device chunked vocabulary selection |
| `gradus:decode`, `gradus:decode_dense`, `gradus:decode_step`, `gradus:decode_hybrid`, `gradus:decode_token`, `gradus:decode_stages` | Dense and hybrid decode loops, single-step prefix softmax, and token stage records |
| `gradus:speculative`, `gradus:draft_verify`, `gradus:dspark_drafter` | Speculative decoding, draft verification, and dFlash/dSpark drafter contracts |
| `gradus:generation`, `gradus:cache` | Generation configuration/cursor facades (`generation/config`, `generation/decoder`) and KV-cache / hybrid arena facades (`cache/kv`, `cache/identity`, `cache/structure`, `cache/session`, `cache/hybrid_arenas`) |
| `gradus:model/*` | Bounded model admission and architecture leaves: GGUF (`model/gguf`, `model/gguf_manifest`), Safetensors (`model/safetensors`), capsules (`model/capsule`), payload/views (`model/tensor_payload`, `model/tensor_view`), dense Llama/Qwen2 (`model/dense_llama`, `model/dense_qwen2`), and Qwen3.5 MoE (`model/moe`, `model/qwen35moe`, `model/qwen35moe_state/*`) |
| `gradus:gradus` | Package map facade only — holds no classes |

The `gradus:tensor` / `gradus:gradient` split is the key boundary: tensor
values are plain data, and differentiability is a property of the *function*
you annotate, not of the values flowing through it.

## Shapes {#static-shapes}

Tensor functions are generic over their sizes. `loss.mse` takes
`tensor<f32, [M, N]>` operands with `size M, size N` parameters, and
`nn.linear` is generic over `M`, `K`, and `N` the same way, so a model whose
shapes are not already covered does not need a matching overload added to the
library.

Alongside the typed-tensor forms, several operations have a `_carrier`
variant over `tensor.NumericBlock`, the decoded F32 host-list carrier that the
CPU and reference tiers execute on. Those variants report failure through a
typed error (`LossError`, `NnError`) instead of a shape type.

## Status {#status}

Gradus is experimental until Faber 2 and its API may change. "Shipped" means
committed, compile-validated, and test-pinned; executed runs are claim-specific
and backed by committed receipts under `exempla/`.

| Layer | State |
|-------|-------|
| Foundations (`dtype`, `shape`, `tensor`, `storage`, `math`, `random`, `serialize`) | **Shipped** — decoded F32 carriers and opaque encoded storage metadata |
| Autograd & training (`gradient`, `loss`, `optimize`, `schedule`, `metrics`, `checkpoint`, `lora*`) | **Shipped + executed CPU proof** — `@ radix backward` gradient seam (~1e-11 vs finite differences), SGD, decoupled AdamW + L2 gradient clipping, masked next-token CE, and an executed 100-step MLP training loop matching the f64 oracle (`0.017928625511508454`) |
| NN primitives (`nn`, `mlp`, `attention`, `transformer`) | **Shipped + in-memory proofs** — GQA, RoPE, RMSNorm, SwiGLU with executed `exempla/dense-*` proofs |
| Quantization (`gradus:quant/*`) | **Shipped + Metal/GGUF corpus** — 39 MLX and GGUF quantization formats in pure Faber kernels |
| Model admission (`model/capsule`, `gguf`, `safetensors`, `config`) | **Shipped + real-file receipts** — bounded capsules (4,096-entry directory cap, 64 MiB per-read cap) with `tensor_view.links` binding payloads to manifests |
| Inference & speculative decode (`decode_dense`, `decode_step`, `cache`, `sampling`, `vocab_selection`, `dspark_drafter`, `speculative`) | **Shipped + resident Metal receipts** — typed F32 dense decode, `O(active)` prefix softmax, on-device chunked vocab selection, and resident Metal decode proofs (`flint-resident`, `inkling2-resident`, `qwen36-resident`, `slice-a-smollm2-8bit-resident`) |
| GPU-scale training | **Not claimed** — device execution and kernel lowering are Radix scope |

The gradient seam — forward loss, generated companion backward across an
`import` boundary, and a per-element comparison against finite differences —
compiles and executes end to end, matching finite differences to roughly 1e-11.

Device execution is owned by the Radix compiler and host runtimes: see
[device execution](/toolchain/cli.html#device-execution) for `faber run --device`
and the [device kernel support summary](/toolchain/target-matrix.html#device-kernel-support).

## Who it is for {#audience}

Gradus is for Faber model authors building differentiable pure-function models,
quantized kernels, or inference pipelines over `gradus:*` contracts, and for
integrators validating Radix AIR autograd, Metal/CUDA kernel lowering, and
bounded model admission. It is not yet for production deployment, GPU-scale
training, or PyTorch-style OOP module hierarchies.

## Source {#source}

[github.com/faberlang/gradus](https://github.com/faberlang/gradus) — dual-licensed
under **MIT OR Apache-2.0**. See [Open source](/open-source.html).
