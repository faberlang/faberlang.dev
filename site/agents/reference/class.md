# class

Declares a concrete type with fields and methods.

**Term** `class` · **Kind** `keyword` · **Category** `class` · **Also** `struct`

## Syntax

```
class <name> [<type-params>] <block>
```

## Model

A `class` is a product type with named fields,
C = ∏_i (f_i : T_i), together with the methods that act on it. A value is
built once by a construction literal that supplies each field, and a field with
a default (`=` followed by a compile-time value) may be left out. Every
field states how it can change: `let` is set at construction,
`mut` can be reassigned, and `const` is a compile-time constant of
the type.

## Recommended Patterns

  - Write a modifier on every field, `mut int x`, and give defaults
        with `=`: `mut int aetas = 0`.
  - Construct by naming the class and its fields:
        `Persona { nomen ← "Marcus" }`, then override defaults only
        where needed.
  - Prefer `let` fields for values that are fixed at construction,
        and `mut` only for state that changes.

## Common Mistakes

  - **A field without a modifier, or a removed one
        (`E0295` / `E0320`):** a bare `int x` and
        `static int y` are both refused.
  - **A construction that does not match the fields
        (`E0536` / `E0546`):** leaving out a required field, or
        naming one the class does not have.
  - **Using `←` for a default (`E1868`):** a field
        default uses `=`.
  - **Constructing like another language (`E0397` /
        `E0505`):** `P { x: 1 }` is a parse error and
        `P()` is not a call; write `P { x ← 1 }`.

## Grammar

```ebnf
genus_decl ::= 'class' IDENTIFIER generic_params? ('implements' contract_ref ((',' | '∩') contract_ref)*)? '{' genus_member* '}'
genus_member ::= annotation* (genus_field_decl | functio_method_decl) | kernel_decl | nondum_method_decl
field_decl ::= (('let' | 'mut')? type_annotation IDENTIFIER 'optional'? ('=' const_init)?) | genus_const_decl
typed_constructor ::= (type_annotation | hole_type) ('{' field_list? '}' construction_source? | json_literal) | '{' field_list '}' construction_source? | type_annotation '[' array_element_list? ']'
field_list ::= field_init (',' field_init)*
field_init ::= (field_key ('←' | '=') expression) | (field_key '↤' expression via_clause? inline_default?) | IDENTIFIER
```

## Example

```fab
import from "norma:console"

class Punctum {
    mut int x
    mut int y
}

class Persona {
    mut string nomen
    mut int aetas = 0
    mut bool activus = true
}

main {
    let Punctum p ← Punctum { x ← 10, y ← 20 }
    console.out ⇇ "§\n"(p.x)
    console.out ⇇ "§\n"(p.y)

    let Persona marcus ← Persona { nomen ← "Marcus" }
    console.out ⇇ "§\n"(marcus.nomen)
    console.out ⇇ "§\n"(marcus.aetas)
    console.out ⇇ "§\n"(marcus.activus)

    let Persona julia ← Persona { nomen ← "Julia", aetas ← 25, activus ← false }
    console.out ⇇ "§\n"(julia.nomen)
    console.out ⇇ "§\n"(julia.aetas)
    console.out ⇇ "§\n"(julia.activus)
}
```

See also: [`interface`](interface.md), [`implements`](implements.md).

Fetch list: https://faberlang.org/agents/index.md
