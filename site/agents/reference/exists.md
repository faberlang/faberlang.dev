# ∃

Reduction glyphs compute sums, products, and all-or-any predicates over a source.

**Term** `∃` · **Kind** `concept` · **Category** `reduction`

## Syntax

```
∑ | ∏ | ∀ | ∃ from source at [index] let value ∴ expression
```

## Model

The four glyphs are the big operators over a finite index set $`I`$ with a term
$`t_i`$ per member:
``` math
\texttt{∑} = \sum_{i \in I} t_i, \qquad
  \texttt{∏} = \prod_{i \in I} t_i, \qquad
  \texttt{∀} = \bigwedge_{i \in I} t_i, \qquad
  \texttt{∃} = \bigvee_{i \in I} t_i .
```
Each is a fold with an identity element ($`0`$, $`1`$, true, false), so an empty
source needs no special case: `∑ exclusive 0` is $`0`$ and
`∏ exclusive -3` is $`1`$. The source is a tensor or matrix after
`from`, or an implied range such as `exclusive n`; `at [i]`
names the coordinates; the term is the expression after `∴`.
`∑` and `∏` need a numeric scalar term, `∀` and
`∃` a `bool`.

## Recommended Patterns

- Write a transformed sum as `∑ from a at [i] let x ∴ 2.0 * x`;
  on a rank-one source the `at` clause may be left out.
- Sum over an index range with an implied range:
  `∑ exclusive n let k ∴ k * k`.
- Use the word form (`reduce via sum`, `max`, `first`,
  …) for the operators that have no glyph.

## Common Mistakes

- **Reducing a list (`E1027`):** only tensors, matrices and
  written ranges are reduction sources.
- **Using the wrong term type (`E1031`, `E1032`):**
  a `∑` or `∏` term must be a numeric scalar, a `∀`
  or `∃` term must be a `bool`.
- **Leaving out `from` (`E0233`):** `∑ t` has no
  reduction source; write `∑ from t at [i] let x ∴ x`.

## Grammar

```ebnf
reducta_head ::= 'reduce' 'via' reducta_op | '∑' | '∏' | '∀' | '∃'
reducta_expr ::= reducta_head ('from' reducta_source | implied_range_tight | reverse_range_tight) ('with' reducta_source)* apud_clause? reducta_group? (filum_clause? reducta_body)?
reducta_body ::= ('let' | 'mut') (array_pattern | IDENTIFIER conversio_expr? ('with' IDENTIFIER conversio_expr?)*) ('if' expression)* (block_stmt | '∴' expression)
```

## Example

```fab
import from "norma:console"

fn double_sum(tf32[4] a) → f32 {
    return ∑ from a at [i] let x ∴ 2.0 * x
}

fn shifted_product(tf32[4] a) → f32 {
    return ∏ from a at [i] let x ∴ x + 1.0
}

fn all_pos(tf32[4] a) → bool {
    return ∀ from a at [i] let x ∴ x ≻ 0.0
}

fn any_huge(tf32[4] a) → bool {
    return ∃ from a at [i] let x ∴ x ≻ 2.5
}

fn range_squares(signed n) → signed {
    return ∑ exclusive n let k ∴ k * k
}

main {
    let list<f32> flat ← [1.0, 2.0, 3.0, 4.0]
    let tf32[4] a ← flat ↦ tensor<f32, [4]>
    console.out ⇇ "§\n"(double_sum(a))
    console.out ⇇ "§\n"(shifted_product(a))
    console.out ⇇ "§\n"(all_pos(a))
    console.out ⇇ "§\n"(any_huge(a))
    console.out ⇇ "§\n"(range_squares(4))
    console.out ⇇ "§\n"(range_squares(0))
    console.out ⇇ "§\n"(range_squares(-3))
    console.out ⇇ "§\n"(∑ exclusive 0)
    console.out ⇇ "§\n"(∏ exclusive -3)
}
```

Fetch list: https://faberlang.org/agents/index.md
