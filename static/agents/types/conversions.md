# Conversions

Use **`↤` (convert-assign)** whenever the destination binding or place already
fixes the target type, instead of repeating the type with `← expr ↦ T`. `via`
and `⊥` follow `↤` directly. Keep **`↦`** where no typed destination exists
(an expression, a call argument, or `let _`).

Crossing integer, decimal, and float families always requires an explicit
conversion (`E0900` otherwise). A float or decimal becomes an integer only when
it names a rounding policy: `via floor`, `via ceil`, `via trunc`, or
`via half_even` (ties to even, so `2.5` becomes `2`).

```faber locale=en
import from "norma:console"

main {
    let f64 ratio ← 2.5
    let int down ↤ ratio via floor
    let int up ↤ ratio via ceil
    let int even ↤ ratio via half_even
    let f64 back ↤ down
    let _ inline_cast ← down ↦ f64
    console.print("§ § § § §"(down, up, even, back, inline_cast))
}
```

Converting a float or decimal to an integer without `via` is `E1367`:

```faber locale=en outcome=rejects
import from "norma:console"

main {
    let f64 ratio ← 2.5
    let int n ↤ ratio
    console.print("§"(n))
}
```

Parsing text to a `bool` accepts only the active code locale's words (`"true"`
and `"false"` in English); any other text fails on `⇥`, so supply a `⊥`
fallback:

```faber locale=en
import from "norma:console"

main {
    let bool a ↤ "true" ⊥ false
    let bool b ↤ "yes" ⊥ false
    console.print("§ §"(a, b))
}
```

This prints `true false`.

Parent: https://faberlang.dev/agents/types.md
Next: https://faberlang.dev/agents/types/text.md
