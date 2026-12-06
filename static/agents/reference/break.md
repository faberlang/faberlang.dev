# break

Breaks out of the innermost loop.

**Term** `break` · **Section** KEYWORDS

## Syntax

```
break
```

## What this teaches

- Loop control flow — `break` exits the innermost `while` or `for` loop immediately
- In nested loops, only the innermost loop is broken; outer loops continue executing

## Common mistakes

- Using `break` outside a breakable block — `while`, `for`, `do`, `send`, or `receive` (SEM030).

## Grammar

```
breakStmt :← 'rumpe'
```

## Expected output

```
0–4 (stops before 5), then nested pairs until interior hits 2.
```

## Example

```fab
main {
    # Break when reaching 5
    for exclusive 10 let i {
        if i ≡ 5 {
            break
        }

        print i
    }

    # Break in nested loop
    for exclusive 3 let exterior {
        for exclusive 10 let interior {
            if interior ≡ 2 {
                break
            }

            print "exterior←§, interior←§"(exterior, interior)
        }
    }
}
```

See also: [`continue`](continue.md), [`for`](for.md).

Fetch list: https://faberlang.dev/agents/index.md
