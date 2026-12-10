# match

Starts an exhaustive pattern match over a value or values.

**Term** `match` · **Kind** `keyword` · **Category** `branch`

## Syntax

```
match <subject> <block>
```

## Model

A `union` is a tagged sum (coproduct)
U = V_1 ⊔ … ⊔ V_n, each variant V_i carrying its own
payload. `match u` is case analysis over that sum: one arm per variant
V_i, binding the payload fields with `let`. Because the sum is
closed, the compiler can check that the arms cover every V_i. A
`match` is a statement, not an expression: each arm acts or returns.

## Recommended Patterns

  - List every variant explicitly and omit `default`, so adding a
        variant later makes each `match` fail to compile until it is
        handled.
  - Use `match all` to make that rule explicit (it forbids
        `default`).
  - Bind payload fields positionally, `case Pulsus let x, y`; a
        unit variant is written by name alone.

## Common Mistakes

  - **Leaving a variant out (`E1517`):** a `match`
        that misses a variant and has no `default` is rejected, naming
        the missing variant.
  - **Matching values of an open type (`E0869`):**
        `match` on an `int` with `case 1` is rejected;
        use `switch`.
  - **Binding the wrong number of fields (`E1321`):** the
        `let` list must match the variant's payload.
  - **Repeating an arm (`E1521`):** a second arm for the same
        variant is a duplicate pattern.

## Grammar

```ebnf
discerne_stmt ::= 'match' 'all'? discriminants '{' casu_variant_clause* ceterum_clause? '}'
casu_variant_clause ::= 'case' patterns statement_body
```

## Example

```fab
import from "norma:console"

union Condicio {
    Agens,
    Iners,
    Pendens
}

union Nuntius {
    Pulsus {
        int x
        int y
    },
    Clavis {
        string clavis
    },
    Finis
}

fn nomina(Condicio s) → string {
    match s {
        case Agens {
            return "agens"
        }
        case Iners {
            return "iners"
        }
        case Pendens {
            return "pendens"
        }
    }
}

fn tracta(Nuntius e) → none {
    match e {
        case Pulsus let x, y {
            console.out ⇇ "§\n"("pulsus: § §"(x, y))
        }
        case Clavis let clavis {
            console.out ⇇ "§\n"("clavis: §"(clavis))
        }
        case Finis {
            console.out ⇇ "§\n"("finis")
        }
    }
}

main {
    console.out ⇇ "§\n"("discerne exempla parata")
}
```

See also: [`union`](union.md), [`case`](case.md).

Fetch list: https://faberlang.dev/agents/index.md
