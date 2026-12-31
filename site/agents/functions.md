# Functions

A function names each parameter's type before the name, and names the return
type after `→`.

```faber locale=en
import from "faber:console"

fn divide(signed a, signed b) → signed ∪ none {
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
import from "faber:console"

main {
    let signed base ← 10
    let (signed) capture → signed add_base ← fn (signed x) capture → signed ∴ x + base
    let (signed) static → signed inc ← fn (signed x) static → signed ∴ x + 1
    console.print("§ §"(add_base(5), inc(5)))
}
```

## Generators, effects, and arenas

A `generator` yields a sequence of values; a `stream` is an asynchronous
generator, described on the async page. Calls to ordinary functions use
positional arguments in parameter order.

`pure` declares an effect contract: the body cannot perform host I/O or call
an impure callable. `arena` runs each call in a child arena and promotes its
exit value or error payload before resetting scratch storage. It can be
combined with `pure`, as below. Arena functions have restrictions: for
example, generic arena declarations and combinations with `async` or
`generator` are rejected.

```faber locale=en
import from "faber:console"

fn squares(signed n) generator → signed {
    for exclusive n let i {
        yield i * i
    }
}

fn total(signed n) pure arena → signed {
    mut list<signed> values ← []
    for exclusive n let i {
        values.append(i)
    }
    return values.length()
}

main {
    for from squares(3) let square {
        console.out ⇇ "§\n"(square)
    }
    console.out ⇇ "§\n"(total(3))
}
```

Detail pages:

- https://faberlang.org/agents/functions/parameters.md — a parameter is `signed a`, never `a: signed`, with `coalesce` defaults.
- https://faberlang.org/agents/functions/returns.md — `return` sends a value; `∴ expr` is the single-expression shorthand; `void` uses a bare `return`.
- https://faberlang.org/agents/functions/borrows.md — `ref`, `mut`, `own`, and `copy` sit before the parameter type, plus the three-kind borrow rules.
- https://faberlang.org/agents/functions/async.md — `async` before `→`, awaited from `main async` with `↢` or `await`.
- https://faberlang.org/agents/functions/entry.md — `main`, `main args`, `main exit`, `kernel`, and `#!` / `fsh` scripts.

Fetch list: https://faberlang.org/agents/index.md
