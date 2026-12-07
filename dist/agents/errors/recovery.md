# Recovery

There are three ways to recover locally from a `⇥` call (failing to handle or
propagate one outside `main` is `E1137`):

- **`⊥ default`** — inline fallback on a single failable call or conversion (`divide(a, b) ⊥ 0`, `let int n ↤ raw ⊥ 0`). Do not confuse `⊥` (recoverable error fallback) with `coalesce` (optional `none` fallback).
- **`do` / `catch err`** — block boundary around one or more failable calls.
- **`trap { expr }`** — expression form returning `trapped<R, T>`, inspected with `match` over `case returned let value` and `case thrown let err`.

For unrecoverable bugs or broken invariants, use `assert <cond>` or `panic <msg>`.

```faber locale=en
import from "norma:console"

fn divide(int a, int b) → int ⇥ string {
    if b ≡ 0 {
        throw "division by zero"
    }
    return a / b
}

fn safe_divide(int a, int b) → int {
    do {
        return divide(a, b)
    }
    catch err {
        assert err.length() ≻ 0
        return 0
    }
}

fn inline_divide(int a, int b) → int {
    return divide(a, b) ⊥ 0
}

fn must_positive(int x) → int {
    if x ≼ 0 {
        panic "expected positive integer"
    }
    return x
}

main {
    console.print("§ § §"(safe_divide(7, 2), inline_divide(7, 0), must_positive(3)))
    let trapped<int, string> res ← trap { divide(7, 0) }
    match res {
        case returned let value {
            console.print("§"(value))
        }
        case thrown let err {
            console.print(err)
        }
    }
}
```

Parent: https://faberlang.dev/agents/errors.md
Next: https://faberlang.dev/agents/errors/guards.md
