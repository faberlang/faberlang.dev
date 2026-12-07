+++
title = "Math in the ether"
section = "language"
order = 12
sources = [
  "radix/corpus/numerus/",
]
+++

Faber treats a number's width the way measurement treats a value: an expression
evaluates cleanly in the arithmetic domain, and overflow or rounding boundaries
apply where a value is stored into or converted into a cell.

## Exact host integer arithmetic {#integers}

Host integer arithmetic is **exact across arbitrary static widths** — it does
not wrap, clamp, or trap at 64 bits. Nothing overflows mid-expression: in
`(u64_max + u64_max) / 2`, the sum widens automatically to hold the exact
intermediate, divides cleanly, and stores `u64_max` back into a `u64` cell
without trapping. Inferred intermediate widths widen by power-of-two containers
to hold the exact static interval (`u64 + u64 → u128`, `u64 - u64 → i128`,
`u64 + i8 → i128`, `u128 + u128 → u256`, up to `signed[65535]` /
`unsigned[65535]`).

The overflow policy belongs to the destination cell, applied **once** at the
store or explicit conversion:

| Cell | On store or conversion |
|---|---|
| `trapping<W>` (default for bare integer widths) | traps or reports on `⇥` when the exact value does not fit |
| `saturating<W>` | clamps to the cell's minimum or maximum |
| `wrapping<W>` | reduces modulo the cell's width (or range span) |

Cross-policy integer stores need no explicit `↦`: storing an integer value into
a `saturating`, `wrapping`, or `trapping` cell applies the destination's policy
directly to the exact value.

`inf` is the opt-in **unbounded** integer type: any integer width widens into
it and a store into `inf` never overflows. A literal beyond `u64` is legal in a
wide fixed integer slot (`i128`..`signed[65535]`, `u128`..`unsigned[65535]`,
`bits[65..=65535]`) that contains it, or in an `inf` slot; an untyped literal
past `u64` never silently becomes `inf` (`E0972`). Device kernels remain capped
at 64-bit integers and require explicit conversion when operands cannot widen
one-sidedly.

## Host floats vs kernel floats {#floats}

Float evaluation follows an explicit split between host code and device kernels:

- **Host code:** float expressions widen to `f64` and round **once** at the
  destination store (`f64` is the ceiling, so `f64` expressions round at `f64`
  per operation, and literal-only expressions fold exactly).
- **Device kernels** (on every device, including `--device cpu`): floats round
  at their declared width after each operation, with FMA contraction and
  reduction reordering permitted at the default tier (`--deterministic` pins
  both). Check kernel results against a tolerance policy rather than byte for
  byte against host values.

Float overflow policies apply at the store or conversion:

- Bare float widths (`f16`, `bf16`, `f32`, `f64`, `float[S, E, M]`) follow IEEE
  754 (producing `±∞` on overflow and `NaN` on invalid operations).
- `saturating<f64>` (and `saturating<f32>`, `saturating<f16>`, etc.) is
  equivalent to `saturating<W, W.min_finite … W.max_finite>`: overflow and `±∞`
  **clamp to the finite endpoints** (`f64.min_finite` / `f64.max_finite`), and
  **`NaN` traps** (or takes `⊥`).
- `trapping<W>` traps on any non-finite value (`±∞` or `NaN`) at the store or
  conversion. `wrapping` over any float width is refused (`E0666`).

## What it looks like {#shape}

The same exact sum stored into cells with different policies:

```faber locale=en
import from "norma:console"

main {
    let int a ← 200
    let int b ← 100
    let int exact ← (a + b) / 2
    let saturating<u8> sat ← a + b
    let wrapping<u8> wrap ← a + b
    console.out ⇇ "§ § §\n"(exact, sat, wrap)
}
```

```text
$ faber run
150 255 44
```

`(a + b)` is `300`, `(a + b) / 2` is `150`, `sat` clamps once to `255`, and
`wrap` reduces modulo `256` to `44`. A `trapping<u8>` cell turns the same
overflow into an error at the store:

```faber locale=en
import from "norma:console"

main {
    let int big ← 300
    let trapping<u8> cell ↤ big ⊥ 255
    console.print("§"(cell))
}
```

Without `⊥` (or a `do`/`catch`), storing `300` into `trapping<u8>` stops the
run with an out-of-range error and a non-zero exit status.

## Ranged integer and float cells {#ranged}

A policy word can take a range as its second argument so a cell holds only the
values it names: `saturating<W, lo ‥ hi>`, `trapping<W, lo ‥ hi>`, and
`wrapping<W, lo ‥ hi>` (integers only). `‥` excludes `hi`, `…` includes `hi`,
and `±∞` leaves a side unbounded.

- **Ranged integers** support literal bounds, static `const size` bounds, and
  run-time `let size` witness bounds. Kernels admit ranged integer cells and
  enforce the policy in device lowering.
- **Ranged floats** refine any binary float width (`f16`, `bf16`, `f32`, `f64`,
  `float[S, E, M]`) under `trapping` or `saturating` (`trapping<f32, 0.0 … 1.0>`,
  `saturating<f32, 0.0 ‥ 1.0>`). At the store, `trapping` traps outside the
  range and on `NaN`; `saturating` clamps into the range (for `‥ hi`, to the
  next representable float below `hi`, preserving `-0.0` when in range) and
  traps on `NaN`. Ranged float cells run on `clif-jit` and Rust, and are
  refused inside kernels (`E0684`).

