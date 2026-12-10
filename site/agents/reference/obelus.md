# ÷

Tensor division semantics: floored integer ⊘, / and %, exact ÷ into float, IEEE float division by zero.

**Term** `÷` · **Kind** `operator` · **Category** `tensor`

## Syntax

```
<expression> ⊘ <expression> | <expression> ÷ <expression>
```

## Model

Integer division rounds toward negative infinity, so the quotient and the
remainder satisfy

```text

  a ⊘ b = ⌊ a / b ⌋,   
  a mod b = a - b ⌊ a / b ⌋ ,

```

and the remainder takes the sign of the divisor: -7 / 2 = -4,
-7 % 2 = 1 and -7 % -2 = -1, not the truncating -3 of C-style division.
On tensors `⊘` is the elementwise glyph for the same floor division as
`/`. `÷` is true division: it never truncates, and an `i32`
tensor divided by an integer gives `f64`. Float division is bare IEEE, so
`x / 0.0` gives `inf`, `-inf` or `NaN` instead of
stopping; integer division by zero does stop the run.

## Recommended Patterns

  - Use `a / b` or `a ⊘ b` for floored integer quotients, and
        `%` for the matching remainder.
  - Use `a ÷ b` when the real quotient is wanted, and store it in a
        `tensor<f64, ...>`.
  - Expect IEEE results from float tensors and test for them rather than
        for a trap.

## Common Mistakes

  - **Storing `÷` in a narrower float (`E0877`):**
        `let tensor<f32, [4]> r ← a ÷ 2` on an `i32` tensor is
        refused because the quotient is `f64`.
  - **Applying `⊘` to scalars (`E1157`):** the glyph is
        for aggregates; scalars use `/`.
  - **Mixing element types (`E1153`):** `f32` over
        `i32` tensors needs an explicit `↦` first.
  - **Expecting truncation:** `-7 / 2` is `-4`, and the
        remainder follows the divisor's sign.

## Grammar

```ebnf
multiplicative_expr ::= vel_expr (('*' | '/' | '÷' | '%' | '⋅' | '×' | '⊗' | '⊙' | '⊘') vel_expr)*
```

## Example

```fab
import from "norma:console"

main {
    let ti32[4] a ← [-7, 7, -7, 7] ↦ tensor<i32, [4]>
    let ti32[4] b ← [2, 2, -2, -2] ↦ tensor<i32, [4]>
    let ti32[4] floored ← a ⊘ b
    console.out ⇇ "§\n"(floored.flatten())
    let ti32[4] by_scalar ← a / 2
    console.out ⇇ "§\n"(by_scalar.flatten())
    let ti32[4] remainder ← a % 2
    console.out ⇇ "§\n"(remainder.flatten())
    let ti32[4] negative_remainder ← a % -2
    console.out ⇇ "§\n"(negative_remainder.flatten())
    let tensor<f64, [4]> exact_widened ← a ÷ 2
    console.out ⇇ "§\n"(exact_widened.flatten())
    let tensor<f64, [4]> exact_elementwise ← a ÷ b
    console.out ⇇ "§\n"(exact_elementwise.flatten())
    let tf32[3] edge ← [1.0, -1.0, 0.0] ↦ tensor<f32, [3]>
    let tf32[3] zeroes ← [0.0, 0.0, 0.0] ↦ tensor<f32, [3]>
    let tf32[3] glyph_edge ← edge ⊘ zeroes
    console.out ⇇ "§\n"(glyph_edge.flatten())
    let tf32[3] scalar_edge ← edge / 0.0
    console.out ⇇ "§\n"(scalar_edge.flatten())
}
```

See also: [`tensor`](tensor.md).

Fetch list: https://faberlang.org/agents/index.md
