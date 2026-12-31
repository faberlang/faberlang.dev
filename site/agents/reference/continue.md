# continue

Continues with the next loop iteration.

**Term** `continue` · **Kind** `keyword` · **Category** `jump`

## Syntax

```
continue
```

## Model

`continue` ends the current iteration of the innermost loop (or, when
qualified with `at [coords]`, the targeted enclosing coordinate or
atomic group) and resumes at that loop’s next step: the next element or guard
test of a `for`. It is a jump to the loop head, so the statements after
it in the body are skipped.

## Recommended Patterns

- Skip unwanted items at the top of the body,
  `if i % 2 ≡ 0 { continue }`, so the rest stays unindented.
- Prefer a filter in the head, `for from xs let x if keep(x)`,
  when the skip rule is a plain predicate.
- Group several rejection tests in a `guard { ... }` whose
  clauses each `continue`.

## Common Mistakes

- **Using `continue` outside a loop (`E1510`):**
  a plain `do` block or an `if` in `main` is not a
  loop.
- **Expecting `continue i` to continue an outer loop:**
  targeted continues require a bracketed `at` coordinate clause
  (`continue at [i]`). `continue i` is bare
  `continue` followed by an unreachable statement
  (`W0016`).
- **Using it in a reduction body (`E1510`):** a reduction
  is not a loop, so `continue` has nothing to continue.

## Grammar

```ebnf
perge_stmt ::= 'continue' (NO_NEWLINE apud_clause)?
```

## Example

```fab
import from "norma:console"

main {
    for range 1 … 10 let i {
        if i % 2 ≡ 0 {
            continue
        }

        console.out ⇇ "§\n"(i)
    }

    for exclusive 3 let exterior {
        for range 1 … 5 let interior {
            if interior ≡ 3 {
                continue
            }

            console.out ⇇ "§\n"("exterior←§, interior←§"(exterior, interior))
        }
    }
}
```

See also: [`break`](break.md), [`for`](for.md).

Fetch list: https://faberlang.org/agents/index.md
