# ⊔

Maximum/minimum infix operators on scalars, lists, and tensors, including chained clamp syntax.

**Term** `⊔` · **Kind** `operator` · **Category** `reduction`

## Syntax

```
<expression> ⊔ <expression> | <expression> ⊓ <expression>
```

## Model

`⊔` and `⊓` are the join and meet of a totally ordered set,
the maximum and the minimum:
``` math
a \sqcup b = \max(a, b), \qquad a \sqcap b = \min(a, b).
```
They sit at the additive level and group left to right, so
$`x \sqcup \mathit{lo} \sqcap \mathit{hi}`$ is $`\min(\max(x, \mathit{lo}),
\mathit{hi})`$, which is a clamp. On lists and tensors they apply elementwise,
and a scalar bound is applied to every element: `[1, 5, 9] ⊔ 4 ⊓ 8` is
`[4, 5, 8]`, whose sum is `17`.

## Recommended Patterns

- Clamp with `x ⊔ lo ⊓ hi`, lower bound first.
- Clamp a whole list or tensor with the same chain and a scalar bound
  on each side.
- Parenthesize when mixing with `+` and `-`, which share
  the level: `2 * 3 ⊔ 1 + 9` is `(6 ⊔ 1) + 9`.

## Common Mistakes

- **Mixing integer and float operands (`E1204`):**
  `signed ⊔ f64` needs an explicit `↦`.
- **Applying it to text or booleans (`E0547`):**
  `"a" ⊔ "b"` and `true ⊓ false` are refused; only ordered
  numbers have the operation.
- **Mismatching tensor shapes (`E0899`):** elementwise
  extrema need equal shapes.
- **Swapping the bounds of a clamp:** if the lower bound exceeds
  the upper one the last operator wins, so `3 ⊔ 5 ⊓ 4` is
  `4`.

## Grammar

```ebnf
additive_expr ::= multiplicative_expr (('+' | '-' | '⊔' | '⊓') multiplicative_expr)*
```

## Example

```fab
import from "norma:console"

main {
    let signed scalar ← 2 ⊔ 5
    console.out ⇇ "§\n"(scalar)
    let list<signed> values ← [1, 5, 9]
    let list<signed> clamped ← values ⊔ 4 ⊓ 8
    console.out ⇇ "§\n"(clamped.sum())
    let list<f32> flat ← [-1.0, 0.5, 2.0]
    let tf32[3] values_tensor ← flat ↦ tensor<f32, [3]>
    let tf32[3] clamped_tensor ← values_tensor ⊔ 0.0 ⊓ 1.0
    console.out ⇇ "§\n"(clamped_tensor.sum())
}
```

See also: [`⊓`](minimum.md), [`list`](list.md), [`tensor`](tensor.md).

Fetch list: https://faberlang.org/agents/index.md
