# reducta-first

Returns the first element that satisfies a predicate, or null.

**Term** `reducta-first` · **Kind** `concept` · **Category** `reduction`

## Syntax

```
reduce via first from <source> [at [coords]] let <binder> { return <predicate> }
```

## Usage

A nonempty source need not contain a match. The result type is `T ∪ none` even when the source has a statically known positive length. Handle `null` or supply a fallback with `⁇`.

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

Fetch list: https://faberlang.org/agents/index.md
