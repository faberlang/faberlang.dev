+++
title = "Declarations & bindings"
section = "grammar-declarations"
order = 3
translate_spans = false  # rule names are the Latin identity, not a spelling
sources = [
  "radix/grammar/EBNF.md",
  "radix/grammar/sources/grammar.jsonl",
  "radix/locale/en/pack.toml",
]
+++

A declaration introduces a name the rest of the file can use. Four binding
words say how a name is bound: `let` is a fixed name, `mut` is re-pointable
and writable, `ref` is a read-only reference/view on containers or classes,
and `const T X = e` is a compile-time fact. Every declaration writes its
type slot (`_` infers the type; `?` discards the name). Functions, `kernel`
entries, closures, and classes are declarations too — they name a callable
or a type, and the fields and methods it holds.

The type always comes before the name: `i32 count`, never `count: i32`.
`←` stores a value at run time (and `↤` converts into a typed slot). `=`
states compile-time facts (constants, type aliases, enum values, annotations).
Generic parameters (`<T, size N, via P>`), `implements` bounds, and callable
modifiers (`async`, `generator`, `pure`, `static`, `capture`) belong here
because they are part of how the name is declared.

A function and two bindings:

```faber locale=en
import from "norma:console"

fn divide(i32 a, i32 b) → i32 ∪ none {
    if b ≡ 0 then return null
    return a / b
}

main {
    let i32 seven ← 7
    mut i32 n ← 3
    n ← n + 1
    console.print("§"(divide(seven, n)))
}
```

A class names its fields the same way. Methods are functions on the class;
`self` is the instance:

```faber locale=en
import from "norma:console"

class Span {
    let f64 low
    let f64 high

    fn contains(f64 x) → bool {
        return self.low ≼ x and x ≼ self.high
    }
}

main {
    let Span bytes ← Span { low ← 0.0, high ← 255.0 }
    console.print("§"(bytes.contains(128.0)))
}
```

Return to the [grammar overview](/en-US/reference/grammar.html).

## Terms {#terms}

These are the words you write in this part of the language. Each links to its
page. The second column names the grammar rule the word belongs to.

| Term | Grammar rule |
|---|---|
| [`embed`](/en-US/corpus/embed.html) | `insere_expr` |
| [`const`](/en-US/corpus/const.html), [`size`](/en-US/corpus/generics.html) | `fixum_decl` |
| [`mut`](/en-US/corpus/mut.html) | `varia_decl` |
| [`size`](/en-US/corpus/generics.html), [`let`](/en-US/corpus/let.html) | `sit_decl` |
| [`ref`](/en-US/corpus/ref.html) | `ref_decl` |
| [`let`](/en-US/corpus/let.html), [`mut`](/en-US/corpus/mut.html) | `array_destruct` |
| [`let`](/en-US/corpus/let.html), [`mut`](/en-US/corpus/mut.html) | `object_destruct` |
| [`fn`](/en-US/corpus/fn.html) | `functio_decl` |
| `kernel` | `kernel_decl` |
| `unsafe`, `relaxed` | `kernel_mode` |
| [`float`](/en-US/corpus/float.html) | `float_param` |
| `decimal` | `decimal_param` |
| `signed` | `signed_param` |
| `unsigned` | `unsigned_param` |
| [`bits`](/en-US/corpus/bits.html) | `bits_param` |
| `word` | `word_param` |
| `page` | `page_param` |
| [`size`](/en-US/corpus/generics.html) | `size_param` |
| `via` | `policy_param` |
| [`implements`](/en-US/corpus/implements.html) | `generic_bound` |
| `via` | `policy_arg` |
| `axis`, [`rest`](/en-US/corpus/rest.html), [`optional`](/en-US/corpus/optional.html), [`as`](/en-US/corpus/as.html), [`coalesce`](/en-US/corpus/coalesce.html) | `parameter` |
| [`args`](/en-US/corpus/args.html), [`errors`](/en-US/corpus/errors.html), [`exit`](/en-US/corpus/exit.html), [`static`](/en-US/corpus/static.html), [`throws`](/en-US/corpus/throws.html), [`readonly`](/en-US/corpus/readonly.html), [`options`](/en-US/corpus/options.html), [`pure`](/en-US/corpus/pure.html) | `func_modifier` |
| [`capture`](/en-US/corpus/capture.html), [`static`](/en-US/corpus/static.html), [`readonly`](/en-US/corpus/readonly.html), [`pure`](/en-US/corpus/pure.html) | `callable_purity` |
| [`async`](/en-US/corpus/async.html), [`generator`](/en-US/corpus/generator.html) | `callable_posture` |
| [`then`](/en-US/corpus/then.html) | `ergo_joint` |
| [`do`](/en-US/corpus/do.html) | `fac_block` |
| [`lambda`](/en-US/corpus/lambda.html) | `clausura_legacy_expr` |
| [`class`](/en-US/corpus/class.html), [`implements`](/en-US/corpus/implements.html) | `genus_decl` |
| [`fn`](/en-US/corpus/fn.html) | `nondum_method_decl` |
| [`const`](/en-US/corpus/const.html), [`size`](/en-US/corpus/generics.html), [`let`](/en-US/corpus/let.html), [`optional`](/en-US/corpus/optional.html), [`mut`](/en-US/corpus/mut.html) | `genus_field_decl` |
| [`const`](/en-US/corpus/const.html) | `genus_const_decl` |
| [`let`](/en-US/corpus/let.html), [`optional`](/en-US/corpus/optional.html), [`mut`](/en-US/corpus/mut.html) | `field_decl` |
| [`fn`](/en-US/corpus/fn.html) | `functio_method_decl` |
## Formal grammar {#formal-grammar}

The rules for this part of the language are the parser's own definition of it.
They are written for models and tools, so this page does not repeat them; the
full list is at [every production](/agents/grammar/productions.md).
