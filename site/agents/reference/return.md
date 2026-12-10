# return

Returns a value from a function.

**Term** `return` · **Kind** `keyword` · **Category** `jump`

## Syntax

```
return <expression>
```

## Model

`return e` is the normal exit of a function f : A → R: it ends
the call and makes e ∈ R the result. A bare `return` is the exit of
a function with no result value. Every control path of a function with a
return type must end in a `return` of that type (or in a throw, for a
function with a `⇥` channel); the second exit is reached with
`throw`, not `return`.

## Recommended Patterns

  - Return early on the special cases, then the main result at the end,
        so the function has one straight path.
  - Write a single guard exit in one line:
        `if x ≺ 0 then return 0`, or `if x ≺ 0 ∴ 0` for a
        value.
  - State the result type with `→ T`; a function with no value
        omits it and uses bare `return`.

## Common Mistakes

  - **Returning a value from a function with no result type
        (`E1513`):** `return 1` needs an explicit
        `→ T`; the same applies in `main`.
  - **A result of the wrong type, or a missing one
        (`E1040`):** `return` must match the declared type.
  - **A path that never returns (`E1512`):** an
        `if` without `else` that returns leaves the other path
        open.
  - **Writing code after `return`:** it never runs and is
        reported as unreachable (`W0016`).

## Grammar

```ebnf
redde_stmt ::= 'return' ('thread' expression? | 'await' expression | expression?)
```

## Example

```fab
import from "norma:console"

fn adde(int a, int b) → int {
    return a + b
}

fn saluta(string nomen) → string {
    return "Salve, " + nomen
}

fn duoetquadraginta() → int {
    return 42
}

fn tace() → void {
    return
}

fn porta(int x) → int {
    if x ≺ 0 then return 0

    return x * 2
}

main {
    console.out ⇇ "§\n"(adde(10, 20))
    console.out ⇇ "§\n"(saluta("Munde"))
    console.out ⇇ "§\n"(duoetquadraginta())
    tace()
    console.out ⇇ "§\n"(porta(-5))
    console.out ⇇ "§\n"(porta(10))
}
```

See also: [`→`](arrow.md), [`⇥`](exit-arrow.md), [`then`](then.md), [`throw`](throw.md), [`pass`](pass.md).

Fetch list: https://faberlang.dev/agents/index.md
