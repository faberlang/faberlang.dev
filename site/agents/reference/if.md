# if

Starts a conditional branch that runs when its condition is true.

**Term** `if` · **Kind** `keyword` · **Category** `branch`

## Syntax

```
if <condition> <block>
```

## Model

`if c { B }` is guarded execution: it evaluates the Boolean c and
runs B only when c holds. Otherwise the statement is the identity and
leaves the state unchanged. The condition must be a Boolean value; there is no
truthiness conversion from numbers or text. Written next to each other, two
`if` statements are independent: each tests its own condition.

## Recommended Patterns

  - Write the condition bare, `if x ≻ 5 { ... }`, with a block
        or `then` body, and no parentheses.
  - Use `if c then return x` for a one-line guard, and
        `if c ∴ x` for a guard that returns a value.
  - Chain mutually exclusive cases with `elif` / `else`
        rather than a series of separate `if`.

## Common Mistakes

  - **A non-Boolean condition (`E0877`):**
        `if x { ... }` over an `int` is rejected; compare it
        with `≢ 0`.
  - **Using `==` (`E0381`):** equality is
        `≡`, and inequality is `≢`.
  - **A condition without its body (`E0366`):**
        `if c return` needs a `{ ... }` block or
        `then`.
  - **Writing `else if` (`E0243`):** the spelling is
        `elif`.

## Grammar

```ebnf
si_stmt ::= 'if' si_tail
si_tail ::= expression arm ('elif' si_tail | secus_clause)?
```

## Example

```fab
import from "norma:console"

test "si runs its body on a verum condition" {
    let int x ← 10
    mut bool maior ← false

    if x ≻ 5 {
        maior ← true
    }

    assert maior
}

test "si skips its body on a falsum condition" {
    let int x ← 10
    mut bool maior ← false

    if x ≻ 20 {
        maior ← true
    }

    assert ¬ maior
}

test "si block body runs every statement" {
    let int aetas ← 25
    mut int gradus ← 0

    if aetas ≽ 18 {
        gradus ← gradus + 1
        gradus ← gradus + 1
    }

    assert gradus ≡ 2
}

main {
    let int x ← 10

    if x ≻ 5 {
        console.out ⇇ "§\n"("x maior quam 5")
    }

    if x ≻ 20 {
        console.out ⇇ "§\n"("x maior quam 20")
    }

    let int aetas ← 25

    if aetas ≽ 18 {
        console.out ⇇ "§\n"("Adult")
        console.out ⇇ "§\n"("Can vote")
    }
}
```

See also: [`elif`](elif.md), [`else`](else.md), [`then`](then.md).

Fetch list: https://faberlang.dev/agents/index.md
