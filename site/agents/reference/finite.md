# finite

finite()-style NaN detection on float payloads via the bN field-read gate (exponent 0xFF, fraction ≠ 0).

**Term** `finite` · **Kind** `conversion` · **Category** `conversion`

## Syntax

```
x ↦ b32 ↦ u32 field reads: (bits ⇒ 23) ∧ 255 and bits ∧ 8388607
```

## Model

An IEEE 754 binary32 value is a triple of bit fields: a sign $`s`$, an exponent
$`e \in [0, 255]`$ and a fraction $`f \in [0, 2^{23})`$. Classification reads only
$`e`$ and $`f`$:
``` math
\mathrm{finite} \iff e \ne 255,
  \qquad
  \mathrm{infinite} \iff e = 255 \wedge f = 0,
  \qquad
  \mathrm{nan} \iff e = 255 \wedge f \ne 0 .
```
The built-in float methods `x.finite()`, `x.infinite()` and
`x.nan()` answer these directly. This exemplum builds the same
predicates by hand to show what sits underneath: `(x ↦ b32) ↦ u32`
exposes the pattern, `bits ⇒ 23 ∧ 255` extracts $`e`$ and
`bits ∧ 8388607` extracts $`f`$. The canonical quiet NaN is
`0x7FC00000`, which is $`2143289344`$ as an integer, with $`e = 255`$ and
$`f = 2^{22}`$. NaN is also the one float that differs from itself, so
`x ≢ x` detects it.

## Recommended Patterns

- In ordinary code, classify with `x.finite()`,
  `x.infinite()` and `x.nan()`.
- Go through `(x ↦ b32) ↦ u32` only when the fields themselves
  matter, for example to inspect a payload.
- Keep the field masks next to the shift that produces them so the
  exponent and fraction reads stay obviously separate.

## Common Mistakes

- **Testing only the exponent:** $`e = 255`$ is true for NaN and for
  both infinities; the fraction field tells them apart.
- **Using `x ↦ u32` for the bits (`E1367`):** from a
  float it is a value conversion and needs a rounding word; the pattern
  comes from `x ↦ b32`.
- **Choosing the wrong width (`E1347`):** an `f64`
  pairs with `b64`, so `(x ↦ b32) ↦ u32` on one is refused.
- **Masking the float itself (`E1174`):** bitwise
  operators need integer operands, so `x ∧ 255` on a float is
  refused; cross to an integer through `b32` first.

## Grammar

```ebnf
conversio_expr ::= conversio_tail
conversio_tail ::= '↦' type_annotation via_clause? inline_default?
```

## Example

```fab
import from "norma:console"

fn finite(f32 x) → bool {
    let _ bits ← (x ↦ b32) ↦ u32
    let _ exponent ← bits ⇒ 23 ∧ 255 ∷ u32
    let _ omnino ← 255 ∷ u32
    return exponent ≢ omnino
}

fn nan(f32 x) → bool {
    let _ bits ← (x ↦ b32) ↦ u32
    let _ exponent ← bits ⇒ 23 ∧ 255 ∷ u32
    let _ fraction ← bits ∧ 8388607 ∷ u32
    let _ omnino ← exponent ≡ 255 ∷ u32
    let _ non_nihil ← fraction ≢ 0 ∷ u32
    return omnino and non_nihil
}

main {
    let _ one_and_half ← (1069547520 ∷ u32 ↦ b32) ↦ f32

    let _ quiet_nan ← (2143289344 ∷ u32 ↦ b32) ↦ f32

    let _ infinitas ← (2139095040 ∷ u32 ↦ b32) ↦ f32
    console.out ⇇ "§\n"(finite(one_and_half))
    console.out ⇇ "§\n"(finite(quiet_nan))
    console.out ⇇ "§\n"(finite(infinitas))
    console.out ⇇ "§\n"(nan(quiet_nan))

    let _ back ← (quiet_nan ↦ b32) ↦ u32
    console.out ⇇ "§\n"(back)
    console.out ⇇ "§\n"(back ≡ 2143289344 ∷ u32)
}
```

See also: [`↦`](conversion.md), [`float`](float.md), [`fn`](fn.md).

Fetch list: https://faberlang.org/agents/index.md
