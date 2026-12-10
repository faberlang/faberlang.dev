# case

Introduces a branch inside a `switch` or `match` statement.

**Term** `case` · **Kind** `keyword` · **Category** `branch`

## Syntax

```
case <expression> <block>
```

## Model

The arms of `switch` and `match` are an ordered, finite partial
map from a scrutinee to a block: {  k_1 ↦ B_1, …, k_n ↦ B_n
 }. In `switch`, a `case` lists values (k is a literal,
`case 1, 3` lists alternatives); in `match`, it lists patterns
over a closed set of variants, binding their payload with `let`. Arms
are tried from the top, the first one that matches runs, and control does not
fall through to the next arm.

## Recommended Patterns

  - Group equal outcomes in one arm, `case 200, 201 { ... }`,
        rather than repeating the block.
  - Use `switch` for open values (numbers, text) and
        `match` for unions and enums, binding payloads with
        `case Circle let r`.
  - End a `switch` with `default` when unlisted values need
        an outcome.

## Common Mistakes

  - **Repeating a value or pattern (`E1519` /
        `E1521`):** the second `case 1` in a `switch`, or
        the second arm for one variant in a `match`, can never run and
        is rejected.
  - **A case value of the wrong type (`E0977`):**
        `case "a"` over an `int` scrutinee is a pattern type
        mismatch.
  - **Literal arms in `match` (`E0869`):**
        `match` discriminates a closed set; test values with
        `switch`.
  - **Expecting C fall-through or a closing `break`:** each
        arm ends on its own. A `break` written inside a `case`
        leaves the enclosing loop, or is `E1509` outside one.

## Grammar

```ebnf
casu_elige_clause ::= 'case' expression (',' expression)* statement_body
casu_variant_clause ::= 'case' patterns statement_body
```

## Example

```fab
import from "norma:console"

main {
    let _ code ← 200

    switch code {
        case 200 {
            console.out ⇇ "§\n"("ok")
        }
        default {
            console.out ⇇ "§\n"("other")
        }
    }
}
```

See also: [`switch`](switch.md), [`match`](match.md).

Fetch list: https://faberlang.dev/agents/index.md
