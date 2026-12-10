# ⊐

Fused whole-aggregate square comparison glyphs (⊏, ⊑, ⊐, ⊒) and methods (below, beloweq, above, aboveeq) on tensor, vector, and matrix.

**Term** `⊐` · **Kind** `operator` · **Category** `comparison`

## Syntax

```
<shaped> ⊏ <shaped|scalar> | <scalar> ⊏ <shaped> | <shaped>.below(<shaped|scalar>)
```

## Model

The square glyphs are the product order on R^{n} collapsed to one
answer. For equal-shape numeric aggregates,

```text

  a  `⊏`  b ⇔ ∀ i.  a_i < b_i,   
  a  `⊑`  b ⇔ ∀ i.  a_i ≤ b_i,

```

and `⊐`, `⊒` are the mirror images. `⊏` and `⊐`
are all-strict, not Pareto: a single equal coordinate makes them false. The
result is one scalar `bool`, computed as a fused reduction without
building a mask, which is different from the elementwise `≺ ≼ ≻ ≽`
that return a shaped mask. A `NaN` element makes all four false, and an
empty shape is vacuously true. A scalar broadcasts from either side, so
`0.0 ⊑ probs` and `scales ⊐ 0.0` both read naturally. The
methods `below`, `beloweq`, `above` and
`aboveeq` are the same operations.

## Recommended Patterns

  - State a per-coordinate bound as one test:
        `lo ⊑ x and x ⊑ hi`.
  - Compare against a scalar directly: `hi ⊐ 1.5`.
  - Use `≺` when the answer per element is needed, and the square
        glyph when only the verdict is.

## Common Mistakes

  - **Using non-shaped operands (`E1726`):** two scalars, two
        lists, sets and strings are refused.
  - **Mixing families (`E1727`):** a `tensor` against a
        `vector` is rejected.
  - **Comparing non-numeric elements (`E1728`):** the
        elements must be fixed numeric types.
  - **Unequal shapes or element types (`E1729`,
        `E1730`):** both must match exactly; there is no broadcasting.
  - **Expecting Pareto order:** `[1, 3] ⊏ [2, 2]` is false even
        though the first coordinate is smaller.

## Grammar

```ebnf
comparison ::= format_expr (('≺' | '≻' | '≼' | '≽' | '∈' | '∉' | '⊂' | '⊆' | '⊃' | '⊇' | '⊏' | '⊑' | '⊐' | '⊒') format_expr)*
```

## Example

```fab
import from "norma:console"

main {
    let tf32[3] lo ↤ [1.0, 2.0, 3.0]
    let tf32[3] hi ↤ [2.0, 3.0, 4.0]
    let tf32[3] touch ↤ [1.0, 3.0, 4.0]
    console.out ⇇ "§\n"(lo ⊏ hi)
    console.out ⇇ "§\n"(lo.below(hi))
    console.out ⇇ "§\n"(lo ⊏ touch)
    console.out ⇇ "§\n"(lo ⊑ touch)
    console.out ⇇ "§\n"(lo.beloweq(touch))
    console.out ⇇ "§\n"(hi ⊐ lo)
    console.out ⇇ "§\n"(hi.above(lo))
    console.out ⇇ "§\n"(touch ⊐ lo)
    console.out ⇇ "§\n"(touch ⊒ lo)
    console.out ⇇ "§\n"(touch.aboveeq(lo))

    console.out ⇇ "§\n"(0.0 ⊏ lo)
    console.out ⇇ "§\n"(1.0 ⊏ lo)
    console.out ⇇ "§\n"(1.0 ⊑ lo)
    console.out ⇇ "§\n"(hi ⊐ 1.5)
    console.out ⇇ "§\n"(hi ⊒ 2.0)
    console.out ⇇ "§\n"(hi.above(1.5))
    console.out ⇇ "§\n"(hi.aboveeq(2.0))

    let ti32[3] ilo ↤ [-2, 0, 5]
    let ti32[3] ihi ↤ [-1, 1, 6]
    console.out ⇇ "§\n"(ilo ⊏ ihi)
    console.out ⇇ "§\n"(-3 ⊏ ilo)
    console.out ⇇ "§\n"(ihi ⊒ -1)

    let vf32[3] va ↤ [1.0, 2.0, 3.0]
    let vf32[3] vb ↤ [2.0, 4.0, 6.0]
    console.out ⇇ "§\n"(va ⊏ vb)
    console.out ⇇ "§\n"(va.below(vb))
    console.out ⇇ "§\n"(1.0 ⊑ va)
    console.out ⇇ "§\n"(vb.aboveeq(2.0))
    console.out ⇇ "§\n"(vb ⊐ 2.0)

    let mf32[2, 2] ma ↤ [[1.0, 2.0], [3.0, 4.0]]
    let mf32[2, 2] mb ↤ [[2.0, 3.0], [4.0, 5.0]]
    console.out ⇇ "§\n"(ma ⊏ mb)
    console.out ⇇ "§\n"(mb.above(ma))
    console.out ⇇ "§\n"(0.5 ⊏ ma)
    console.out ⇇ "§\n"(ma.beloweq(4.0))
    console.out ⇇ "§\n"(ma ⊏ 4.0)

    let tf32[3] has_nan ↤ [1.0, NaN, 3.0]
    console.out ⇇ "§\n"(has_nan ⊏ hi)
    console.out ⇇ "§\n"(has_nan ⊑ hi)
    console.out ⇇ "§\n"(has_nan ⊐ lo)
    console.out ⇇ "§\n"(has_nan ⊒ lo)
    console.out ⇇ "§\n"(hi ⊏ NaN)
    console.out ⇇ "§\n"(NaN ⊑ hi)

    let tensor<f32, [0]> empty_a ← empty
    let tensor<f32, [0]> empty_b ← empty
    console.out ⇇ "§\n"(empty_a ⊏ empty_b)
    console.out ⇇ "§\n"(empty_a ⊑ empty_b)
    console.out ⇇ "§\n"(empty_a ⊐ empty_b)
    console.out ⇇ "§\n"(empty_a ⊒ empty_b)
    console.out ⇇ "§\n"(empty_a ⊏ 0.0)
    console.out ⇇ "§\n"(0.0 ⊏ empty_a)
    console.out ⇇ "§\n"(empty_a.below(empty_b))
    console.out ⇇ "§\n"(empty_a.aboveeq(NaN))
}
```

See also: [`⊔`](maximum.md), [`⊓`](minimum.md), [`≺`](lt.md), [`tensor`](tensor.md), [`vector`](vector.md), [`matrix`](matrix.md).

Fetch list: https://faberlang.dev/agents/index.md
