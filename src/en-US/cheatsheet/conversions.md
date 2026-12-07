+++
title = "Conversions"
section = "cheatsheet"
order = 37
sources = []
+++

`↤` and `↦` convert a value to another type at runtime. They parse, round, or
re-encode — and can fail — which is what distinguishes a conversion from
compile-time type ascription (`∷`).

## Convert-assign `↤` and expression `↦` {#converting}

When the destination already names its type (a typed binding, a field, or an
existing place), use **convert-assign `↤`** instead of repeating the type with
`← e ↦ T`. Keep `↦` where no typed destination exists: arguments, chains,
sub-expressions, or `sit _` (`let _`).

```faber locale-tabs
importa ex "norma:console"

incipit {
    sit numerus n ↤ "42"
    sit textus s ↤ 42
    sit f64 f ↤ "3.14159"
    sit textus roundtrip ← "42" ↦ numerus ↦ textus
    console.print("§ § § §"(n, s, f, roundtrip))
}
```

## Float and decimal to integer {#rounding}

An integer becomes a float with `↤` or `↦`. A float or decimal becomes an
integer only with a rounding word after `via`, because the compiler will not
pick a rounding rule for you. A bare `x ↦ numerus` or `sit numerus n ↤ x` on a
float is `E1367`.

The rounding words are `floor` (toward $-\infty$), `ceil` (toward $+\infty$),
`trunc` (toward zero), and `half_even` (nearest integer, ties to even). For
common math expressions, the rounding brackets `⌊x⌋` (floor), `⌈x⌉` (ceil), and
`⌊x⌉` (half-even) default to `i64` or round directly into a float/decimal slot.

```faber locale-tabs
importa ex "norma:console"

incipit {
    sit f64 x ← 2.5
    sit f64 y ← 3.5
    sit f64 z ← -2.5
    sit numerus a ↤ x via floor
    sit numerus b ↤ x via ceil
    sit numerus c ↤ x via half_even
    sit numerus d ↤ y via half_even
    sit numerus e ↤ z via trunc
    console.print("§ § § § §"(a, b, c, d, e))
    console.print("§ § §"(⌊z⌋, ⌈x⌉, ⌊y⌉))
}
```

Leaving the rounding word off is rejected with `E1367`:

```faber outcome=rejects
incipit {
    sit f64 x ← 2.5
    sit numerus n ↤ x
    sit _ ? ← n
}
```

## Recovery on failure {#recovery}

`⊥` after `↤` or `↦` supplies the value to use when the conversion fails.
Without it, a failed conversion travels down the
[error channel](/cheatsheet/errors.html).

```faber locale-tabs
importa ex "norma:console"

incipit {
    sit numerus good ↤ "42" ⊥ 0
    sit numerus bad ↤ "not a number" ⊥ 0
    console.print("§ §"(good, bad))
}
```

`⊥` is not the error channel. `⇥` only ever names the error type a function may
fail with; `⊥` only ever holds a fallback value. Read `⊥ 0` as *on failure, 0*.

## `via` encoding hints (`hex`, `bin`, `oct`, `le`, `be`, `code`) {#via-hints}

Conversions also take `via` hints for integer radices (`hex`, `bin`, `oct`),
byte order (`le`, `be`), and character code points (`code`):

```faber locale-tabs
importa ex "norma:console"

incipit {
    sit u32 from_hex ↤ "ff" via hex ⊥ 0
    sit u32 from_bin ↤ "1010" via bin ⊥ 0
    sit u32 from_oct ↤ "77" via oct ⊥ 0
    sit littera ch ← 'A'
    sit u32 cp ↤ ch via code
    sit u32 n ← 256
    sit lista<b8, [4]> raw ↤ n via le
    sit u32 back ↤ raw via le ⊥ 0
    console.print("§ § § § §"(from_hex, from_bin, from_oct, cp, back))
}
```

## Text to boolean {#bool}

Text becomes a boolean only when it matches the code locale's word for one. In
an English file `"true"` and `"false"` convert; any other text fails, so `"yes"`
takes the `⊥` value below.

```faber locale=en
import from "norma:console"

main {
    let bool a ↤ "true" ⊥ false
    let bool b ↤ "false" ⊥ true
    let bool c ↤ "yes" ⊥ false
    console.print("§ § §"(a, b, c))
}
```

## Bits, parameterized widths, and half floats {#bits}

Exact-width scalar bitcasts pair `bits[W]` (`b8`..`b512` and any `W ∈ 1..=65535`)
with `signed[W]`, `unsigned[W]`, `float[S, E, M]` (`bits[S + E + M]`), and
`decimal[W, S]` (`d64 ↔ b64`, `decimal[32, 2] ↔ b32`). A width mismatch such as
`u16 ↦ b32` is `E1347`. Converting into `f16` or `bf16` rounds to that format.

```faber locale-tabs
importa ex "norma:console"

incipit {
    sit u32 n ← 255
    sit b32 raw ↤ n
    sit signatus[24] s24 ← 100
    sit bits[24] b24 ↤ s24
    sit decimalis[2] price ← 12.34
    sit b64 price_bits ↤ price
    sit f16 half ↤ 0.1
    console.print("§ § § §"(raw, b24, price_bits, half ↦ f64))
}
```

## `complex` conversions {#complex}

Complex numbers (`complexus<T>`, shorthands `cf32` and `cf64`) convert from a
real float (`f ↦ cf32`), between complex precisions (`cf32 ↦ cf64`), and to or
from byte-aligned `lista<b8>` with `via le` or `via be`:

```faber locale-tabs
importa ex "norma:console"

incipit {
    sit cf32 from_real ↤ 3.0
    sit cf64 z ← 1.0 + 2.0 ⅈ
    sit cf32 narrow ↤ z
    sit lista<b8> bytes ↤ narrow via le
    console.print("§ § §"(from_real.re, narrow.im, bytes.longitudo()))
}
```

## `record ↔ class` conversion {#record-class}

A `ratio<…>` (`record<…>`) and a `genus` (`class`) with the exact same labels
and field types convert field by field in either direction, regardless of label
order:

```faber locale-tabs
importa ex "norma:console"

genus Punctum {
    sit numerus x
    sit numerus y
}

incipit {
    sit ratio<y: numerus, x: numerus> r ← { y ← 2, x ← 1 }
    sit Punctum p ↤ r
    sit ratio<x: numerus, y: numerus> back ↤ p
    console.print("§ §"(p.x, back.y))
}
```

## Conversion `↦` vs compile-time ascription `∷` {#not-casting}

| | Conversion `↤` / `↦` | Type ascription `∷` |
|---|---|---|
| When | Runtime | Compile time |
| Can fail | Yes — that is why `⊥` and `⇥` exist | No |
| Means | "Parse, round, or re-encode this into that" | "Assert a type fact the compiler can prove" |

`expr ∷ T` states a type fact the compiler verifies statically with zero runtime
cost. If a numeric ascription narrows, loses float precision, or crosses
integer ↔ float, the compiler rejects it with `E1392` and directs you to `↦` or
`↤`.

```faber locale-tabs
importa ex "norma:console"

incipit {
    sit i32 narrow ← 7
    sit numerus widened ← narrow ∷ numerus
    console.print("§"(widened))
}
```

Related: [Types and widths](/cheatsheet/types.html) ·
[Errors and catching](/cheatsheet/errors.html)
