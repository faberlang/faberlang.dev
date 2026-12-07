# Widths

Numeric widths are bare markers or parameterized width forms in type position;
`∷` ascribes a width to a literal.

## Integers and raw bits (up to 65535 bits)

- **Signed integers:** `signed[W]` (`W ∈ 2..=65535`), with power-of-two shorthands `i8`, `i16`, `i32`, `i64`, `i128`, `i256`, `i512` (bare `int` / `signed` defaults to `i64` on host).
- **Unsigned integers:** `unsigned[W]` (`W ∈ 1..=65535`), with shorthands `u8`, `u16`, `u32`, `u64`, `u128`, `u256`, `u512` (bare `unsigned` defaults to `u64` on host).
- **Unbounded integers:** `inf` (opt-in arbitrary precision; never the default).
- **Raw bits:** `bits[W]` (`W ∈ 1..=65535`), with shorthands `b8`, `b16`, `b32`, `b64`, `b128`, `b256`, `b512`. Bits are not numbers: `⇐`, `⇒`, `∧`, `∨`, `⊻`, and `¬` act at width `W`, arithmetic is refused (`E1107`), and scalar bitcasts (`↦` / `↤`) require exact width parity (`E1347` on mismatch).

```faber locale=en
import from "norma:console"

main {
    let i32 narrow ← 7 ∷ i32
    let i128 wide ← 100000000000000000000
    let signed[24] s24 ← -42
    let unsigned[12] u12 ← 4095
    let b8 mask ← 0x0F
    let b8 high ← ¬mask
    let u8 count ↤ mask
    let bits[12] raw12 ← 0x0FF
    console.print("§ § § § § § §"(narrow, wide, s24, u12, high, count, raw12))
}
```

## Floats, decimals, complex numbers, and `NaN`

- **Binary floats:** `float[S, E, M]` (`S ∈ {0, 1}`, `E ∈ 1..=11`, `M ∈ 0..=52`, `S + E + M ≤ 64`) and signed shorthand `float[E, M]`. Standard aliases are `f16` (`float[5, 10]`), `bf16` (`float[8, 7]`), `f32` (`float[8, 23]`), `f64` (`float[11, 52]`), and OCP exponent-only formats such as `float[0, 8, 0]` (`UE8M0`). `NaN` is the IEEE not-a-number value; float scalars provide `.finite()`, `.infinite()`, and `.nan()`.
- **Decimals:** `decimal[W, S]` (`W ∈ 2..=64`, `10^S ≤ 2^(W - 1) - 1`) and 64-bit shorthand `decimal[S]`; `d64` is `decimal[64, 8]`. On Wasm, stored `d64` supports square root and whole-number rounding. Fixed-point and scientific formatting use exact decimal digits and half-even rounding, including sign and padding; scientific precision above 18 places is refused.
- **Complex numbers:** `complex<T>` (`cf32`, `cf64`) pairs two signed IEEE binary float components (`a + b ⅈ` or `cf32 { re ← a, im ← b }`) with `.re`, `.im`, `.conj()`, `.abs()`, `.norm()`, `.exp()`, `.ln()`, `.sqrt()`, `.sin()`, and `.cos()`.

```faber locale=en
import from "norma:console"

main {
    let f32 single ← 1.5 ∷ f32
    let f64 nope ← NaN
    let float[0, 8, 0] ocp_scale ← 1.0
    let decimal[32, 2] price ← 19.95
    let cf64 z ← 3.0 + 4.0 ⅈ
    console.print("§ § § § § §"(single.finite(), nope.nan(), ocp_scale, price, z.abs(), z.conj()))
}
```

## Ranged integer and float policy cells

Wrap a width with `trapping`, `saturating`, or `wrapping` (integers only;
`wrapping` on a float is `E0666`) and two bounds (`‥` half-open, `…` inclusive,
`∞` / `-∞` unbounded on one side). Host arithmetic is exact; the policy checks
or clamps at the store. Supported native wide integer expressions and locals
retain exact intermediates; checked stores validate destination bounds before
narrowing. Unsupported inferred-wide expression trees are refused rather than
silently lowered to heap integers. Target width limits still apply:

```faber locale=en
import from "norma:console"

main {
    mut saturating<u8, 0 ‥ 8> level ← 5
    level ← level + 10
    let trapping<u8, 0 … 100> percent ← 75
    let saturating<f32, 0.0 … 1.0> unit ← 1.5
    console.print("§ § §"(level, percent, unit))
}
```

Parent: https://faberlang.dev/agents/types.md
Next: https://faberlang.dev/agents/types/null.md
