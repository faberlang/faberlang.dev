# eligible

Eligible blocks retain regular do control flow while marking active placement permission.

**Term** `eligible` · **Kind** `keyword` · **Category** `kernel`

## Syntax

```
do eligible <block> catch <name> <block>
```

## Model

`do eligible { ... }` (Latin `fac idonea`) is a scope marker.
For the execution of its body the compiler is permitted to place calls to ordinary functions that it has
proved device-eligible; outside the block that permission is absent. A function
proved eligible runs on a device only when the selected mode and the active
scope both permit it, and the permission is a fact about execution, not about
where a function is written.

Everything else is an ordinary `do`. Control flow is unchanged: a
`throw` reaches the `catch` handler at the usual time,
`return` and `continue` leave the block as in any `do`,
and the host output is what plain host code computes. This exemplum shows that
host and control surface; it does not demonstrate GPU placement. The word
`eligible` is contextual, so the example can also use it as a variable
name.

## Recommended Patterns

  - Wrap only the calls that may move to a device:
        `do eligible { scale(src, mut dst) }`.
  - Add `catch err { ... }` exactly as for `do`; fault
        timing is the regular `do` timing.
  - Nest blocks to combine scopes, or add a discipline word such as
        `pure`; `do eligible pure` is accepted.

## Common Mistakes

  - **Stacking runtime modifiers (`E0363`):**
        `do eligible all { ... }` and `do eligible eligible`
        are refused; one runtime word per `do`, so compose with nested
        blocks.
  - **Expecting placement to be forced:** the block grants
        permission only; it does not make a function run on a GPU.
  - **Expecting different error timing:** a `catch` on
        `do eligible` behaves as on any `do`.

## Grammar

```ebnf
fac_modifier ::= 'all' | 'batch' | 'device' | 'eligible' | 'pure' | 'readonly' | 'static'
fac_stmt ::= 'do' fac_modifier* block_stmt cape_clause? ('while' expression)?
```

## Example

```fab
import from "norma:console"

main {
    let int eligible ← 7

    do eligible {
        console.out ⇇ "§\n"(eligible)
    }

    do eligible {
        throw "stop"
        console.out ⇇ "§\n"("unreachable")
    }
    catch err {
        console.out ⇇ "§\n"("caught")
    }

    let (int) → int f ← fn (int x) → int {
        do eligible {
            return x + 1
        }
    }
    console.out ⇇ "§\n"(f(4))
    mut int i ← 0

    mut bool first ← true

    for ∞ while first or i ≺ 3 {
        first ← false

        do eligible {
            i ↑

            if i ≺ 3 {
                continue
            }

            console.out ⇇ "§\n"(i)
        }
    }
}
```

See also: [`do`](do.md), [`catch`](catch.md), [`all`](all.md), [`device`](device.md).

Fetch list: https://faberlang.dev/agents/index.md
