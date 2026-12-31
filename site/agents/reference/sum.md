# sum

Sequential sum-reduce expression: `reduce` via `sum` from <tensor> at [i] `let` s.

**Term** `sum` · **Kind** `concept` · **Category** `reduction`

## Syntax

```
reduce via sum from <source> at [coords] let <binder> { return <term> }
```

## Model

`reduce via sum` (Latin `reducta via summa`) is the sequential
fold of addition over a tensor. For a source $`a`$ and a term $`t`$ computed from
each element,
``` math
\texttt{reduce via sum from a} \;=\; \sum_{i} t(a_i),
```
accumulated left to right from the identity $`0`$, one term per element. The
body is a single `return`, after any local statements, and its value must
be a numeric scalar. With the identity term `return s` the fold is the
same sum as `a.sum()`, and the program asserts that the two agree
within a tolerance; with `s + 1.0` each element contributes one more,
which is why the shifted total is the plain total plus the element count.

## Recommended Patterns

- Use `a.sum()` for a plain sum and the reduction when each
  element is transformed first.
- Compute a term with local `mut` statements and finish with one
  `return`.
- Spell the distributed form with `thread` only inside a
  `kernel` (see `filum.fab`).

## Common Mistakes

- **Returning a non-scalar term (`E1031`):** the term must be
  a numeric scalar, not text or a list.
- **Doing output or other effects in the body (`E0992`):** a
  reduction body is a pure fold term.
- **Summing a `list` (`E1027`):** the source must be a
  tensor, a matrix or a written range.

## Grammar

```ebnf
reducta_expr ::= reducta_head ('from' reducta_source | implied_range_tight | reverse_range_tight) ('with' reducta_source)* apud_clause? reducta_group? (filum_clause? reducta_body)?
reducta_head ::= 'reduce' 'via' reducta_op | '∑' | '∏' | '∀' | '∃'
reducta_op ::= 'sum' | 'product' | 'max' | 'min' | 'argmax' | 'argmin' | 'all' | 'any' | 'count' | 'first' | IDENTIFIER
reducta_body ::= ('let' | 'mut') (array_pattern | IDENTIFIER conversio_expr? ('with' IDENTIFIER conversio_expr?)*) ('if' expression)* (block_stmt | '∴' expression)
apud_clause ::= 'at' '[' IDENTIFIER (',' IDENTIFIER)* ']'
```

## Example

```fab
import from "norma:console"

fn identity(tensor<f32, [8]> a) → f32 {
    return ∑ from a at [i] let s ∴ s
}

fn shifted(tensor<f32, [8]> a) → f32 {
    return ∑ from a at [i] let s {
        mut f32 t ← s
        t ← t + 1.0
        return t
    }
}

main {
    let list<f32> flat ← [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0]
    let tf32[8] a ← flat ↦ tensor<f32, [8]>
    let f32 method_sum ← a.sum()
    let f32 folded ← identity(a)
    let f32 shifted_total ← shifted(a)
    assert (method_sum - folded).abs() ≼ 1e-5 * method_sum.abs().maximum(1.0) panic "the identity term must agree with the .sum() method"
    console.out ⇇ "§\n"(method_sum)
    console.out ⇇ "§\n"(folded)
    console.out ⇇ "§\n"(shifted_total)
}
```

See also: [`tensor`](tensor.md), [`thread`](thread.md).

Fetch list: https://faberlang.org/agents/index.md
