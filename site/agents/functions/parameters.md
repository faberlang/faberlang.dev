# Parameters

Each parameter is a type, then a name. The return type follows `→`.

```faber locale=en
import from "faber:console"

fn divide(signed a, signed b) → signed ∪ none {
    if b ≡ 0 then return null
    return a / b
}

fn greet(string name coalesce "world") → string {
    return "Hello, §!"(name)
}

main {
    console.print("§"(divide(7, 2)))
    console.print(greet())
}
```

Parameter defaults use `coalesce`, e.g. `signed step coalesce 1` or
`string ∪ none tag coalesce null` for an omittable nullable parameter. The
`⁇` expression operator is not accepted in this parameter position;
`optional` is retired with `E1889`; `=` or `←` in a parameter list is `E0152`.
Use `?` as the name hole for an intentionally unused parameter
(`fn ignore(signed ?) → void`).

Do not write:

- `a: signed`
- `signed?`
- `signed x = 3`

A missing value is the type `signed ∪ none`. The value itself is `null`.

Parent: https://faberlang.org/agents/functions.md
Next: https://faberlang.org/agents/functions/returns.md
