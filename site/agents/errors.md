# Errors

`→` is the success channel. `⇥` is the recoverable error channel. Outside
`main`, calling a `⇥` function requires a local `do` / `catch` block, an inline
`⊥ default` fallback, or an enclosing `⇥ E` channel (`E1137`).

```faber locale=en
import from "faber:console"

fn divide(signed a, signed b) → signed ⇥ string {
    if b ≡ 0 {
        throw "division by zero"
    }
    return a / b
}

main {
    mut string result ← ""
    do {
        result ← "§"(divide(7, 2))
    }
    catch err {
        result ← err
    }
    console.print(result)
    let signed fallback ← divide(7, 0) ⊥ -1
    console.print("§"(fallback))
}
```

The type after `⇥` is the payload. The value on the channel is the
compiler-owned carrier `error<T>` with one field, `payload`; `catch` binds the
payload directly, so ordinary code never names the carrier.

For unrecoverable invariant violations (bugs rather than recoverable failures),
use `assert <cond>` or `panic <message>`, which abort execution immediately.

Detail pages:

- https://faberlang.org/agents/errors/failable.md — `throw` sends a value on `⇥`.
- https://faberlang.org/agents/errors/recovery.md — `do` / `catch`, inline `⊥`, `trap { }`, `panic`, and `assert`.
- https://faberlang.org/agents/errors/guards.md — `require` throws when the condition fails; `reject` throws when it holds.

Fetch list: https://faberlang.org/agents/index.md
