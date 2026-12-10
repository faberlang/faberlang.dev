# ←

Assigns a value; `↞` converts a shaped tensor, vector or matrix into the destination place.

**Term** `←` · **Kind** `operator` · **Category** `binding` · **Also** `assignment`, `assign`

## Syntax

```
<place> ← <expression> | <place> ↞ <expression> [via <policy>] [⊥ <recovery>]
```

## Model

The only runtime store is `place ← value`. It replaces the content of
an assignable place (a `mut` binding, a field or an element), so a
program is a sequence of state updates
σ' = σ[ p ↦ v ]. Compile-time facts are a different
relation: `=` states a value known before the program runs (a constant,
a field default, an enum member) and is never a store. There are no compound
forms; `x ← x + 5` is the read-modify-write written out. Arithmetic on
the right is exact, and the destination checks the result once, at the store.

The shaped form `place ↞ value` converts every element of a tensor,
vector or matrix into the element type of the destination and requires the
same shape. It accepts the same `via` policy as a scalar conversion.

## Recommended Patterns

  - Declare the place `mut` and update it with
        `x ← x + 5`; use the postfix `x ↑` / `x ↓`
        statements for a unit step.
  - Build text with `s ← s + " munde"`: `+` concatenates
        strings, so no append method is needed.
  - Reach for `place ↤ value` when the destination type already
        fixes a conversion, and for `place ↞ value` when a whole shaped
        value converts into an existing shaped place.

## Common Mistakes

  - **Writing `x = 5`, `x += 1` or `x++`
        (`E0397`):** none of these is a statement; the store is
        `←`.
  - **Storing twice into a `let` (`E1502`):** a
        `let` is write-once; declare the place `mut`.
  - **Storing a value of another type (`E0829`):**
        `x ← "s"` into an `int` place is a type mismatch;
        convert with `↦` or `↤`.
  - **Assigning to a module constant (`E1499`):**
        `const int N = 5` is a fact, not a place.
  - **Converting between shapes that differ (`E1857`):**
        `↞` needs shapes that are equal or provably equal.

## Grammar

```ebnf
assignment ::= transfer ('←' ('copy'? assignment | await_rhs) | ('↤' | '↞') (assignment | await_rhs) via_clause? inline_default?)?
```

## Example

```fab
import from "norma:console"

main {
    mut int x ← 10
    x ← 20
    console.out ⇇ "§\n"(x)
    x ← x + 5
    console.out ⇇ "§\n"(x)
    x ← x - 10
    console.out ⇇ "§\n"(x)
    x ← x * 2
    console.out ⇇ "§\n"(x)
    x ← x / 3
    console.out ⇇ "§\n"(x)
    mut string s ← "salve"
    s ← s + " munde"
    console.out ⇇ "§\n"(s)
}
```

See also: [`=`](equals.md), [`const`](const.md), [`mut`](mut.md), [`↑`](post-inc.md), [`↓`](post-dec.md).

Fetch list: https://faberlang.org/agents/index.md
