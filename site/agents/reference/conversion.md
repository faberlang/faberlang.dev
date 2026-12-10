# ↦

Converts a value; `↠` converts every element of a tensor, vector or matrix while preserving its shape.

**Term** `↦` · **Kind** `operator` · **Category** `conversion` · **Also** `convert`, `conversio`, `cast`, `try_parse`

## Syntax

```
<expression> ↦ <type> [⊥ <recovery>] | <expression> ↠ <element-type> [via <policy>] [⊥ <recovery>]
```

## Model

`e ↦ T` is an explicit conversion, a function from the value space of
e to T. Some conversions are total (an integer to its text), others are
partial (text to an integer) and can fail. The recovery
`⊥ d` turns a partial conversion into a total one,
s ↦ `parse`(s) if it succeeds and d otherwise.
`⇥` only names an error type and never carries a default.

Two nearby operators are deliberately different. `x ∷ T` is a static
ascription: a compile-time fact with no run-time effect, so it cannot narrow,
lose precision or cross between integer and float. `x ↠ T` converts every
element of a tensor, vector or matrix and keeps the shape, with the same
`via` and `⊥` tails applied per element.

## Recommended Patterns

  - Parse with a fallback inline: `"invalid" ↦ int ⊥ 0`.
  - Name the rounding when a float becomes an integer:
        `x ↦ int via floor` (also `ceil`, `half_even`,
        `trunc`).
  - When the destination already has a type, use `let int n ↤ s`
        instead of `let int n ← s ↦ int`, and convert shaped values with
        `t ↠ i32 via trunc`.

## Common Mistakes

  - **Converting a float to an integer without a rounding
        (`E1367`):** `x ↦ int` must say `via floor`,
        `ceil`, `half_even` or `trunc`.
  - **Using `∷` as a conversion (`E1392`):**
        `x ∷ int` on a float narrows, so it is refused; use
        `↦`.
  - **Leaving a failable conversion unhandled (`E1138`):**
        outside `main`, give it `⊥ default`, a handler, or a
        `⇥` clause.
  - **Expecting an implicit int-to-float store (`E0905`):**
        `let f64 f ← n` needs `n ↦ f64` or `↤`.
  - **Converting a whole tensor to a scalar (`E1428`):**
        there is no default element pick; use `↠` to keep the shape.

## Grammar

```ebnf
conversio_tail ::= '↦' type_annotation via_clause? inline_default?
inline_default ::= '⊥' unary_expr
cast_expr ::= gradient_expr ('∷' type_annotation | conversio_expr | '↠' type_annotation via_clause? inline_default?)* inline_default?
```

## Example

```fab
import from "norma:console"

main {
    let _ n1 ← "42" ↦ int
    let _ n2 ← "invalid" ↦ int ⊥ 0
    let _ n3 ← "255" ↦ i32
    let _ f1 ← "3.14159" ↦ float
    let _ f2 ← "invalid" ↦ float ⊥ 0.0
    let _ s1 ← 42 ↦ string
    let _ s2 ← 3.14 ↦ string
    let _ s3 ← true ↦ string

    let _ roundtrip ← ("42" ↦ int) ↦ string
    console.out ⇇ "§\n"(n1)
    console.out ⇇ "§\n"(n2)
    console.out ⇇ "§\n"(n3)
    console.out ⇇ "§\n"(f1)
    console.out ⇇ "§\n"(f2)
    console.out ⇇ "§\n"(s1)
    console.out ⇇ "§\n"(s2)
    console.out ⇇ "§\n"(s3)
    console.out ⇇ "§\n"(roundtrip)
}
```

See also: [`∷`](ascription.md), [`⊥`](up-tack.md).

Fetch list: https://faberlang.dev/agents/index.md
