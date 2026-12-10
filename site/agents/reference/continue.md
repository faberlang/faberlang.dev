# continue

Continues with the next loop iteration.

**Term** `continue` · **Kind** `keyword` · **Category** `jump`

## Syntax

```
continue
```

## Model

`continue` ends the current iteration of the innermost loop and resumes
at the loop's next step: the next element of a `for`, the next test of
a `while`. It is a jump to the loop head, so the statements after it in
the body are skipped. It takes no label and always refers to the nearest
enclosing loop.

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
  - **Expecting it to continue an outer loop:** in nested loops it
        applies to the innermost one. A trailing name is not a label:
        `continue i` is `continue` followed by an unreachable
        statement (`W0016`).
  - **Using it in a reduction body (`E1510`):** a reduction
        is not a loop, so `continue` has nothing to continue.

## Grammar

```ebnf
perge_stmt ::= 'continue'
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

Fetch list: https://faberlang.dev/agents/index.md
