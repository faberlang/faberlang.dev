# Functions

A function names each parameter's type before the name, and names the return
type after `→`.

```faber locale=en
import from "norma:console"

fn divide(int a, int b) → int ∪ none {
    if b ≡ 0 then return null
    return a / b
}

main {
    console.print("§"(divide(7, 2)))
}
```

## Closures (`capture` and `static`)

Closures use `fn (...) → R` with optional `capture` (captures outer bindings)
or `static` (allocation-free, no captures) modifiers before `→`.
Parenthesized anonymous functions also accept block, statement, and expression
bodies. Value-returning statement bodies infer a return contract and cannot
fall through:

```faber locale=en
import from "norma:console"

main {
    let int base ← 10
    let (int) capture → int add_base ← fn (int x) capture → int ∴ x + base
    let (int) static → int inc ← fn (int x) static → int ∴ x + 1
    console.print("§ §"(add_base(5), inc(5)))
}
```

Detail pages:

- https://faberlang.dev/agents/functions/parameters.md — a parameter is `int a`, never `a: int`, with `optional` and `coalesce` defaults.
- https://faberlang.dev/agents/functions/returns.md — `return` sends a value; `∴ expr` is the single-expression shorthand; `void` uses a bare `return`.
- https://faberlang.dev/agents/functions/borrows.md — `ref`, `mut`, `own`, and `copy` sit before the parameter type, plus the three-kind borrow rules.
- https://faberlang.dev/agents/functions/async.md — `async` before `→`, awaited from `main async` with `↢` or `await`.
- https://faberlang.dev/agents/functions/entry.md — `main`, `main args`, `main exit`, `kernel`, and `#!` / `fsh` scripts.

Fetch list: https://faberlang.dev/agents/index.md
