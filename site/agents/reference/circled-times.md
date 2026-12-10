# ⊗

Glyph outer product: vector ⊗ vector yields the rank-summed matrix of pairwise products.

**Term** `⊗` · **Kind** `operator` · **Category** `tensor`

## Syntax

```
<expression> ⊗ <expression>
```

## Model

`⊗` on two vectors is the outer product: every left lane is paired with
every right lane,

```text

  (a ⊗ b)_{ij}  =  a_i   b_j ,

```

so a width-3 vector and a width-2 vector give a 3 × 2 matrix. The rank
adds, 1 + 1 = 2; rows come from the left operand and columns from the right.
For `[1.0, 2.0, 3.0] ⊗ [4.0, 5.0]` the matrix is
`[[4.0, 5.0], [8.0, 10.0], [12.0, 15.0]]`.

## Recommended Patterns

  - Bind the result to a matrix whose shape is the two widths,
        `matrix<f32, [3, 2]>`.
  - Feed the matrix to `⊙` or `⋅` for outer-product updates.
  - Use `⋅` for the inner product that collapses vectors to a scalar.

## Common Mistakes

  - **Applying it to matrices or tensors (`E1157`):**
        `matrix ⊗ matrix` and `tensor ⊗ tensor` are refused; the
        glyph is vector by vector.
  - **Giving it a scalar (`E1157`):** `a ⊗ 2.0` is
        refused; scale with `*`.
  - **Swapping the orientation:** `a ⊗ b` and `b ⊗ a` are
        transposes of each other, so rows follow the left operand.

## Grammar

```ebnf
multiplicative_expr ::= vel_expr (('*' | '/' | '÷' | '%' | '⋅' | '×' | '⊗' | '⊙' | '⊘') vel_expr)*
```

## Example

```fab
import from "norma:console"

main {
    let vf32[3] a ← [1.0, 2.0, 3.0] ↦ vector<f32, [3]>
    let vf32[2] b ← [4.0, 5.0] ↦ vector<f32, [2]>
    let matrix<f32, [3, 2]> o ← a ⊗ b
    console.out ⇇ "§\n"(o)
}
```

See also: [`vector`](vector.md), [`matrix`](matrix.md).

Fetch list: https://faberlang.dev/agents/index.md
