# continue

Continues with the next loop iteration.

**Term** `continue` · **Section** KEYWORDS

## Syntax

```
continue
```

## What this teaches

- Loop control — `continue` skips the rest of the current iteration and proceeds to the next.
- Nested loops — In nested loops, `continue` applies to the innermost loop.

## Common mistakes

- Using `continue` outside a loop — `continue` is only valid inside `while` or `for` (SEM031).

## Grammar

```
continueStmt :← 'continue'
```

## Expected output

```
Odd integers 1–9, then nested pairs skipping interior == 3.
```

## Example

```fab
main {
    # Skip even numbers
    for range 1 … 10 let i {
        if i % 2 ≡ 0 {
            continue
        }

        print i
    }

    # Continue in nested loop
    for exclusive 3 let exterior {
        for range 1 … 5 let interior {
            if interior ≡ 3 {
                continue
            }

            print "exterior←§, interior←§"(exterior, interior)
        }
    }
}
```

See also: [`break`](break.md), [`for`](for.md).

Fetch list: https://faberlang.dev/agents/index.md
