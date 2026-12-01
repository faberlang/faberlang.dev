# ref

Introduces borrowed iteration or borrowed parameters.

**Term** `ref` · **Section** KEYWORDS

## Syntax

```
ref <expression>
```

## What this teaches

- Borrowed iteration — `for ref <expr> let <ident> { ... }` iterates over a collection without taking ownership.
- Tabula key iteration — iterating over map keys via borrowed iteration.
- Index iteration — iterating over list indices via `ref`.

## Common mistakes

- Passing a `ref` parameter to a `mut` or `from` position — mode mismatch; cannot pass a read-only reference where mutation or consumption is expected (SEM057).

## Grammar

```
forDeStmt :← 'itera' 'de' expr 'sit' ident block
```

## Expected output

```
Scalar stdout smoke (see body).
```

## Backend

```
Cross-ref: itera/de.fab.
```

## Example

```fab
main {
    let map<string, int> persona ← { "name": 1, "aetas": 30 }

    for ref persona let clavis {
        print clavis
    }

    let list<int, size 3> numeri ← [10, 20, 30]

    for ref numeri let index {
        print index
    }
}
```

See also: [`from`](from.md), [`mut (function)`](mut (function).md).

Fetch list: https://faberlang.dev/agents/index.md
