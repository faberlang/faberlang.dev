# all

Marks a test hook as applying to every case.

**Term** `all` · **Kind** `keyword` · **Category** `testing`

## Syntax

```
all
```

## Model

`all` is a universal quantifier. On a `match` it demands
∀ v ∈ V: the arms must list every variant V_i of the union
U = V_1 ⊔ … ⊔ V_n and may not fall back on a catch-all, so the
analysis is closed-world by construction. On a test hook, as in `setup all { ... }`, the same word widens
the hook's reach: it also applies to every nested suite.
This exemplum uses the `match` form, with one arm for each variant of
`Condicio`.

## Recommended Patterns

  - Write `match all` over a union whose variants should stay in
        step with the code, so adding a variant breaks every such match until
        it is handled.
  - Put shared preparation in the outer suite as `setup all` when
        nested suites need it too; a plain `setup` serves only the
        suite's own cases.

## Common Mistakes

  - **Adding a `default` arm (`E1524`):**
        `all` forbids catch-all arms; list every variant instead.
  - **Leaving a variant out (`E1517`):** the match is
        non-exhaustive and the error names the missing variant.
  - **Expecting `setup all` to run once:** it runs before
        every case that it covers, not once per suite.

## Grammar

```ebnf
discerne_stmt ::= 'match' 'all'? discriminants '{' casu_variant_clause* ceterum_clause? '}'
```

## Example

```fab
import from "norma:console"

union Condicio {
    Activa,
    Quietus
}

fn narra(Condicio condicio) → string {
    match all condicio {
        case Activa {
            return "activa"
        }
        case Quietus {
            return "quietus"
        }
    }
}

main {
    let Condicio condicio ← variant Activa
    console.out ⇇ "§\n"(narra(condicio))
}
```

See also: [`setup`](setup.md), [`teardown`](teardown.md).

Fetch list: https://faberlang.dev/agents/index.md
