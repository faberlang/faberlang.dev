# ∉

Tests that a value is absent from a collection or range.

**Term** `∉` · **Kind** `operator` · **Category** `comparison`

## Syntax

```
<value> ∉ <collection>
```

## Model

`x ∈ C` is the set-theoretic membership relation $`x \in C`$, and
`x ∉ C` is its negation, both at the comparison tier. The right side is
a finite collection (a list, a set, or a map, where it tests the keys) or a
range. Elements are compared with `≡`, so the element type of the
collection and the left operand must agree. Over a range the test is interval
containment: `x ∈ lo … hi` includes `hi` and `x ∈ lo ‥ hi`
stops before it. Text is not a collection here: a substring question is
`s.contains("a")`.

## Recommended Patterns

- Replace a run of equalities with a literal list:
  `state ∈ ["pendens", "agens", "pausa"]`.
- Write a bounds check as `x ∈ lo … hi` instead of two
  comparisons joined by `and`.
- Test map keys with `k ∈ table`, and use `∉` rather than
  negating the whole test.

## Common Mistakes

- **A scalar on the right (`E0965`):**
  `1 ∈ 5` has no collection or range to search.
- **Searching text (`E0964`):** `"a" ∈ "abc"` is
  refused; call `contains`.
- **Mismatched element types (`E0962`):**
  `"x" ∈ [1, 2]` compares a string with integers.

## Grammar

```ebnf
comparison ::= format_expr (('≺' | '≻' | '≼' | '≽' | '∈' | '∉' | '⊂' | '⊆' | '⊃' | '⊇' | '⊏' | '⊑' | '⊐' | '⊒') format_expr)*
```

## Example

```fab
main {
    let list<signed> ids ← [3, 5, 7]
    assert 4 ∉ ids
    assert 5 ∈ ids
}
```

See also: [`‥`](range-operator.md), [`…`](ellipsis.md).

Fetch list: https://faberlang.org/agents/index.md
