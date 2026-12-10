# range (loop)

Selects numeric range iteration in a `for` loop.

**Term** `range (loop)` · **Kind** `keyword` · **Category** `loop`

## Syntax

```
for range <range> <binding>
```

## Model

A range head `a ‥ b` names a finite arithmetic progression of integers,
not a collection. With stride s ∈ Z_{>0}, a walk from
a toward b visits i_k = a ± k s for k = 0, 1, … while i_k
stays before b (`‥`, half-open) or no further than b (`…`,
closed). The direction comes from the endpoints, so `5 ‥ 0` counts
down and equal endpoints give the empty walk. The stride is a magnitude: it is
always positive, whichever way the walk runs.

## Recommended Patterns

  - State the span and the stride in the head,
        `for range 0 ‥ 10 step 2 let i { ... }`, instead of keeping a
        counter in a `mut` variable.
  - Use `…` when the last value must be visited, and prefer
        `for exclusive n let i` (or `inclusive`) when the walk
        starts at zero.
  - Walk a collection with `for from xs let x`; `for range`
        is for numeric spans.

## Common Mistakes

  - **Giving `for range` a collection (`E0909`):**
        the source must be a range expression such as `a ‥ b`.
  - **A zero or negative step (`E1237`):** a literal step must
        be positive; a computed step is checked on entry and traps with
        `range step must be positive`. To count down, swap the
        endpoints.
  - **Writing ASCII ranges (`E0141`):** `0..10` is not
        a range; use the single glyphs `‥` and `…`.
  - **Using `for i in ...` (`E0181`):** the loop mode
        word is `from`, `ref` or `range`, followed by the
        binder as `let i`.

## Grammar

```ebnf
itera_clause ::= ('from' | 'range') expression ('with' expression)* | implied_range ('with' (implied_range | expression))* | unbounded_range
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
