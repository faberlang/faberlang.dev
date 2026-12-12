# Text

`string` and `string[N]` hold UTF-8 text indexed by Unicode scalar value;
`ascii` and `ascii[N]` hold 7-bit ASCII text. Across all four types, scalar
reads yield `char` (`x[i]` traps out of range, `x.get(i)` returns
`char ∪ none`, `x.at(i)` reports on `⇥`).

## Checked windows (`slice`), search (`find`), and `join`

`s.slice(a, b)` is the half-open window of characters `a` up to `b`. It is
failable (`⇥`): out-of-range bounds are reported, never clamped. Outside `main`,
supply `⊥`, `do` / `catch`, or an enclosing `⇥` channel. `s.find(needle)`
(or `s.find(needle, offset)`) returns `int ∪ none`, and `list<string>.join(sep)`
concatenates pieces in linear time.

## Guillemets (`«…»`) and `char` classification

Write strings containing `"` or `'` with guillemets `«…»` — the same `string`
type, with template holes (`«hello, "§"»(name)`) and multi-line support. Inside
`«…»`, backslashes are literal text (no escape decoding applies), guillemets
nest by balanced depth (`«she said «he said»»`; unbalanced openers report
`E0067`), `↵` (U+21B5) expands to LF in both `"…"` and `«…»`, and a `«`
immediately followed by a line break starts a dedented block whose interior
lines strip the closing line's indent. Escaping `\"` inside `"…"` warns
`W0055`.

Every `char` provides zero-argument Unicode classification methods: `.digit()`,
`.letter()`, `.space()`, `.upper()`, `.lower()`, `.control()`, and `.ascii()`.

```faber locale=en
import from "norma:console"

fn window(string s, int lo, int hi) → string {
    return s.slice(lo, hi) ⊥ "reported"
}

main {
    let string word ← "héllo"
    let string quoted ← «she said "hi"»
    let string[8] tag ← "A7"
    let char first ← tag[0]
    let char second ← tag[1]
    let list<string> parts ← ["one", "two", "three"]
    console.print("§ | § | §"(word.slice(1, 3), window(word, 2, 99), quoted))
    console.print("§ § § § §"(first.upper(), second.digit(), second.ascii(), quoted.find("hi"), parts.join(", ")))
}
```

Parent: https://faberlang.org/agents/types.md
