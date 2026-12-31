# Returns

`return` leaves the function. A function whose return type is `void` uses a
bare `return`. Single-expression functions can use `∴ expr`, and single-statement
branches can use `then`.

```faber locale=en
import from "faber:console"

fn clamp_double(signed x) → signed {
    if x ≺ 0 then return 0
    return x * 2
}

fn square(signed x) → signed ∴ x * x

fn noop() → void {
    return
}

main {
    console.print("§ §"(clamp_double(3), square(4)))
    noop()
}
```

`≺` is less-than. The type after `→` is the type of every `return`.

Parent: https://faberlang.org/agents/functions.md
Next: https://faberlang.org/agents/functions/borrows.md
