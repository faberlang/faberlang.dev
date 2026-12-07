# Errors

`→` is the success channel. `⇥` is the recoverable error channel. Outside
`main`, calling a `⇥` function requires a local `do` / `catch` block, an inline
`⊥ default` fallback, or an enclosing `⇥ E` channel (`E1137`).

```faber locale=en
import from "norma:console"

fn divide(int a, int b) → int ⇥ string {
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
    let int fallback ← divide(7, 0) ⊥ -1
    console.print("§"(fallback))
}
```

The type after `⇥` is the payload. The value on the channel is the
compiler-owned carrier `error<T>` with one field, `payload`; `catch` binds the
payload directly, so ordinary code never names the carrier.

For unrecoverable invariant violations (bugs rather than recoverable failures),
use `assert <cond>` or `panic <message>`, which abort execution immediately.

Detail pages:

- https://faberlang.dev/agents/errors/failable.md — `throw` sends a value on `⇥`.
- https://faberlang.dev/agents/errors/recovery.md — `do` / `catch`, inline `⊥`, `trap { }`, `panic`, and `assert`.
- https://faberlang.dev/agents/errors/guards.md — `require` throws when the condition fails; `reject` throws when it holds.

Fetch list: https://faberlang.dev/agents/index.md

## Reader diagnostics

Keyword suggestions stay within one edit of the written spelling and exclude
retired words. A null type spelling in value position suggests the localized
null value (`nul` in an English package is `W0001`: use `null` if you meant
that keyword). Conflicting mutable declaration introducers are identified as
written (`let mut mut` is `E1858`). Annotation payloads and availability
targets and reasons reject foreign boolean and null words; localized CLI
modifiers and lane annotations are checked in their owning slots. The
deprecated `output` keyword warns with a localized explicit console sink
replacement. Unbraced selective imports receive localized guidance, and `||`
in expression position is recovered as the localized logical disjunction
without changing empty byte literals.
