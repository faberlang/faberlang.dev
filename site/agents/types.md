# Types

The type comes before the name.

```faber locale=en
import from "faber:console"

main {
    let string name ← "Alice"
    let i32 age ← 30
    let bool flag ← true
    console.print("§ (§): §"(name, age, flag))
}
```

Do not write `name: string`.

Detail pages:

- https://faberlang.org/agents/types/widths.md — `signed[W]`/`unsigned[W]`/`bits[W]` up to 65535, `float[S, E, M]`, `decimal[W, S]`, `complex<T>`, `NaN`, and ranged policy cells.
- https://faberlang.org/agents/types/null.md — `T ∪ none`, `null`, `coalesce` (`⁇`), `?`, and `!`.
- https://faberlang.org/agents/types/collections.md — `list<T>`, bracket capacities `[N]`/`[lo … hi]`, `E1666` acquisition markers, search/selection methods, `⇇`, records, sets, and ranges.
- https://faberlang.org/agents/types/conversions.md — `↦` conversions, `↤` convert-assign, `via` rounding, and `⊥` fallbacks.
- https://faberlang.org/agents/types/text.md — `s.slice(a, b)`, `«…»` guillemets, single-scalar text classification, `find`, and `join`.

Fetch list: https://faberlang.org/agents/index.md
