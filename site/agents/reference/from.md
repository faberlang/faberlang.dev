# from

Extracts fields from a value into local bindings.

**Term** `from` · **Kind** `keyword` · **Category** `binding`

## Syntax

```
from <expression> <let|mut> <field> [, ...] [rest <ident>]
```

## Model

Field extraction is destructuring by projection. For a record or class value
v with fields f_1, …, f_n, the statement
`from v let f_1, f_2` binds each name to \pi_{f_i}(v). It is
shorthand for a run of `let f ← v.f` bindings, which is what the example
below spells out by hand. The word is `from` in every one of its uses,
extraction as well as import and iteration.

## Recommended Patterns

  - Pull several fields at once with `from p let nomen, aetas`.
  - Rename with `as`, `from p let nomen as who`, and keep
        the leftover fields as a record with a final
        `from p let nomen, rest others`.
  - Write `mut` instead of `let` for writable local copies:
        `from p mut nomen`.

## Common Mistakes

  - **Naming a field the value lacks (`E0548` /
        `E0543`):** a class without that field is `E0548`, and a
        value that has no fields at all, such as an `int`, is
        `E0543`.
  - **Assigning to an extracted `let` name
        (`E1502`):** extract with `mut` if it must change.
  - **Extracting into a name already in scope
        (`E0559`):** each extracted name is a new binding.
  - **Putting `rest` anywhere but last
        (`E0175`).**

## Grammar

```ebnf
ex_stmt ::= 'from' expression ('let' | 'mut') extract_fields
extract_fields ::= extract_field (',' extract_field)* (',' ceteri_field)? | ceteri_field
extract_field ::= IDENTIFIER ('as' IDENTIFIER)?
```

## Example

```fab
import from "norma:console"

class Persona {
    mut string nomen
    mut int aetas
}

main {
    let _ p ← Persona { nomen ← "Marcus", aetas ← 30 }
    let string nomen ← p.nomen
    let int aetas ← p.aetas
    console.out ⇇ "§\n"(nomen)
    console.out ⇇ "§\n"(aetas)
}
```

See also: [`ref`](ref.md), [`as`](as.md), [`rest`](rest.md).

Fetch list: https://faberlang.dev/agents/index.md
