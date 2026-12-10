# thread

Distributed `reduce` via `sum` from … `thread` reduction inside an @ `kernel`.

**Term** `thread` · **Kind** `concept` · **Category** `reduction`

## Syntax

```
reduce via sum from <tf32[32]> at [i] thread lane let s { return <term> }
```

## Model

`thread` (Latin `filum`) turns a sum into its distributed form.
A finite sum can be regrouped by lane: with L lanes, lane ℓ folds the
cyclic share {  i : i ≡ ℓ ±od L  } and the partial sums are
combined,

```text

  ∑_{i} t_i  =  ∑_{ℓ = 0}^{L-1}   ∑_{i ≡ ℓ} t_i .

```

This is valid because addition is associative; floating-point addition is only
approximately so, so the distributed total matches the sequential fold within
tolerance, not bit for bit. The term body computes one numeric scalar from the
bound element and ends in a single `return`; it may change its own local
bindings, as `mut f32 t` does here. The distributed form belongs to
a `kernel`. Omit `thread` for the portable sequential
fold (see `summa.fab`).

## Recommended Patterns

  - Declare a `kernel`, bind the total once with
        `let f32 total ← reduce via sum from a at [i] thread lane let s`,
        and write it out with `out[0] ← total`.
  - Keep the term a pure function of the element; compute it with local
        statements before the closing `return`.
  - Compare against the sequential spelling with a tolerance, never for
        exact equality.

## Common Mistakes

  - **Using `thread` outside a `kernel`
        (`E1004`):** the thread form needs a kernel; on the host write
        the sequential reduction.
  - **Returning a non-scalar term (`E1031`):** each term must
        be a numeric scalar.
  - **Giving too few coordinates (`E0910`):** `at`
        needs one name per axis of the source, so a rank-two tensor needs
        `at [i, j]`.

## Grammar

```ebnf
filum_clause ::= 'thread' ('lane' | 'group' | 'ordered')
reducta_expr ::= reducta_head ('from' reducta_source | implied_range_tight) ('with' reducta_source)* apud_clause? reducta_group? (filum_clause? reducta_body)?
reducta_op ::= 'sum' | 'product' | 'max' | 'min' | 'argmax' | 'argmin' | 'all' | 'any' | 'count' | 'first' | IDENTIFIER
reducta_head ::= 'reduce' 'via' reducta_op | '∑' | '∏' | '∀' | '∃'
reducta_body ::= ('let' | 'mut') IDENTIFIER conversio_expr? ('with' IDENTIFIER conversio_expr?)* ('if' expression)* (block_stmt | '∴' expression)
apud_clause ::= 'at' '[' IDENTIFIER (',' IDENTIFIER)* ']'
```

## Example

```fab
@ public
kernel column_dot(tensor<f32, [33]> a, mut tensor<f32, [1]> out) → void {
    let f32 total ← ∑ from a at [i] thread lane let s {
        mut f32 t ← s * 1.4140625
        return t
    }
    out[0] ← total
}
```

See also: [`sum`](sum.md), [`thread`](thread.md), [`tensor`](tensor.md).

Fetch list: https://faberlang.org/agents/index.md
