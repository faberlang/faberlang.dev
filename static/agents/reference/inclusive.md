# inclusive

Creates an inclusive range with the English `inclusive` keyword.

**Term** `inclusive` · **Section** KEYWORDS

## Syntax

```
<expression> inclusive <expression>
```

## What this teaches

- Inclusive range — `for range <initium> inclusive <finis>` iterates including both endpoints
- Range iteration — combining `for range` with `inclusive` for bounded loops

## Common mistakes

- confusing `inclusive` (inclusive range bound) with the loop word or the range type

## Grammar

```
iterStmt :← 'itera' 'ab' expr 'usque' expr binding block
```

## Expected output

```
0, 1, 2, 3 (inclusive range through finis).
```

## Example

```fab
main {
    # i = 0, 1, 2, 3 (includes 3)
    for range 0 … 3 let i {
        print i
    }
}
```

See also: [`exclusive`](exclusive.md), [`…`](….md).

Fetch list: https://faberlang.dev/agents/index.md
