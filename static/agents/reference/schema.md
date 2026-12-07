# schema

Declares an application-owned relational heading (experimental).

**Term** `schema` · **Section** KEYWORDS · **Also resolves** `relational heading`

## Syntax

```
schema <Name> { column <type> <name> ... }
```

## What this teaches

- Relational headings — `schema Name { ... }` names the columns an application reads from a database result.
- Declaration only — a schema carries column metadata, not a runtime value, so a program that declares one still runs unchanged.

## Common mistakes

- Giving a schema methods or `implements` — a schema is a heading, not a class; both are rejected at parse time.

## Grammar

```
schemaDecl :← 'schema' IDENTIFIER '{' (schemaColumn (NEWLINE schemaColumn)*)? '}'
```

## Expected output

```
schema declared
```

## Example

```fab
schema Persona {
    column string name
    column int aetas
}

main {
    print "schema declared"
}
```

See also: [`column`](column.md), [`class`](class.md).

Fetch list: https://faberlang.dev/agents/index.md
