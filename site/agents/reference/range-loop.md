# range (loop)

Selects numeric range iteration in a `for` loop.

**Term** `range (loop)` · **Kind** `keyword` · **Category** `loop`

## Syntax

```
for range <range> <binding>
```

## Usage

The lower endpoint comes first. A half-open range `a ‥ b` excludes `b`, while `a … b` includes it. In a loop with equal bounds, the half-open form makes no visits and the inclusive form makes one. Inverted bounds give an empty forward loop. Constructing a stored range with inverted bounds can trap.

The step is a positive magnitude. To traverse in descending order, write `for reverse 0 … 10 step 4 let i { … }`. The resulting values are 10, 6 and 2. A stored stepped range carries its step in its type, as in `let range<signed, 2> r ← 0 ‥ 9 step 2`.

## Grammar

```ebnf
itera_clause ::= ('from' | 'range') expression ('with' (implied_range | reverse_range | expression))* | (implied_range | reverse_range) ('with' (implied_range | reverse_range | expression))* | unbounded_range
range_tail ::= ('‥' | '…') additive_expr ('step' additive_expr)?
```

## Example

```fab
import from "norma:console"

main {
    for range 0 ‥ 10 step 2 let i {
        console.out ⇇ "§\n"(i)
    }
}
```

See also: [`for`](for.md), [`from`](from.md), [`ref`](ref.md), [`step`](step.md), [`ab pipeline`](list.md).

Fetch list: https://faberlang.org/agents/index.md
