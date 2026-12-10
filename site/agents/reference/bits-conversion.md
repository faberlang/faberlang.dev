# Bits

The Bits conversion hint is retired: a bit pattern is a b16, b32 or b64 value, and ↦ bN reads or writes it — u16↔f16, u16↔bf16, u32↔f32, u64↔f64 only.

**Term** `Bits` · **Kind** `conversion` · **Category** `conversion` · **Also** `Bits hint`

## Syntax

```
u16|u32|u64 ↦ b16|b32|b64 ↦ f16|bf16|f32|f64 and f16|bf16|f32|f64 ↦ b16|b32|b64 ↦ u16|u32|u64
```

## Model

A bit pattern of width W is an element of {0,1}^W held in a `bW`
value. A number type of the same width is one reading of that set: place value
for `u16`, IEEE 754 binary16 for `f16`. The value conversion
`↦` between numbers preserves the mathematical value, so
`15360 ↦ f16` is `15360.0`. Reading the *pattern* as another
type is a different map, and it goes through the bit word in two hops:

```text

  N_{32}
  →[\ `↦ b32`\ ] {0,1}^{32}
  →[\ `↦ f32`\ ] F_{32}.

```

Both hops are bijections, so the pair also runs the other way:
`(x ↦ b64) ↦ u64` reads a float's pattern as an integer. The hop exists
only between equal widths: `b16` pairs with `f16`, `bf16`
and the 16-bit integers, `b32` with `f32` and the 32-bit
integers, `b64` with `f64` and the 64-bit integers. `bf16`
is the top half of an `f32`, not an `f16` encoding, so
`f16 ↦ bf16` stays an ordinary rounding conversion.

## Recommended Patterns

  - From a number holding a pattern to a float: `(n ↦ b32) ↦ f32`.
  - From a float to its pattern: `(x ↦ b16) ↦ u16`, with
        `b32` or `b64` by width.
  - Keep the pair at one width and spell the bit word explicitly, so the
        reader sees where the value stops and the pattern starts.

## Common Mistakes

  - **Writing `via Bits` (`E1359`):** the hint is
        retired; the pattern is held in a `bN` marker.
  - **Pairing different widths (`E1347`):**
        `(n ↦ b16) ↦ f32` from a `u16`, or a `u32`
        through `b32` into `f16`.
  - **Expecting `x ↦ u32` to give the pattern
        (`E1367`):** from a float it is a value conversion, and a float
        needs a rounding word to become an integer.

## Grammar

```ebnf
conversio_expr ::= conversio_tail
conversio_tail ::= '↦' type_annotation via_clause? inline_default?
```

## Example

```fab
import from "norma:console"

fn bits_to_f16(u16 n) → f16 {
    return (n ↦ b16) ↦ f16
}

fn bf16_to_bits(bf16 x) → u16 {
    return (x ↦ b16) ↦ u16
}

fn bits_to_f32(u32 n) → f32 {
    return (n ↦ b32) ↦ f32
}

fn f64_to_bits(f64 x) → u64 {
    return (x ↦ b64) ↦ u64
}

main {
    let u32 n ← 1065353216
    console.out ⇇ "§\n"(bits_to_f32(n))
}
```

See also: [`↦`](conversion.md), [`float`](float.md), [`list<b8>`](list-b8.md).

Fetch list: https://faberlang.dev/agents/index.md
