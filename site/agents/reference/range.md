# range

Built-in range type: exclusive `‥`, inclusive `…`, stepped ranges, printing and iteration.

**Term** `range` · **Kind** `type` · **Category** `range`

## Syntax

```
range<T> | <a> ‥ <b> | <a> … <b> | <a> … <b> step <n>
```

## Model

A range is an interval of an ordered set with its bounds and its glyph kept in
the value. The exclusive glyph `‥` is the half-open interval
[a, b), the inclusive glyph `…` is the closed interval [a, b], and
`3 ‥ 3` is empty. A range prints as it was written, `2‥5` or
`2…5`, so two ranges with equal bounds but different glyphs print
differently; a stepped range prints its step after `per`, as in
`0…9 per 3`, and its type carries the step, `range<int, 3>`. A
range is a value, not a list, and printing it does not enumerate it. Use it
three ways: iterate with `for range r let i`, test membership with
`n ∈ r`, and slice a list with `xs[r]`. `r.length()` is the
number of members. A stored `range<int>` must ascend: a descending value
such as `5 ‥ 2` stops the program with the monotonic-bounds error,
while `for range 5 ‥ 2` walks downward.

## Recommended Patterns

  - Name the interval once and reuse it for loop, membership and slicing.
  - Choose `‥` for an exclusive end and `…` for an inclusive
        one.
  - Declare a stepped range with its step in the type,
        `let range<int, 3> r ← 0 … 9 step 3`.

## Common Mistakes

  - **Writing ASCII dots (`E0141`):** `0..5` and
        `0...5` lex as member access; the glyphs are `‥` and
        `…`.
  - **Storing a stepped range in a plain range type
        (`E0877`):** `let range<int> r ← 0 … 9 step 3`; the type
        needs its step.
  - **Indexing a range (`E1169`):** `r[0]` is refused; a
        range is iterated or tested with `∈`, not indexed.
  - **Expecting `print r` to list the members:** it prints the
        interval as written; iterate for the members.

## Grammar

```ebnf
range_expr ::= additive_expr range_tail?
range_tail ::= ('‥' | '…') additive_expr ('step' additive_expr)?
range_glyph ::= '‥' | '…'
range_argument ::= range_bound range_glyph range_bound
```

## Example

```fab
import from "norma:console"

main {
    let range<int> exclusive ← 2 ‥ 5
    let range<int> inclusive ← 2 … 5
    console.out ⇇ "§\n"(exclusive)
    console.out ⇇ "§\n"(inclusive)
    let range<int> empty_run ← 3 ‥ 3
    console.out ⇇ "§\n"(empty_run)
    let range<int, 3> stepped ← 0 … 9 step 3
    console.out ⇇ "§\n"(stepped)
}
```

See also: [`‥`](range-operator.md), [`…`](ellipsis.md), [`for`](for.md), [`∈`](element-of.md).

Fetch list: https://faberlang.dev/agents/index.md
