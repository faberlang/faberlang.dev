# switch

Starts a value-based branch statement.

**Term** `switch` · **Kind** `keyword` · **Category** `branch` · **Also** `choose`

## Syntax

```
switch <expression> <block>
```

## Model

`switch v` is dispatch by equality over an open set of values: it
compares v with the listed constants in order and runs the block of the
first equal one, v = k_i ⇒ B_i. The constants form a finite map,
`default` is the total completion, and without `default` an
unlisted value runs nothing. Unlike `match`, nothing is assumed about
the set of possible values.

## Recommended Patterns

  - Replace a ladder of `if x ≡ k` tests on one discriminant with
        \texttt{switch x { case k { ... } }}.
  - List alternatives in one arm, `case 404, 410 { ... }`.
  - Switch on text or numbers, and add `default` when every value
        needs an outcome.

## Common Mistakes

  - **Repeating a case value (`E1519`):** the later arm could
        never run.
  - **A case of another type (`E0977`):** the case values
        must have the scrutinee's type.
  - **Using `switch` for several fields:** it has one
        discriminant; tests over different fields stay as `if`.
  - **Expecting `break` to end the arm:** arms do not fall
        through, and a `break` inside one leaves the enclosing loop
        (`E1509` when there is none).

## Grammar

```ebnf
elige_stmt ::= 'switch' expression '{' casu_elige_clause* ceterum_clause? '}' cape_clause?
casu_elige_clause ::= 'case' expression (',' expression)* statement_body
ceterum_clause ::= 'default' statement_body
```

## Example

```fab
import from "norma:console"

main {
    let string condicio ← "agens"

    switch condicio {
        case "pendens" {
            console.out ⇇ "§\n"("exspectat...")
        }
        case "agens" {
            console.out ⇇ "§\n"("currit")
        }
        case "perfectum" {
            console.out ⇇ "§\n"("perfectum")
        }
    }

    let int codex ← 200

    switch codex {
        case 200 {
            console.out ⇇ "§\n"("Recte")
        }
        case 404 {
            console.out ⇇ "§\n"("non inventum")
        }
        case 500 {
            console.out ⇇ "§\n"("error ministri")
        }
    }

    let string modus ← "opera"

    switch modus {
        case "labor" {
            console.out ⇇ "§\n"("modus laboris")
            console.out ⇇ "§\n"("verba multa")
        }
        case "opera" {
            console.out ⇇ "§\n"("modus operis")
            console.out ⇇ "§\n"("opera parata")
        }
    }
}
```

See also: [`case`](case.md), [`default`](default.md).

Fetch list: https://faberlang.dev/agents/index.md
