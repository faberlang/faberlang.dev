# ≼

Inclusive less-than-or-equal orders scalars and strings with Orderable dispatch and lifts per element over numeric lists.

**Term** `≼` · **Kind** `operator` · **Category** `comparison`

## Syntax

```
<expression> ≼ <expression>
```

## Model

`≼` is the inclusive order ≤ at the comparison tier: reflexive,
antisymmetric and transitive on an ordered type. Scalars compare by numeric
value, strings by Unicode code point, and over numeric lists it lifts per
element, so `xs ≼ ys` is the list of Booleans [x_i ≤ y_i]. Every
order comparison against a `NaN` is false. Its strict sibling is
`≺`, and its mirror image is `≽`.

## Recommended Patterns

  - Write an upper bound as `n ≼ limit`, and an interval as
        `lo ≼ x and x ≼ hi`.
  - Order strings directly with `"abc" ≼ "abd"`.
  - For an all-elements answer over a tensor, vector or matrix, use the
        fused `⊑` instead of lifting and reducing.

## Common Mistakes

  - **Writing `<=` (`E0381`):** comparison is spelled
        `≼`; ASCII `<` is a generic delimiter.
  - **Using the lifted list as a condition (`E1092`):** a list
        of `bool` is not a truth value.
  - **Chaining (`E1208`):** `a ≼ b ≼ c` compares a
        Boolean with a number; join two tests with `and`.

## Grammar

```ebnf
comparison ::= format_expr (('≺' | '≻' | '≼' | '≽' | '∈' | '∉' | '⊂' | '⊆' | '⊃' | '⊇' | '⊏' | '⊑' | '⊐' | '⊒') format_expr)*
```

## Example

```fab
import from "norma:console"

main {
    let int a ← 2
    let int b ← 2
    console.out ⇇ "§\n"(a ≼ b)
    console.out ⇇ "§\n"("abc" ≼ "abd")
    let list<int> xs ← [1, 2]
    let list<int> ys ← [1, 2]
    console.out ⇇ "§\n"(xs ≼ ys)
}
```

See also: [`≺`](lt.md), [`≽`](gt-eq.md), [`≻`](gt.md).

Fetch list: https://faberlang.org/agents/index.md
