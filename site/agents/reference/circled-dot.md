# ⊙

Glyph Hadamard: identical-shape elementwise product on vectors, matrices, and tensors.

**Term** `⊙` · **Kind** `operator` · **Category** `tensor`

## Syntax

```
<expression> ⊙ <expression>
```

## Model

`⊙` is the Hadamard product: for two operands of the same shape and
element type it multiplies position by position,

```text

  (a ⊙ b)_{i}  =  a_{i}   b_{i}.

```

It is defined on vectors, matrices and tensors, always under an
identical-shape contract; there is no broadcasting and no implicit stretching.
For `[1.0, 2.0, 3.0] ⊙ [4.0, 5.0, 6.0]` the result is
`[4.0, 10.0, 18.0]`.

## Recommended Patterns

  - Multiply same-shaped aggregates with `a ⊙ b`.
  - Scale by a scalar with plain `*`, which takes a scalar on one
        side.
  - Build a matrix from `a ⊗ q` and combine it with another matrix of
        the same shape by `o ⊙ o`.

## Common Mistakes

  - **Using `*` between two vectors or tensors
        (`E1305`, `E1282`):** those are refused; the message names
        `⊙` for the elementwise product and `⋅` for the
        contraction.
  - **Mismatching shape or element type (`E1154`,
        `E1153`):** `vf32[3] ⊙ vf32[2]` and
        `vf32[3] ⊙ vi32[3]` are refused.
  - **Giving it a scalar (`E1159`):** `a ⊙ 2.0` takes two
        aggregates; write `a * 2.0`.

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
    let vf32[2] q ← [4.0, 5.0] ↦ vector<f32, [2]>
    let matrix<f32, [3, 2]> o ← a ⊗ q
    let vf32[3] v ← a ⊙ b
    console.out ⇇ "§\n"(v)
    let matrix<f32, [3, 2]> m ← o ⊙ o
    console.out ⇇ "§\n"(m)
    let list<f32> flat_a ← [1.0, 2.0, 3.0, 4.0]
    let list<f32> flat_b ← [1.0, 2.0, 3.0, 4.0]
    mut tf32[2, 2] ta ← flat_a ↦ tensor<f32, [2, 2]>
    mut tf32[2, 2] tb ← flat_b ↦ tensor<f32, [2, 2]>
    let tf32[2, 2] t ← ta ⊙ tb
    let list<f32> out ← t.flatten()
    console.out ⇇ "§\n"(out)
}
```

See also: [`tensor`](tensor.md), [`vector`](vector.md), [`matrix`](matrix.md).

Fetch list: https://faberlang.org/agents/index.md
