# step

Sets the positive stride of a range.

**Term** `step` · **Kind** `keyword` · **Category** `range`

## Syntax

```
<range> step <positive integer>
```

## Usage

The lower endpoint comes first. A half-open range `a ‥ b` excludes `b`, while `a … b` includes it. In a loop with equal bounds, the half-open form makes no visits and the inclusive form makes one. Inverted bounds give an empty forward loop. Constructing a stored range with inverted bounds can trap.

The step is a positive magnitude. To traverse in descending order, write `for reverse 0 … 10 step 4 let i { … }`. The resulting values are 10, 6 and 2. A stored stepped range carries its step in its type, as in `let range<signed, 2> r ← 0 ‥ 9 step 2`.

## Grammar

```ebnf
implied_range ::= ('exclusive' | 'inclusive') additive_expr ('step' additive_expr)?
implied_range_tight ::= ('exclusive' | 'inclusive') unary_expr ('step' unary_expr)?
range_tail ::= ('‥' | '…') additive_expr ('step' additive_expr)?
vel_range_tail ::= ('‥' | '…') unary_expr ('step' unary_expr)?
unbounded_range ::= '∞' ('step' additive_expr)?
```

## Example

```fab
import from "faber:console"

main {
    for range 0 ‥ 8 step 2 let i {
        console.out ⇇ "§\n"(i)
    }
    for reverse 0 … 10 step 4 let i {
        console.out ⇇ "§\n"(i)
    }
}
```

See also: [`exclusive`](exclusive.md), [`inclusive`](inclusive.md).

Fetch list: https://faberlang.org/agents/index.md
