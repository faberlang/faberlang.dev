# true

Represents the true boolean value.

**Term** `true` · **Kind** `keyword` · **Category** `logic`

## Syntax

```
true
```

## Model

The type `bool` has exactly two values, the carrier of the two-element
Boolean algebra B = {0, 1}. `true` (la `verum`) is
the element 1: the identity of `and`, the absorbing element of
`or`, and the complement of `false`. It is a literal, a value,
and a condition is not coerced: only a `bool` can stand in
`if` or `assert`, so `true` alone is already a complete
condition. Printed words follow the code locale, so an English file prints
`true` and a Latin one `verum`.

## Recommended Patterns

  - Use a `bool` binding directly as the condition:
        `assert active`.
  - Spell the literal `true`; reach for `≡ true` only when
        the comparison is what you want to state.
  - Combine flags with `and` / `or` and negate with
        `¬`; never compare a flag with a number.

## Common Mistakes

  - **Capitalizing it (`E0510`):** `True` is an unknown
        name; the literal is lowercase.
  - **Using a number or text as a condition
        (`E0877`):** `if 1 { ... }` is a type mismatch, and
        `let bool b ← 1` is refused (`E0900`).
  - **Writing `true` as a prefix predicate
        (`E0238`):** `true x` is retired; compare with
        `x ≡ true`, and test for presence with `x ⊭ none`.
  - **Using `==` (`E0381`):** equality is `≡`.

## Grammar

```ebnf
literal ::= NUMBER | STRING | ASCII_STRING | BACKTICK_STRING | OCTETI_STRING | 'true' | 'false' | 'null' | '∞' | 'NaN' | 'π'
```

## Example

```fab
import from "norma:console"

test "verum is the true literal" {
    let bool active ← true
    assert active
    assert active ≡ true
}

test "verum stands alone as a truthy condition" {
    assert true
}

main {
    let bool active ← true
    console.out ⇇ "§\n"(active)
}
```

See also: [`false`](false.md), [`none`](none.md).

Fetch list: https://faberlang.dev/agents/index.md
