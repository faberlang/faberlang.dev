# default

Starts the default branch of a `switch` or `match` statement.

**Term** `default` · **Kind** `keyword` · **Category** `branch`

## Syntax

```
default <block>
```

## Model

`default` completes the partial map of a `switch` or
`match` to a total one: it takes exactly the scrutinee values that no
`case` above it covers, V ∖ (k_1 ∪ … ∪ k_n). It is
the last arm, so it can never shadow a `case`. A `switch`
without it simply does nothing for an unlisted value.

## Recommended Patterns

  - End an open-value `switch` with `default` so an
        unexpected value has a stated outcome.
  - In a `match` over a union, list the variants and omit
        `default`; the compiler then reports a variant you forgot.
  - Use `match all` when the arms must stay exhaustive as the
        union grows.

## Common Mistakes

  - **`default` in `match all` (`E1524`):**
        `all` forbids catch-all arms and requires every variant to be
        listed.
  - **A `case` after `default`
        (`E0133` / `E0129`):** `default` closes the
        block; the arms after it are a parse error in `switch` and
        `match` respectively.
  - **A `match` that misses a variant (`E1517`):**
        without `default`, every variant must be covered.

## Grammar

```ebnf
ceterum_clause ::= 'default' statement_body
```

## Example

```fab
import from "norma:console"

main {
    let _ tag ← "z"

    switch tag {
        case "a" {
            console.out ⇇ "§\n"("a")
        }
        default {
            console.out ⇇ "§\n"("default")
        }
    }
}
```

See also: [`switch`](switch.md), [`match`](match.md).

Fetch list: https://faberlang.org/agents/index.md
