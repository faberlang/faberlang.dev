# ⅈ

Postfix ⅈ rotates a complex value by the imaginary unit.

**Term** `ⅈ` · **Kind** `operator` · **Category** `arithmetic`

## Syntax

```
<expression> ⅈ
```

## Model

A complex number is a pair $`z = a + b\,i`$ with $`i^{2} = -1`$. The postfix glyph
`ⅈ` multiplies its operand by $`i`$. On a signed binary float $`b`$ it
produces the pure imaginary $`(0, b)`$; on a complex value it rotates the point
by a quarter turn, $`(a, b) \mapsto (-b, a)`$. So `2.0 ⅈ` is $`2i`$ and
`(2.0 ⅈ) ⅈ` is $`-2`$. The result keeps the width of its operand, so an
`f32` gives a `cf32` and an `f64` a `cf64`. The
suffix binds as tightly as a call, so `a + b ⅈ` is $`a + (b\,i)`$.

## Recommended Patterns

- Build a complex value as `a + b ⅈ`, or with the record form
  `cf32 { re ← a, im ← b }`.
- Read the parts with `.re` and `.im`.
- Rotate by $`90^{\circ}`$ with a second `ⅈ` instead of building
  $`(-b, a)`$ by hand.

## Common Mistakes

- **Applying it to an integer (`E1822`):**
  `2 ⅈ` is refused; `ⅈ` applies only to signed binary
  floats and complex values, so write `2.0 ⅈ`.
- **Mixing widths in a store (`E0877`):** an `f64`
  operand gives a `cf64`, which does not store into a
  `cf32` place.

## Grammar

```ebnf
imaginary_suffix ::= 'ⅈ'
```

## Example

```fab
import from "norma:console"

main {
    let cf32 once ← 2.0 ⅈ
    let cf32 twice ← 2.0 ⅈ ⅈ
    console.out ⇇ "§\n"(once)
    console.out ⇇ "§\n"(twice)
}
```

See also: [`float`](float.md).

Fetch list: https://faberlang.org/agents/index.md
