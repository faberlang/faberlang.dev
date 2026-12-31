# …

Half-open and inclusive range endpoints in `for` `range` and ∈.

**Term** `…` · **Kind** `operator` · **Category** `range`

## Syntax

```
<expression> ‥ <expression> | <expression> … <expression>
```

## Usage

The lower endpoint comes first. A half-open range `a ‥ b` excludes `b`, while `a … b` includes it. In a loop with equal bounds, the half-open form makes no visits and the inclusive form makes one. Inverted bounds give an empty forward loop. Constructing a stored range with inverted bounds can trap.

The step is a positive magnitude. To traverse in descending order, write `for reverse 0 … 10 step 4 let i { … }`. The resulting values are 10, 6 and 2. A stored stepped range carries its step in its type, as in `let range<signed, 2> r ← 0 ‥ 9 step 2`.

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
    mut signed exclusivus ← 0

    for range 0 ‥ 5 {
        exclusivus ↑
    }

    console.out ⇇ "§\n"(exclusivus)
    mut signed inclusivus ← 0

    for range 0 … 5 {
        inclusivus ↑
    }

    console.out ⇇ "§\n"(inclusivus)
}
```

See also: [`‥`](range-operator.md), [`exclusive`](exclusive.md), [`inclusive`](inclusive.md), [`∈`](element-of.md).

Fetch list: https://faberlang.org/agents/index.md
