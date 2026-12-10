# false

Represents the false boolean value.

**Term** `false` · **Kind** `keyword` · **Category** `logic`

## Syntax

```
false
```

## Model

The type `bool` has exactly two values, the carrier of the two-element
Boolean algebra B = {0, 1}. `false` (la `falsum`) is
the element 0: the identity of `or`, the absorbing element of
`and`, and the complement of `true`, so
`¬ true ≡ false`. It is a literal, a value, and there is no truthiness:
a condition must already be a `bool`, and no number, text or absent
value stands in for `false`. Printed words follow the code locale, so an
English file prints `false` and a Latin one `falsum`.

## Recommended Patterns

  - Initialize a flag with the literal:
        `let bool inactive ← false`.
  - Assert falsity with `assert ¬ inactive`, or compare with
        `≡ false` when the comparison itself is the point.
  - Keep absence separate from falsity: an optional flag is
        `bool ∪ none`, tested with `⊨ none`.

## Common Mistakes

  - **Confusing `false` with `none`
        (`E0409`):** `false` is a `bool` value;
        `none` names the absent-member type, and the null value is
        `null`.
  - **Using a number as a flag (`E0900`):**
        `let bool b ← 0` is refused, and `if 0 { ... }` is a
        type mismatch (`E0877`).
  - **Writing `false` as a prefix predicate
        (`E0238`):** `false x` is retired; compare with
        `x ≡ false`.
  - **Using `==` or `!` (`E0381`,
        `E1851`):** equality is `≡` and logical NOT is
        `¬`.

## Grammar

```ebnf
literal ::= NUMBER | STRING | ASCII_STRING | BACKTICK_STRING | OCTETI_STRING | 'true' | 'false' | 'null' | '∞' | 'NaN' | 'π'
```

## Example

```fab
import from "norma:console"

test "falsum is the false literal" {
    let bool inactive ← false
    assert inactive ≡ false
    assert ¬ inactive
}

test "falsum contrasts with verum" {
    assert false ≢ true
    assert false ≡ false
}

main {
    let bool inactive ← false
    console.out ⇇ "§\n"(inactive)
}
```

See also: [`true`](true.md), [`none`](none.md).

Fetch list: https://faberlang.dev/agents/index.md
