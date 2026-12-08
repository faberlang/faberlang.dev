# exclusive

Creates an implied zero-start exclusive range with the English `exclusive` keyword.

**Term** `exclusive` · **Section** KEYWORDS

## Syntax

```
for exclusive <expression> let <name> { … }
```

## What this teaches

- Exclusive zero-start iteration — `for exclusive <finis>` iterates ascending from 0 up to (but not including) finis
- Explicit two-bound ranges use the `‥` glyph (`for range 0 ‥ 4`)

## Common mistakes

- confusing `exclusive` (stops before finis) with `inclusive` (includes finis) — `for exclusive 4` yields 0, 1, 2, 3 while `for inclusive 4` yields 0, 1, 2, 3, 4

## Example

```fab
main {
    # i = 0, 1, 2, 3 (stops before 4)
    for exclusive 4 let i {
        print i
    }
}
```

See also: [`inclusive`](inclusive.md), [`‥`](‥.md).

Fetch list: https://faberlang.dev/agents/index.md
