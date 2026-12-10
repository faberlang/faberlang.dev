# reducta-first

First-match reduction: `reduce` via `first` from <tensor> `let` x { `return` <predicate> } yields the first live element (row-major) whose predicate holds, `none` for no match and empty sources.

**Term** `reducta-first` · **Kind** `concept` · **Category** `reduction`

## Syntax

```
reduce via first from <source> [at [coords]] let <binder> { return <predicate> }
```

## Model

`reduce via first` (Latin `reducta via prima`) picks the first
element of a tensor or matrix that satisfies a predicate. Walk the source in
row-major order, s_0, s_1, …, and let p be the predicate; the result is

```text

  first(S, p) =
  
    s_k, & k = \min{  i : p(s_i)  },; 
    `none`, & if no such  i  exists.
  

```

Because `none` is a possible answer even over a source that is never
empty, the result type is always T ∪ `none`. The body is the
predicate and ends in `return`. Selection is not an early exit: the
predicate runs on every element, the ones after the first match included, so a
fault raised by the predicate on a later element still stops the run instead of
turning into `none`. `at [i, j]` names the coordinates, one
per axis.

## Recommended Patterns

  - Settle the absent case where the value is used, with `coalesce`:
        `reduce via first from xs let x { return x ≻ 2.0 } coalesce 0.0`
        gives a plain `float`.
  - Bind `at [i, j]` for a matrix source; one name per axis.
  - Keep the predicate pure; it is a fold term, so output and writes
        outside the body are refused.

## Common Mistakes

  - **Reducing a `list` (`E1027`):** the source must be
        a tensor, a matrix or a written range; convert the list first.
  - **Returning the result as a plain value (`E1016`):** the
        reduction can produce no value, so a `float` result slot needs
        `coalesce` or a provably non-empty source.
  - **Expecting an index or an early exit:** the result is the element
        itself, and the predicate still runs after the first match.

## Grammar

```ebnf
reducta_expr ::= reducta_head ('from' reducta_source | implied_range_tight) ('with' reducta_source)* apud_clause? reducta_group? (filum_clause? reducta_body)?
reducta_head ::= 'reduce' 'via' reducta_op | '∑' | '∏' | '∀' | '∃'
reducta_op ::= 'sum' | 'product' | 'max' | 'min' | 'argmax' | 'argmin' | 'all' | 'any' | 'count' | 'first' | IDENTIFIER
reducta_body ::= ('let' | 'mut') IDENTIFIER conversio_expr? ('with' IDENTIFIER conversio_expr?)* ('if' expression)* (block_stmt | '∴' expression)
apud_clause ::= 'at' '[' IDENTIFIER (',' IDENTIFIER)* ']'
```

## Example

```fab
import from "norma:console"

fn pick_first(tf32[3] xs) → float ∪ none {
    return reduce via first from xs let x ∴ x ≻ 2.0
}

fn pick_none(tf32[2] xs) → float ∪ none {
    return reduce via first from xs let x ∴ x ≻ 9.0
}

fn pick_empty(tf32[0] xs) → float ∪ none {
    return reduce via first from xs let x ∴ x ≻ 0.0
}

fn pick_cell(tf32[2, 2] m) → float ∪ none {
    return reduce via first from m at [i, j] let x ∴ x ≻ 1.0
}

main {
    let tf32[3] xs ← [1.0, 5.0, 3.0] ↦ tensor<f32, [3]>
    console.out ⇇ "§\n"(pick_first(xs))
    let tf32[2] ys ← [1.0, 2.0] ↦ tensor<f32, [2]>
    console.out ⇇ "§\n"(pick_none(ys))
    let tf32[0] empty_tensor ← empty
    console.out ⇇ "§\n"(pick_empty(empty_tensor))
    let list<f32> flat ← [0.5, 2.0, 3.0, 4.0]
    let tf32[2, 2] m ← flat ↦ tensor<f32, [2, 2]>
    console.out ⇇ "§\n"(pick_cell(m))
}
```

See also: [`none`](none.md), [`sum`](sum.md).

Fetch list: https://faberlang.dev/agents/index.md
