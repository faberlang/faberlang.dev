# else

Runs the fallback branch when preceding conditional branches do not match.

**Term** `else` · **Kind** `keyword` · **Category** `branch` · **Also** `otherwise`

## Syntax

```
else <block>
```

## Model

`else` is the complement arm of a conditional. In
`if c { A } else { B }` the two blocks form a partition of the
cases: A runs when c holds and B runs on its complement ¬ c, so
exactly one of them runs. In a longer chain the `else` takes whatever
every earlier condition left over. It is the last arm and has no condition of
its own.

## Recommended Patterns

  - Use `else` when the two outcomes are complementary, rather than
        repeating the condition negated in a second `if`.
  - Close a multi-way chain with `else` after the last
        `elif`, so no case is silently skipped.
  - Return from the `if` arm and drop `else` when the
        remainder is the main path.

## Common Mistakes

  - **Writing `else if` (`E0243`):** the else-if arm is
        `elif`.
  - **Giving `else` a condition (`E0366`):**
        `else c { ... }` is rejected; `else` takes a block (or
        a `then` body) directly.

## Grammar

```ebnf
secus_clause ::= 'else' else_arm
else_arm ::= statement_body cape_clause?
```

## Example

```fab
import from "norma:console"

main {
    let int hour ← 23

    if hour ≺ 12 {
        console.out ⇇ "§\n"("morning")
    }
    else {
        console.out ⇇ "§\n"("afternoon-or-later")
    }
}
```

See also: [`if`](if.md), [`elif`](elif.md).

Fetch list: https://faberlang.dev/agents/index.md
