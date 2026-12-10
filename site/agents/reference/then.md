# then

Introduces a compact statement consequent.

**Term** `then` · **Kind** `operator` · **Category** `branch` · **Also** `ergo`, `therefore`

## Syntax

```
<head> then <statement>
```

## Model

`then` (la `ergo`) is the compact consequent. A head such as
`if`, `else` or a loop takes either a block or
`then` followed by one statement, and the two are interchangeable:
`if c then s` and `if c { s }` denote the same program. The
condition of an `if` is a Boolean expression. The code below uses the block spelling throughout; each of those
bodies is a single statement and could be written with `then`.

## Recommended Patterns

  - Keep a one-statement consequent on the head line with
        `if x ≻ 5 then console.out ⇇ "big\ n"`, and open a
        block as soon as a second statement appears.
  - Read a two-way choice as head, consequent, `else` consequent;
        the Boolean may be a bare variable, as in `if valet { ... }`.
  - For a value rather than an effect, use
        `when c then a else b` instead.

## Common Mistakes

  - **Putting several statements after `then`:** the head
        owns only the first, so the others always run; no diagnostic fires.
  - **Omitting both the block and `then`
        (`E0366`):** a condition needs `{ ... }` or a
        `then` body.
  - **Using a non-Boolean condition:** a list of Booleans (the result
        of a lifted comparison) is not a truth value (`E1092`); reduce
        it first.

## Grammar

```ebnf
ergo_joint ::= 'then'
statement_body ::= block_stmt | ergo_joint statement | '∴' expression
```

## Example

```fab
import from "norma:console"

main {
    let _ x ← 10

    if x ≻ 5 {
        console.out ⇇ "§\n"("x magnum est")
    }

    let _ aetas ← 25

    if aetas ≽ 18 {
        console.out ⇇ "§\n"("adultus")
    }
    else {
        console.out ⇇ "§\n"("minor")
    }

    let _ puncta ← 85

    if puncta ≽ 90 {
        console.out ⇇ "§\n"("A")
    }
    else {
        console.out ⇇ "§\n"("non A")
    }

    let _ valet ← true

    if valet {
        console.out ⇇ "§\n"("Recte")
    }
}
```

See also: [`if`](if.md), [`for`](for.md), [`lambda`](lambda.md), [`return`](return.md), [`pass`](pass.md), [`then`](then.md).

Fetch list: https://faberlang.dev/agents/index.md
