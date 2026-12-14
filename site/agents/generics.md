# Generics

A function or type declares generic parameters in `<…>`. Beyond plain type
parameters (`<T>`), Faber supports:

- **`<size N>`** — static dimension or capacity parameters (explicit call arguments carry `size`, e.g. `sum_tensor<size 3>(t)`).
- **`<via P ∈ [a, b]>`** — compile-time policy-word parameters (e.g. sort direction `asc` / `desc`).
- **Numeric-family parameters** — `<float F>`, `<signed S>`, `<unsigned U>`, `<bits B>`, `<decimal D>`, `<word W>`, and `<page P>`, which restrict the type argument to concrete widths of that family (a lone bare family keyword without a distinct parameter identifier warns `W0068`).

```faber locale=en
import from "norma:console"

fn identity<T>(T value) → T {
    return value
}

fn sum_tensor<size N>(tensor<f32, [N]> xs) → f32 {
    return reduce via sum from xs
}

fn clamp_float<float F>(F x, F lo, F hi) → F {
    return (x ⊔ lo) ⊓ hi
}

fn pass_signed<signed S>(S x) → S {
    return x
}

fn pass_unsigned<unsigned U>(U x) → U {
    return x
}

fn flip_bits<bits B>(B x) → B {
    return ¬x
}

fn pass_decimal<decimal D>(D x) → D {
    return x
}

fn sort_with<via Dir ∈ [asc, desc]>(list<int> xs) → list<int> {
    return xs.sorted<via Dir>()
}

main {
    let int seven ← identity<int>(7)
    let tensor<f32, [3]> t ↤ [1.0, 2.0, 3.0]
    let f32 total ← sum_tensor<size 3>(t)
    let f32 clamped ← clamp_float<f32>(5.0, 0.0, 3.0)
    let i32 s ← pass_signed<i32>(-4)
    let u16 u ← pass_unsigned<u16>(12)
    let b8 flipped ← flip_bits<b8>(0x0F)
    let decimal[32, 2] price ← pass_decimal<decimal[32, 2]>(19.95)
    let list<int> desc ← sort_with<via desc>([1, 3, 2])
    console.print("§ § § § § § § §"(seven, total, clamped, s, u, flipped, price, desc))
}
```

Fetch list: https://faberlang.org/agents/index.md
