# ≽

Inclusive greater-than-or-equal orders scalars and strings with Orderable dispatch and lifts per element over numeric lists.

**Term** `≽` · **Kind** `operator` · **Category** `comparison`

## Syntax

```
<expression> ≽ <expression>
```

## Model

`≽` is the inclusive order ≥ at the comparison tier: reflexive,
antisymmetric and transitive on an ordered type. Scalars compare by numeric
value, strings compare lexicographically by Unicode code point, and over
numeric lists the operator lifts per element, so `xs ≽ ys` is the list
of Booleans [x_i ≥ y_i] rather than one answer. Its strict sibling is
`≻`, and its mirror images are `≼` and `≺`.

## Recommended Patterns

  - Write a lower bound as `n ≽ 0`, and an interval as
        `lo ≼ x and x ≼ hi`.
  - Order strings directly with `"abd" ≽ "abc"`.
  - Treat a lifted list result as data, and reduce it to one `bool`
        before using it as a condition.

## Common Mistakes

  - **Writing `>=` (`E0381`):** ASCII `<` and
        `>` are generic delimiters only; the operators are
        `≺ ≻ ≼ ≽`.
  - **Using the lifted list as a condition (`E1092`):** a list
        of `bool` is not a truth value.
  - **Comparing lists of different lengths:** the lifted comparison
        faults at run time when the lengths differ.
  - **Mixing a string with a number (`E1208`):**
        `"a" ≽ 1` has no ordering.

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
    console.out ⇇ "§\n"(a ≽ b)
    console.out ⇇ "§\n"("abd" ≽ "abc")
    let list<int> xs ← [1, 2]
    let list<int> ys ← [1, 2]
    console.out ⇇ "§\n"(xs ≽ ys)
}
```

See also: [`≻`](gt.md), [`≼`](lt-eq.md), [`≺`](lt.md).

Fetch list: https://faberlang.dev/agents/index.md
