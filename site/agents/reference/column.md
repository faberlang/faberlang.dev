# column

Declares one typed column inside a schema body (experimental).

**Term** `column` · **Kind** `keyword` · **Category** `type`

## Syntax

```
column <type> <name> (: <sourceName>)?
```

## Model

A relational heading is a finite set of attributes, each a pair of a name and a
domain. Inside a `schema` body every `column` contributes one such
attribute: a type, the public name, and optionally a source name after a colon,
`column int age : years`. The alias maps the public attribute onto a
differently named source column. A column that may be absent has the nullable
domain T ∪ none, written `string ∪ none`. Columns are
metadata: they describe a heading and produce no runtime value. The feature is
experimental.

## Recommended Patterns

  - Put one `column` per line, type first and name second.
  - Use the `: source` alias only when the public name differs from
        the source column.
  - Express an optional column as `T ∪ none`.

## Common Mistakes

  - **Two columns on one line (`E1671`):** each `column`
        row starts its own line.
  - **Dropping the keyword (`E0143`):** a bare `string a`
        row inside a schema is not a column.
  - **Repeating a name (`E0562`, `E0561`):** two columns
        with the same public name, or two that resolve to the same source
        column.

## Grammar

```ebnf
schema_column ::= 'column' type_annotation IDENTIFIER (':' IDENTIFIER)?
```

## Example

```fab
import from "norma:console"

schema Persona {
    column string nomen
    column int aetas : years
    column string ∪ none electronica : email
}

main {
    console.out ⇇ "§\n"("columns declared")
}
```

See also: [`schema`](schema.md).

Fetch list: https://faberlang.dev/agents/index.md