```faber locale=en
import from "norma:console"

fn offset(trapping<i32, -2 ‥ 3> dy) → int {
    return dy
}

fn grow(trapping<u8, 0 ‥ 10> small) → trapping<u8, 0 ‥ 20> {
    return small
}

main {
    let i32 d ← 2
    let trapping<i32, -2 ‥ 3> dy ← d
    let trapping<u8, 1 … 5> top ← 5
    let trapping<u8, 0 ‥ 20> larger ← grow(7)
    let list<int> xs ← [10, 20, 30, 40]
    let trapping<u8, 0 ‥ 4> ix ← 2
    let trapping<f32, 0.0 … 1.0> unit ← 0.5
    let saturating<f32, 0.0 ‥ 1.0> clamped ← 2.5
    console.out ⇇ "§ § § § § § §\n"(dy + dy, offset(-2), top, larger, xs[ix], unit, clamped)
}
```

Whole-width spellings are equivalent to full ranges: `saturating<u8>` is
`saturating<u8, 0 … 255>`, bare `u8` is `trapping<u8, 0 … 255>`, and `inf` is
`trapping<inf, -∞ … ∞>`. Invalid ranges fail at check time with flat codes:

- `E0727` — range endpoint outside the type's width (`trapping<u8, 0 ‥ 300>`)
- `E0728` — negative low bound on an unsigned width (`trapping<u8, -1 ‥ 5>`)
- `E0730` — bare width with a range and no policy word (`u8<0 ‥ 8>`)
- `E0666` — `wrapping` applied to a float width
- `E0725` — float bound on an integer width
- `E0729` — unsupported ranged policy target (`tf32`, decimals, `inf`)
- `E0684` — ranged float cell inside a kernel
- `E0986` — ranged policy on an unsupported compilation target

Ranged integer cells execute on `clif-jit`, Rust, and the optional MIR
interpreter; ranged float cells execute on `clif-jit` and Rust. List length
ranges follow the same bracketed idea: see
[bounded lists](/language/types.html#bounded-lists).

## Complete width and domain inventory {#why}

| Type family | Widths & shorthands | Policies | Notes |
|---|---|---|---|
| Signed integers | `signed[W]` (`W ∈ 2..=65535`), `i8` `i16` `i32` `i64` `i128` `i256` `i512`, bare `int` / `signed` (`i64`) | `trapping`, `wrapping`, `saturating` (default `trapping`) | Exact host widening; kernels cap at 64 bits |
| Unsigned integers | `unsigned[W]` (`W ∈ 1..=65535`), `u8` `u16` `u32` `u64` `u128` `u256` `u512`, bare `unsigned` (`u64`) | `trapping`, `wrapping`, `saturating` (default `trapping`) | Exact host widening; kernels cap at 64 bits |
| Unbounded integer | `inf` | unbounded | Opt-in arbitrary-precision integer |
| Binary floats | `float[S, E, M]` / `float[E, M]` (`S ∈ {0,1}`, `E ∈ 1..=11`, `M ∈ 0..=52`, `S+E+M ≤ 64`), `f16` `bf16` `f32` `f64`, OCP exponent-only `float[0, 8, 0]` (`UE8M0`) | `trapping`, `saturating` (bare follows IEEE 754) | `saturating` clamps `±∞` to finite max/min and traps `NaN` |
| Fixed-point decimals | `decimal[W, S]` / `decimal[S]` (`W ∈ 2..=64`, `10^S ≤ 2^(W-1)-1`), `d64` (`decimal[64, 8]`) | `trapping` | Exact decimal arithmetic; `√` / `.sqrt()` on `d64` |
| Complex numbers | `complex<T>`, `cf32`, `cf64` (imaginary unit `ⅈ`) | none (pairs bare signed IEEE floats) | Supports `+ - * / ÷`, `.conj()`, `.abs()`, `.exp()`, `.ln()`, `.sqrt()`, `.sin()`, `.cos()` |
| Raw bits | `bits[W]` (`W ∈ 1..=65535`), `b8` `b16` `b32` `b64` `b128` `b256` `b512` | none — not numbers | Fixed-width bit ops (`∧ ∨ ⊻ ¬ ⇐ ⇒`); arithmetic refused (`E1107`) |

On Wasm, stored `d64` values support square root and whole-number rounding.
Fixed-point and scientific formatting use exact decimal digits and half-even
rounding, including sign and padding; scientific precision above 18 places is
refused.

Raw bits are a separate domain from numbers: a `bits[W]` value acts strictly at
width `W` on every shift and bitwise operation (`b ⇐ 4` on a `b8` drops high
bits; `¬ b` flips exactly 8 bits; `b + b` is refused with `E1107`). Bits and
numbers cross only through exact-width `↦` bitcasts (`bits[W]` ↔ `signed[W]` /
`unsigned[W]` / `float[S, E, M]` / `decimal[W, S]`).

See [Types and values](/language/types.html) for literals, conversions, and
container types.
