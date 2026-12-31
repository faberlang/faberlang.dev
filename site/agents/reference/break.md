# break

Breaks out of the innermost loop.

**Term** `break` · **Kind** `keyword` · **Category** `jump`

## Syntax

```
break
```

## Model

`break` leaves the innermost breakable construct at once: a loop, or a
`do` block. With a bracketed `at [coords]` clause it exits the
targeted enclosing coordinate or atomic group directly. Execution resumes after
that construct, and the statements after the `break` in the body are
skipped. A `switch` or `match` is not breakable, so a
`break` written in one of their arms leaves the loop around it.

## Recommended Patterns

- Leave a search loop on the first hit with
  `if found { break }`.
- Prefer a head guard, `for from xs let x until stop(x)`, when
  the exit rule is a plain predicate.
- Use `break` inside `do { ... }` to skip the rest of a
  block that is not a loop.

## Common Mistakes

- **Using it outside a breakable block (`E1509`):** it
  needs an enclosing loop or `do` block.
- **Expecting `break outer` to leave an outer loop:**
  targeted exits require a bracketed `at` coordinate clause
  (`break at [i]`). `break outer` is bare `break`
  followed by the name `outer`, which is an unknown identifier
  (`E0510`).
- **Using it in a reduction body (`E1509`):** a reduction
  is not a loop; it ends with `return` (or `stop` in a
  carried reduction).

## Grammar

```ebnf
rumpe_stmt ::= 'break' (NO_NEWLINE apud_clause)?
```

## Example

```fab
import from "norma:console"

main {
    for exclusive 10 let i {
        if i ≡ 5 {
            break
        }

        console.out ⇇ "§\n"(i)
    }

    for exclusive 3 let exterior {
        for exclusive 10 let interior {
            if interior ≡ 2 {
                break
            }

            console.out ⇇ "§\n"("exterior←§, interior←§"(exterior, interior))
        }
    }
}
```

See also: [`continue`](continue.md), [`for`](for.md).

Fetch list: https://faberlang.org/agents/index.md
