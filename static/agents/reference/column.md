# column

Declares one typed column inside a schema body (experimental).

**Term** `column` · **Section** KEYWORDS

## Syntax

```
column <type> <name> (: <sourceName>)?
```

## What this teaches

- Column rows — each `column` takes a type and a public name, one row per line.
- Source alias — `: sourceName` maps the public column to a differently named source column.
- Nullable columns — a column that may be absent is typed `T ∪ none`.

## Common mistakes

- Putting two columns on one line — each `column` row starts on its own line.

## Grammar

```
schemaColumn :← 'columna' typeAnnotation IDENTIFIER (':' IDENTIFIER)?
```

## Expected output

```
columns declared
```

## Example

```fab
schema Persona {
    column string name
    column int aetas : years
    column string ∪ none electronica : email
}

main {
    print "columns declared"
}
```

See also: [`schema`](schema.md).

Fetch list: https://faberlang.dev/agents/index.md
