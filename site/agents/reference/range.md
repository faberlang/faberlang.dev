# range

Built-in range type: exclusive `‥`, inclusive `…`, stepped ranges, printing and iteration.

**Term** `range` · **Kind** `type` · **Category** `range`

## Syntax

```
range<T> | <a> ‥ <b> | <a> … <b> | <a> … <b> step <n>
```

## Usage

The lower endpoint comes first. A half-open range `a ‥ b` excludes `b`, while `a … b` includes it. In a loop with equal bounds, the half-open form makes no visits and the inclusive form makes one. Inverted bounds give an empty forward loop. Constructing a stored range with inverted bounds can trap.

The step is a positive magnitude. To traverse in descending order, write `for reverse 0 … 10 step 4 let i { … }`. The resulting values are 10, 6 and 2. A stored stepped range carries its step in its type, as in `let range<signed, 2> r ← 0 ‥ 9 step 2`.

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
    let range<signed> exclusive ← 2 ‥ 5
    let range<signed> inclusive ← 2 … 5
    console.out ⇇ "§\n"(exclusive)
    console.out ⇇ "§\n"(inclusive)
    let range<signed> empty_run ← 3 ‥ 3
    console.out ⇇ "§\n"(empty_run)
    let range<signed, 3> stepped ← 0 … 9 step 3
    console.out ⇇ "§\n"(stepped)
}
```

See also: [`‥`](range-operator.md), [`…`](ellipsis.md), [`for`](for.md), [`∈`](element-of.md).

Fetch list: https://faberlang.org/agents/index.md
