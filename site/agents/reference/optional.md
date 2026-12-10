# optional

Marks a named `class` field as voluntary — the construction may omit the value. The parameter form is retired: write `T ∪ none x coalesce null`.

**Term** `optional` · **Kind** `keyword` · **Category** `function` · **Also** `voluntary`

## Syntax

```
<type> <name> optional [= default]
```

## Model

`optional` makes a class field voluntary: the construction may leave
the value out. Its type widens from T to T ∪ {none}, and
omission supplies `none`. The parameter form is retired: an omittable
parameter is declared with a nullable type and a default,
`int ∪ none n coalesce null`, so the declared type matches the body
type and an omitted call supplies `none`.

## Recommended Patterns

  - Mark a class field optional when the value may be absent from a
        record: `mut string email optional`.
  - Declare an omittable parameter with a nullable type and a default:
        `fn greet(string ∪ none titulus coalesce null)`, then test it
        before use; the checker narrows it in the branch.

## Common Mistakes

  - **Using the value as if it were always there (`E0974` /
        `E1260`):** an optional `int` cannot be stored in an
        `int` cell, and an optional `string` cannot be
        concatenated, until it has been checked.
  - **Omitting an argument that is not optional (`E1323`).**
  - **Writing a default with `=` (`E0152`):** a
        parameter default is `coalesce value`.
  - **Using a `?` suffix (`E0428`):** `string?`
        is not a type; write `string ∪ none`.

## Grammar

```ebnf
field_decl ::= (('let' | 'mut')? type_annotation IDENTIFIER 'optional'? ('=' const_init)?) | genus_const_decl
```

## Example

```fab
class User {
    mut string name
    mut string email optional
}
```

See also: [`coalesce`](coalesce.md), [`none`](none.md), [`∪`](cup.md), [`fn`](fn.md), [`class`](class.md).

Fetch list: https://faberlang.dev/agents/index.md
