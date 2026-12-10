# ∴

Compact statement bodies via ergo and valued-return bodies via ∴.

**Term** `∴` · **Kind** `operator` · **Category** `branch`

## Syntax

```
<head> then <statement> | <head> ∴ <expression>
```

## Model

`then` (la `ergo`) introduces exactly one statement as the body
of a control-flow head, so `if c then s` is the same as
`if c { s }`. The glyph `∴ e` is the fused form
`then return e`: it ends a body with a value. Together they give the
guard clause, a head that either leaves the function or falls through to the
code below it.

## Recommended Patterns

  - Clamp or reject early with
        `if x ≺ 0 then return 0`, then fall through to the main path.
  - Return a found item from a loop with
        `if item ≡ target then return item`.
  - Use `∴ expr` where the whole body is one returned value, for
        example an anonymous function `(int x) → int ∴ x * 2`.

## Common Mistakes

  - **Expecting `then` to take two statements:** only the
        first statement belongs to the head. In
        `if c then a ↑ b ↑` the second step runs unconditionally, with no
        diagnostic; use a block.
  - **Writing the ASCII arrow (`E0327`):**
        `fn f(int a) -> int { ... }` has no body; the return type
        uses `→`.
  - **Reaching for `c ? a : b` (`E0383`):** the value
        form is `when c then a else b`, not a statement body.

## Grammar

```ebnf
ergo_joint ::= 'then'
statement_body ::= block_stmt | ergo_joint statement | '∴' expression
```

## Example

```fab
import from "norma:console"

fn clamp(int x) → int {
    if x ≺ 0 then return 0

    if x ≻ 100 then return 100

    return x
}

fn inveni(list<int> res, int quaesitum) → int ∪ none {
    for from res let item {
        if item ≡ quaesitum then return item
    }

    return null
}

main {
    console.out ⇇ "§\n"(clamp(-5))
    console.out ⇇ "§\n"(clamp(150))
    console.out ⇇ "§\n"(inveni([10, 20, 42], 42))
}
```

See also: [`if`](if.md), [`return`](return.md), [`lambda`](lambda.md), [`then`](then.md).

Fetch list: https://faberlang.org/agents/index.md
