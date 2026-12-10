# elif

Adds an else-if branch after a previous si branch.

**Term** `elif` · **Kind** `keyword` · **Category** `branch` · **Also** `else if`

## Syntax

```
elif <condition> <block>
```

## Model

`elif` extends a conditional by one more guarded case. The chain
`if c1 { A } elif c2 { B } else { C }` is the nested conditional
\texttt{if c1 { A } else { if c2 { B } else { C } }}. The cases are
tried in order, the first condition that holds selects its block, and later
conditions are not evaluated. Each `elif` therefore runs under the
failure of all conditions before it.

## Recommended Patterns

  - Order the conditions from the most specific to the most general, since
        the first match wins.
  - Close the chain with `else` so every case is covered.
  - Switch to `switch` when every condition is an equality test on
        the same value.

## Common Mistakes

  - **Writing `else if` (`E0243`):** the arm is spelled
        `elif`.
  - **Repeating `if` after it (`E0366`):**
        `elif if c { }` is rejected; `elif` takes its
        condition directly.
  - **Overlapping conditions in the wrong order:** an earlier broad
        condition hides a later narrow one, so check the order by reading the
        chain top to bottom.

## Grammar

```ebnf
si_tail ::= expression arm ('elif' si_tail | secus_clause)?
```

## Example

```fab
import from "norma:console"

main {
    let int score ← 85

    if score ≽ 90 {
        console.out ⇇ "§\n"("excellent")
    }
    elif score ≽ 80 {
        console.out ⇇ "§\n"("good")
    }
    else {
        console.out ⇇ "§\n"("needs work")
    }
}
```

See also: [`if`](if.md), [`else`](else.md).

Fetch list: https://faberlang.org/agents/index.md
