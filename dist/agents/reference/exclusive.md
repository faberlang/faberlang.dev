# exclusive

Creates an exclusive range with the English `exclusive` keyword.

**Term** `exclusive` · **Section** KEYWORDS

## Syntax

```
<expression> exclusive <expression>
```

## What this teaches

- Exclusive range iteration — `for range <initium> exclusive <finis>` iterates from initium up to (but not including) finis
- Range keyword pattern — `exclusive` provides a natural-language alternative to symbolic range syntax

## Common mistakes

- confusing `exclusive` (exclusive upper bound) with `inclusive` (inclusive) — `0 exclusive 4` yields 0,1,2,3 while `0 inclusive 4` yields 0,1,2,3,4

## Grammar

```
iterStmt :← 'itera' 'ab' expr 'ante' expr binding '{' stmt* '}'
```

## Expected output

```
none
```

## Example

```fab
main {
    # i = 0, 1, 2, 3 (stops before 4)
    for range 0 ‥ 4 let i {
        print i
    }
}
```

See also: [`inclusive`](inclusive.md), [`‥`](‥.md).

Fetch list: https://faberlang.dev/agents/index.md
