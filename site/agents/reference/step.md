# step

Sets the step for a range.

**Term** `step` · **Kind** `keyword` · **Category** `range`

## Syntax

```
<range> step <expression>
```

## Model

`step k` (Latin `per`) turns an interval into an arithmetic
progression. For an interval from a toward b and a stride k > 0 the
members are

```text

  a,  a + k,  a + 2k,  …

```

for as long as they stay inside the interval, so `0 ‥ 8 step 2` visits
0, 2, 4, 6 and `0 … 8 step 4` also reaches 8. The stride is always a
positive integer: the bounds choose the direction, so `10 ‥ 0 step 4`
counts down through 10, 6, 2. The step also belongs to the type of a stored
range, `range<int, 2>`.

## Recommended Patterns

  - Stride a loop with `for range 0 ‥ n step k let i`.
  - Combine it with an implied range, `for exclusive 10 step 3`,
        which visits 0, 3, 6, 9.
  - Keep a stepped value as `let range<int, 2> r ← 0 ‥ 9 step 2`.

## Common Mistakes

  - **Writing a non-positive literal step (`E1237`):**
        `step 0` and `step -1` are refused; to go downward put
        the larger bound first. A run-time step that is not positive ends the
        run with `range step must be positive`.
  - **Writing a fractional step (`E1236`):** the step is an
        integer.
  - **Confusing `step` with `perge`:** English
        `perge` is the loop word `continue`; the two words are
        unrelated.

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
import from "norma:console"

main {
    for range 0 ‥ 8 step 2 let i {
        console.out ⇇ "§\n"(i)
    }
}
```

See also: [`exclusive`](exclusive.md), [`inclusive`](inclusive.md).

Fetch list: https://faberlang.org/agents/index.md
