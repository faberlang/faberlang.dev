# Parameters

Each parameter is a type, then a name. The return type follows `→`.

```faber locale=en
import from "norma:console"

fn divide(int a, int b) → int ∪ none {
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

Parameter defaults use `coalesce` (or `⁇`, e.g. `int step coalesce 1`, or
`string ∪ none tag coalesce null` for an omittable nullable parameter;
`optional` is retired with `E1889`); `=` or `←` in a parameter list is `E0152`.
Use `?` as the name hole for an intentionally unused parameter
(`fn ignore(int ?) → void`).

Do not write:

- `a: int`
- `int?`
- `int x = 3`

A missing value is the type `int ∪ none`. The value itself is `null`.

Parent: https://faberlang.dev/agents/functions.md
Next: https://faberlang.dev/agents/functions/returns.md
