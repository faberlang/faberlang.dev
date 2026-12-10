# Null

A value that may be missing has the type `T ∪ none`. The missing value is
`null`. Writing `T?` is refused (`E0428`).

- **`coalesce`** (or `⁇`) unwraps a `T ∪ none` with a default (`opt coalesce 42` or `opt ⁇ 42`).
- **`?`** performs optional member/index/call access (`maybe?name`, `xs?[0]`, `f?(x)`) and yields `none` when null (`E0539` for plain `.` on an optional; `?.` is retired with `E1888`).
- **`!`** asserts non-null (`maybe!name`, `xs![0]`, `f!(x)`) and traps if null (`!.` is retired with `E1888`).
- **`if x ≢ null`** narrows `x` to `T` inside the branch.

```faber locale=en
import from "norma:console"

class User {
    let string name
}

main {
    let i32 ∪ none missing ← null
    let i32 resolved ← missing coalesce 42
    let User ∪ none maybe ← User { name ← "Alice" }
    let string ∪ none label ← maybe?name
    let string forced ← maybe!name
    if label ≢ null {
        console.print("§ § §"(resolved, label, forced))
    }
}
```

Do not write `i32?` or `x ?? 42`.

Parent: https://faberlang.org/agents/types.md
Next: https://faberlang.org/agents/types/collections.md
