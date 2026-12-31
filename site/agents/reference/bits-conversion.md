# Bits

The Bits conversion hint is retired: a bit pattern is a b16, b32 or b64 value, and ↦ bN reads or writes it — (i16|u16)↔(f16|bf16), (i32|u32)↔f32, (i64|u64)↔f64 only.

**Term** `Bits` · **Kind** `conversion` · **Category** `conversion` · **Also** `Bits hint`

## Syntax

```
(i16|u16) ↦ b16 ↦ (f16|bf16), (i32|u32) ↦ b32 ↦ f32, (i64|u64) ↦ b64 ↦ f64, and each route mut reverse
```

## Model

A bit pattern of width $`W`$ is an element of $`\{0,1\}^W`$ held in a `bW`
value. A number type of the same width is one reading of that set: place value
for `u16`, IEEE 754 binary16 for `f16`. The value conversion
`↦` between numbers preserves the mathematical value, so
`15360 ↦ f16` is `15360.0`. Reading the *pattern* as another
type is a different map, and it goes through the bit word in two hops:
``` math
\mathbb{N}_{32}
  \xrightarrow{\ \texttt{↦ b32}\ } \{0,1\}^{32}
  \xrightarrow{\ \texttt{↦ f32}\ } \mathbb{F}_{32}.
```
Both hops are bijections, so the pair also runs the other way:
`(x ↦ b64) ↦ u64` reads a float’s pattern as an integer. The hop exists
only between equal widths: `b16` pairs with `f16`, `bf16`
and `i16`/`u16`, `b32` with `f32` and
`i32`/`u32`, `b64` with `f64` and
`i64`/`u64`. `bf16`
is the top half of an `f32`, not an `f16` encoding, so
`f16 ↦ bf16` stays an ordinary rounding conversion.

## Recommended Patterns

- A signed round trip: `((n ↦ b16) ↦ f16) ↦ b16 ↦ i16`,
  for `n` of type `i16`.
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

@ public
fn bits_to_f16(u16 n) → f16 {
    return (n ↦ b16) ↦ f16
}

@ public
fn bf16_to_bits(bf16 x) → u16 {
    return (x ↦ b16) ↦ u16
}

fn bits_to_f32(u32 n) → f32 {
    return (n ↦ b32) ↦ f32
}

@ public
fn f64_to_bits(f64 x) → u64 {
    return (x ↦ b64) ↦ u64
}

main {
    let u32 n ← 1065353216
    console.out ⇇ "§\n"(bits_to_f32(n))
}
```

See also: [`↦`](conversion.md), [`float`](float.md), [`list<b8>`](list-b8.md).

Fetch list: https://faberlang.org/agents/index.md
