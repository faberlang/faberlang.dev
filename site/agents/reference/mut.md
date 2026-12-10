# mut

Declares a mutable binding.

**Term** `mut` · **Kind** `keyword` · **Category** `binding` · **Also** `let`, `mutable`

## Syntax

```
mut <type|_> <pattern> [← <expression>]
```

## Model

A `mut` binding is a mutable cell. Assignment is a state update
σ' = σ[ x ↦ v ], written `x ← v` and, for the
increment and decrement statements, `x ↑` and `x ↓`. The cell
keeps the type it was declared with, so every later store must fit it. A
scalar binds by copy: `mut int y ← x` gives `y` its own cell, and
writing `y` never changes `x`.

## Recommended Patterns

  - Declare with `mut` only when the value is reassigned, and let
        the checker infer the type: `mut _ computus ← 0`.
  - Update with `computus ← computus + 10`, or the statement forms
        `computus ↑` and `computus ↓`.
  - Choose `let` for everything that is written once; the mutable
        binding is the exception.

## Common Mistakes

  - **Declaring `mut` but never reassigning
        (`W0026`):** the checker suggests `let`.
  - **Omitting the type slot, or writing `var`
        (`E0288` / `E0324`):** `mut x ← 5` needs
        `mut _ x ← 5`, and `var` is not a binding word.
  - **Storing a value of another type (`E0829`):**
        `x ← "hello"` into an `int` cell is a mismatch.
  - **Assigning with `=` (`E0397`):** the only
        run-time store is `←`.

## Grammar

```ebnf
varia_decl ::= 'mut' type_annotation IDENTIFIER (('←' (value_marker? expression | await_rhs)) | (('↤' | '↞') (assignment | await_rhs) via_clause? inline_default?) | ('↢' expression))?
```

## Example

```fab
import from "norma:console"

main {
    mut _ computus ← 0
    console.out ⇇ "§\n"(computus)
    computus ← 1
    console.out ⇇ "§\n"(computus)
    computus ← computus + 10
    console.out ⇇ "§\n"(computus)

    let _ salutatio ← "Salve, Mundus!"
    console.out ⇇ "§\n"(salutatio)

    let _ x ← 10
    let _ y ← 20
    let _ summa ← x + y
    console.out ⇇ "§\n"(summa)

    mut _ nuntius ← "Salve"
    nuntius ← "Vale"
    console.out ⇇ "§\n"(nuntius)
}
```

See also: [`const`](const.md), [`←`](assign.md), [`↑`](post-inc.md).

Fetch list: https://faberlang.dev/agents/index.md
