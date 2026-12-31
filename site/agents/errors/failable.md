# Failable

`throw` sends a value on the `⇥` channel. The channel's type is the type of
that value. A failable `async<T ⇥ E>` carries the error until it is awaited
and handled. Pending failable promises must be handled before overwrite or
callable exit; branches, loops, handlers, and short-circuit paths are tracked,
and closures have independent obligations.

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
}
```

Parent: https://faberlang.org/agents/errors.md
Next: https://faberlang.org/agents/errors/recovery.md
