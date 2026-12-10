# schema

Declares an application-owned relational heading (experimental).

**Term** `schema` · **Kind** `keyword` · **Category** `type` · **Also** `relational heading`

## Syntax

```
schema <Name> { column <type> <name> ... }
```

## Model

A schema names a relational heading: the set of typed columns an application
expects in a database result. It is a declaration of structure and nothing
else. A heading H = {(n_1, T_1), …, (n_k, T_k)} is not a type with
values, constructors or behavior, so a program that declares one still runs
unchanged. The feature is experimental.

## Recommended Patterns

  - Declare one `schema` per result shape, with a PascalCase name and
        one `column` row per attribute.
  - Use a `class` when you need values, fields you construct, or
        methods; keep the schema for the heading.

## Common Mistakes

  - **Giving the schema methods (`E0312`):** a schema cannot
        declare a method.
  - **Attaching an interface (`E0311`):** a schema cannot take
        `implements` or any sub-type clause.
  - **Using the schema as a type (`E0767`):**
        `let P p ← P { name ← "x" }` names something that is not a
        type.

## Grammar

```ebnf
schema_decl ::= 'schema' IDENTIFIER '{' (schema_column (NEWLINE schema_column)*)? '}'
schema_column ::= 'column' type_annotation IDENTIFIER (':' IDENTIFIER)?
```

## Example

```fab
import from "norma:console"

schema Persona {
    column string nomen
    column int aetas
}

main {
    console.out ⇇ "§\n"("schema declared")
}
```

See also: [`column`](column.md), [`class`](class.md).

Fetch list: https://faberlang.org/agents/index.md
