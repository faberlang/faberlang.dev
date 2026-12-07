+++
title = "Patterns & destructuring"
section = "grammar-patterns"
order = 8
translate_spans = false  # rule names are the Latin identity, not a spelling
sources = [
  "radix/grammar/EBNF.md",
  "radix/grammar/sources/grammar.jsonl",
  "radix/locale/en/pack.toml",
]
+++

A pattern is what a `match` arm accepts. It is not the `match` statement
itself — that lives with [statements](statements.html) — it is the shape
on the left of each `case`: a literal, a type, a binding, or a
destructured object or array.

`with` joins patterns across multi-subject `match a with b`; `or` offers
alternatives within a pattern. `let` / `mut` / `as` bind a name to what
matched, and `?` discards a payload slot. `rest` keeps leftover fields or
elements. The same atoms appear when a union-typed value is read back out
by member type.

```faber locale=en
import from "norma:console"

main {
    let i32 ∪ string signum ← 7

    match signum {
        case i32 let n { console.print("a number: §"(n)) }
        case string let s { console.print("a text: §"(s)) }
    }
}
```

Return to the [grammar overview](/en-US/reference/grammar.html).

## Terms {#terms}

These are the words you write in this part of the language. Each links to its
page. The second column names the grammar rule the word belongs to.

| Term | Grammar rule |
|---|---|
| `with` | `patterns` |
| [`or`](/en-US/corpus/or.html) | `pattern` |
| [`let`](/en-US/corpus/let.html), [`as`](/en-US/corpus/as.html), [`mut`](/en-US/corpus/mut.html) | `ut_pattern` |
| [`as`](/en-US/corpus/as.html) | `pattern_binding` |
| [`rest`](/en-US/corpus/rest.html), [`as`](/en-US/corpus/as.html) | `pattern_property` |
| [`rest`](/en-US/corpus/rest.html) | `array_pattern_element` |
## Formal grammar {#formal-grammar}

The rules for this part of the language are the parser's own definition of it.
They are written for models and tools, so this page does not repeat them; the
full list is at [every production](/agents/grammar/productions.md).
