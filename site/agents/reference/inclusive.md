# inclusive

Creates an implied zero-start inclusive range with the English `inclusive` keyword.

**Term** `inclusive` · **Section** KEYWORDS

## Syntax

```
for inclusive <expression> let <name> { … }
```

## What this teaches

- Inclusive zero-start iteration — `for inclusive <finis>` iterates ascending from 0 through and including finis
- Explicit two-bound ranges use the `…` glyph (`for range 0 … 3`)

## Common mistakes

- confusing `inclusive` (includes finis) with `exclusive` (stops before finis)

## Example

```fab
main {
    # i = 0, 1, 2, 3 (includes 3)
    for inclusive 3 let i {
        print i
    }
}
```

See also: [`exclusive`](exclusive.md), [`…`](….md).

Fetch list: https://faberlang.dev/agents/index.md
