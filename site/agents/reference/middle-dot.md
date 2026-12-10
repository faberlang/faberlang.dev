# ⋅

Glyph inner product: vector ⋅ vector reduces to a scalar dot product.

**Term** `⋅` · **Kind** `operator` · **Category** `vector`

## Syntax

```
<expression> ⋅ <expression>
```

## Model

`⋅` is the inner product, chosen by rank. Two vectors of the same width
reduce to a scalar,

```text

  a ⋅ b  =  ∑_{i} a_i   b_i ,

```

so `[1.0, 2.0, 3.0] ⋅ [4.0, 5.0, 6.0]` is 1 ⋅ 4 + 2 ⋅ 5 +
3 ⋅ 6 = 32.0. Matrix operands contract the inner dimension (matrix by vector and matrix by
matrix; see `glyph-matvec.fab` and `glyph-matmul.fab`). The element
types must match. The method `a.dot(b)` gives the same value.

## Recommended Patterns

  - Write the dot product as `a ⋅ b`, or `a.dot(b)` when a
        method reads better.
  - Make the inner dimensions agree before contracting: vector widths
        equal, or matrix columns equal to the peer's rows.
  - Use `⊙` when the elementwise product, not the sum, is wanted.

## Common Mistakes

  - **Contracting mismatched widths (`E1155`):**
        `vf32[3] ⋅ vf32[2]` is refused because the inner dimensions
        differ.
  - **Giving it plain numbers (`E1157`):** `2.0 ⋅ 3.0` is
        refused instead of silently multiplying; scalars use `*`.
  - **Multiplying vectors with `*` (`E1305`):** that
        form is refused; the message points at `⊙` and `⋅`.

## Grammar

```ebnf
multiplicative_expr ::= vel_expr (('*' | '/' | '÷' | '%' | '⋅' | '×' | '⊗' | '⊙' | '⊘') vel_expr)*
```

## Example

```fab
import from "norma:console"

main {
    let vf32[3] a ← [1.0, 2.0, 3.0] ↦ vector<f32, [3]>
    let vf32[3] b ← [4.0, 5.0, 6.0] ↦ vector<f32, [3]>
    let f32 d ← a ⋅ b
    let f32 method_d ← a.dot(b)
    console.out ⇇ "§\n"(d)
    console.out ⇇ "§\n"(method_d)
}
```

See also: [`vector`](vector.md), [`matrix`](matrix.md), [`tensor`](tensor.md).

Fetch list: https://faberlang.dev/agents/index.md
