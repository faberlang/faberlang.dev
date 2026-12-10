# ⊺

Postfix ⊺ transpose: rank-2 tensor [M,N] becomes [N,M].

**Term** `⊺` · **Kind** `operator` · **Category** `tensor`

## Syntax

```
<rank-2 tensor expression> ⊺
```

## Model

Postfix `⊺` is the matrix transpose, A^{⊤}:

```text

  (A^{⊤})_{ji} = A_{ij},   
  [M, N] ↦ [N, M].

```

It is sugar for the `transpose` method and yields a view, not a copy;
`.materialize()` makes the independent copy. The suffix binds inside the
multiplicative operand it follows, so `a ⋅ b ⊺` is `a ⋅ (b ⊺)`.
A rank-one tensor has no row or column distinction, and the checker declines
it. At rank three and above `⊺` swaps the last two axes, so
`tf32[2, 3, 4]` becomes `tf32[2, 4, 3]`.

## Recommended Patterns

  - Write `input ⊺.materialize()` when the transposed values must
        live in their own storage, as in the example function.
  - Copy a view into existing storage with
        `target ⇇ source.transpose()` instead of materializing it first.
  - Read single cells through `get([i, j])` to see the swap.

## Common Mistakes

  - **Transposing a rank-one tensor (`E1162`):** a vector has no
        row/column distinction, so `tf32[3] ⊺` is refused.
  - **Transposing a non-tensor (`E1161`):** `3.0 ⊺` and a
        list followed by `⊺` are refused.
  - **Keeping the old shape (`E0899`):**
        `let tf32[2, 3] r ← t ⊺` fails because the result has shape
        `[3, 2]`.

## Grammar

```ebnf
transpose_suffix ::= '⊺'
```

## Example

```fab
import from "norma:console"

fn transpose_demo(tensor<f32, [2, 2]> input) → tensor<f32, [2, 2]> {
    return input ⊺.materialize()
}

main {
    let list<f32> flat ← [1.0, 2.0, 3.0, 4.0]
    mut tf32[2, 2] input ← flat ↦ tensor<f32, [2, 2]>
    mut tf32[2, 2] output ← transpose_demo(input)
    console.out ⇇ "§\n"(output.get([0, 0]))
    console.out ⇇ "§\n"(output.get([0, 1]))
    console.out ⇇ "§\n"(output.get([1, 0]))
    console.out ⇇ "§\n"(output.get([1, 1]))
}
```

See also: [`tensor`](tensor.md), [`⋅`](middle-dot.md).

Fetch list: https://faberlang.dev/agents/index.md
