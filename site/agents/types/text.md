# Text

`string` and `string[N]` hold UTF-8 text indexed by Unicode scalar value;
`ascii` and `ascii[N]` hold 7-bit ASCII text. The `[N]` forms have exactly N
scalar values and are immutable copy values. Scalar reads yield `string[1]` or
`ascii[1]` according to the source type: `x[i]` traps out of range, `x.get(i)`
returns the one-scalar type or `none`, and `x.at(i)` reports on `⇥`.

## Checked windows (`slice`), search (`find`), and `join`

`s.slice(a, b)` is the half-open window of characters `a` up to `b`. It is
failable (`⇥`): out-of-range bounds are reported, never clamped. Outside `main`,
supply `⊥`, `do` / `catch`, or an enclosing `⇥` channel. `s.find(needle)`
(or `s.find(needle, offset)`) returns `signed ∪ none`, and `list<string>.join(sep)`
concatenates pieces in linear time.

## Guillemets (`«…»`) and scalar classification

Write strings containing `"` or `'` with guillemets `«…»` — the same `string`
type, with template holes (`«hello, "§"»(name)`) and multi-line support, and no
quote escapes needed (escaping `\"` inside `"…"` warns `W0055`).

Each `string[1]` and `ascii[1]` provides zero-argument Unicode classification
methods: `.digit()`,
`.letter()`, `.space()`, `.upper()`, `.lower()`, `.control()`, and `.ascii()`.

```faber locale=en
import from "faber:console"

fn window(string s, signed lo, signed hi) → string {
    return s.slice(lo, hi) ⊥ "reported"
}

main {
    let string word ← "héllo"
    let string quoted ← «she said "hi"»
    let string[2] tag ← "A7"
    let string[1] first ← tag[0]
    let string[1] second ← tag[1]
    let list<string> parts ← ["one", "two", "three"]
    console.print("§ | § | §"(word.slice(1, 3), window(word, 2, 99), quoted))
    console.print("§ § § § §"(first.upper(), second.digit(), second.ascii(), quoted.find("hi"), parts.join(", ")))
}
```

Parent: https://faberlang.org/agents/types.md
