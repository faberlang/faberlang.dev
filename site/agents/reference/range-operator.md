# ‥

Half-open and inclusive range endpoints in `for` `range` and ∈.

**Term** `‥` · **Kind** `operator` · **Category** `range`

## Syntax

```
<expression> ‥ <expression> | <expression> … <expression>
```

## Model

The two glyphs write an interval of integers between two bounds:

```text

  `a ‥ b` = {  a, a+1, …, b-1  },   
  `a … b` = {  a, a+1, …, b  }.

```

So `‥` is half open, b - a members, and `…` is closed,
b - a + 1 members. Half-open ranges are the better default for lengths and
positions because neighbours meet without overlap: `0 ‥ 5` then
`5 ‥ 10`. In a loop head either glyph may run downward, so
`for range 5 ‥ 2` visits 5, 4, 3. A *stored* `range<int>`
must ascend: building one with its start above its end ends the run with
`interval bounds must be monotonic`.

## Recommended Patterns

  - Use `‥` for counts and offsets, so a length is
        `b - a`, and `…` when the last value is part of the
        answer.
  - Keep a range as a value, `let range<int> r ← 0 ‥ 5`, and ask it
        `r.length()` or test `x ∈ r`.
  - For a zero-start ascending loop prefer `for exclusive n` or
        `for inclusive n`.

## Common Mistakes

  - **Mixing up the two glyphs:** `0 ‥ 5` has five members and
        `0 … 5` has six; the off-by-one is the usual range bug.
  - **Using ASCII dots (`E0141`):** `0 .. 5`,
        `0 ... 5` and `0 ..< 5` lex as member access and fail;
        there is no ASCII spelling.
  - **Chaining or leaving a side open (`E0397`):**
        `0 ‥ 5 ‥ 8` and `0 ‥` are not ranges.

## Grammar

```ebnf
range_expr ::= additive_expr range_tail?
range_tail ::= ('‥' | '…') additive_expr ('step' additive_expr)?
vel_range_tail ::= ('‥' | '…') unary_expr ('step' unary_expr)?
range_glyph ::= '‥' | '…'
```

## Example

```fab
import from "norma:console"

main {
    mut int exclusivus ← 0

    for range 0 ‥ 5 {
        exclusivus ↑
    }

    console.out ⇇ "§\n"(exclusivus)
    mut int inclusivus ← 0

    for range 0 … 5 {
        inclusivus ↑
    }

    console.out ⇇ "§\n"(inclusivus)
}
```

See also: [`‥`](range-operator.md), [`…`](ellipsis.md), [`exclusive`](exclusive.md), [`inclusive`](inclusive.md), [`∈`](element-of.md).

Fetch list: https://faberlang.org/agents/index.md
