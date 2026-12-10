# panic

Raises a fatal error or panic.

**Term** `panic` · **Kind** `keyword` · **Category** `error`

## Syntax

```
panic <expression>
```

## Model

`panic` is outside the two-channel model of a failable function. Where
`throw` delivers a value t ∈ T to a handler, `panic` has no
normal result and no error value: it aborts the program, so no caller or
`catch` observes it. It states that an invariant has been broken, a
case the program is not written to survive.

## Recommended Patterns

  - Panic on violated invariants and impossible states, such as a
        divisor that an earlier check should have excluded.
  - Use `assert` for a checked condition and `panic` when
        the message has to name the situation.
  - Choose `⇥ E` with `throw` for anything a caller could
        reasonably recover from.

## Common Mistakes

  - **Using `panic` for recoverable failure:** input errors
        belong on the `⇥` channel, where callers can handle them.
  - **Expecting `catch` to intercept it:** a
        `do` / `catch` does not catch a panic; the program
        aborts.
  - **Using the Latin spelling in an English file
        (`E0411`):** an English file writes `panic`; `mori`
        is not declared on its reader surface.

## Grammar

```ebnf
iace_expr ::= ('throw' | 'panic') expression
```

## Example

```fab
import from "norma:console"

fn divide(int a, int b) → float {
    if b ≡ 0 {
        panic "divisio per nihilum"
    }

    return (a ↦ float) / (b ↦ float)
}

fn accipe(list<int> numeri, int index) → int {
    if index ≺ 0 or index ≽ numeri.length() {
        panic "index extra fines"
    }

    return numeri[index]
}

main {
    let float value ← divide(10, 2)
    console.out ⇇ "§\n"("valor: §"(value))

    let list<int> nums ← [1, 2, 3]
    let int lectum ← accipe(nums, 1)
    console.out ⇇ "§\n"("valor: §"(lectum))
}
```

See also: [`throw`](throw.md), [`then`](then.md).

Fetch list: https://faberlang.org/agents/index.md
