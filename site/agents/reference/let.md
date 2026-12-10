# let

Declares an inferred immutable local.

**Term** `let` · **Kind** `keyword` · **Category** `binding`

## Syntax

```
let <name> [← <expression>]
```

## Model

A `let` binding is single assignment: it receives its value exactly once
and never changes. The value may be given at the declaration,
`let _ nomen ← "Marcus"`, or later, as in
`let _ label` followed by `label ← "deferred"`; in either case
the checker proves that every read follows the one write. The type slot is
always written, and `_` asks the checker to infer it. Read-only is deep:
a `let` container cannot be changed through its name, either.

## Recommended Patterns

  - Make `let` the default binding and reach for `mut` only
        when a value really changes.
  - Use `let _ x ← expr` to infer the type, or name it,
        `let int x ← expr`, when it documents the code.
  - Declare first and assign once when the value depends on a branch.

## Common Mistakes

  - **Omitting the type slot (`E0288`):** `let x ← 5`
        needs `let _ x ← 5`.
  - **Assigning twice (`E1502`), or reading before the write
        (`E1578`):** a `let` takes one assignment, and every read
        must follow it on every path.
  - **Changing a `let` container (`E1503` /
        `E1662`):** `xs.append(2)` on a `let` list is
        refused, and so is aliasing it into a `mut` name without
        `copy`.
  - **Redeclaring a name in the same scope (`E0559`).**

## Grammar

```ebnf
sit_decl ::= ('let' 'size' name_slot '←' expression) | ('let' type_annotation name_slot (('←' (value_marker? expression | await_rhs)) | (('↤' | '↞') (assignment | await_rhs) via_clause? inline_default?) | ('↢' expression))?)
```

## Example

```fab
import from "norma:console"

main {
    let _ salve ← "Salve"
    let _ nomen ← "Marcus"
    let _ nuntius ← "§, §!"(salve, nomen)
    console.out ⇇ "§\n"(nuntius)
    let _ label
    label ← "deferred"
    console.out ⇇ "§\n"(label)
    let _ idem ← nuntius
    console.out ⇇ "§\n"(idem)
}
```

See also: [`const`](const.md), [`mut`](mut.md), [`←`](assign.md).

Fetch list: https://faberlang.org/agents/index.md
