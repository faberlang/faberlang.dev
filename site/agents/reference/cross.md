# ×

Glyph cross product: width-3 vectors × multiply into the perpendicular vector.

**Term** `×` · **Kind** `operator` · **Category** `vector`

## Syntax

```
<expression> × <expression>
```

## Model

`×` is the cross product of two width-3 vectors, the vector
perpendicular to both:

```text

  a × b  =  (a_2 b_3 - a_3 b_2,  a_3 b_1 - a_1 b_3,  a_1 b_2 - a_2 b_1),

```

so `[1.0, 2.0, 3.0] × [4.0, 5.0, 6.0]` is `[-3.0, 6.0, -3.0]`. It
is anticommutative, a × b = -(b × a). The glyph is pinned to width
three, the physical 3-vector convention, and rejects every other width at
compile time.

## Recommended Patterns

  - Cross width-3 vectors with `a × b` and bind the result to
        `vf32[3]`.
  - Use `⊙` for an elementwise product and `⋅` for the dot
        product; each has its own glyph.

## Common Mistakes

  - **Crossing vectors of another width (`E1152`):**
        `vf32[4] × vf32[4]` is refused; the operands must be width-3
        vectors.
  - **Giving it a non-vector (`E1157`):** `a × 2.0` is
        refused.
  - **Reading it as elementwise multiplication:** the cross product is
        a vector built from products of different lanes; the elementwise
        product is `⊙`.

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
    let vf32[3] c ← a × b
    console.out ⇇ "§\n"(c)
}
```

See also: [`vector`](vector.md).

Fetch list: https://faberlang.dev/agents/index.md
