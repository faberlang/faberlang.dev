# const

Declares a compile-time constant.

**Term** `const` · **Kind** `keyword` · **Category** `binding` · **Also** `immutable`

## Syntax

```
const <type> <NAME> = <expression>
```

## Model

A `const` is a definition, not a store: N ≡ e where e can be
evaluated while compiling. It has no state and no write, so it is introduced
with `=` rather than the store arrow `←`, and it may be built
from other constants. Run-time values are a different kind of binding:
`let` is write-once and `mut` is writable, both with
`←`.

## Recommended Patterns

  - Declare a module constant with its type and a compile-time value:
        `const int FACTOR = 10`.
  - Derive constants from constants, `const int B = A * 3`, and put
        a type-level constant in a class as `const int Z = 1`, read as
        `P.Z`.
  - Use `const size N = 64` for a static dimension, and
        `let` or `mut` for anything computed at run time.

## Common Mistakes

  - **Using `←` with `const` (`E0310`):** a
        run-time `const` was retired; write `=`, or use
        `let`.
  - **A value known only at run time (`E1632`):**
        `const int N = f()` is not a compile-time constant.
  - **Assigning to a constant (`E1499` /
        `E1498`):** neither a module constant nor a class constant can
        be stored to.
  - **Run-time state at module level (`E1642`):**
        `let int x ← 5` outside `main` does not exist; a module
        holds constants and declarations.

## Grammar

```ebnf
fixum_decl ::= ('const' 'size' IDENTIFIER '=' NATURAL) | ('const' type_annotation IDENTIFIER '=' const_init)
genus_const_decl ::= 'const' type_annotation IDENTIFIER '=' const_init
```

## Example

```fab
import from "norma:console"

const int FACTOR = 10

main {
    let int answer ← FACTOR * 3
    console.out ⇇ "§\n"(answer)
}
```

See also: [`mut`](mut.md), [`let`](let.md), [`←`](assign.md).

Fetch list: https://faberlang.org/agents/index.md
