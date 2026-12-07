+++
title = "Types & contracts"
section = "grammar-types"
order = 5
translate_spans = false  # rule names are the Latin identity, not a spelling
sources = [
  "radix/grammar/EBNF.md",
  "radix/grammar/sources/grammar.jsonl",
  "radix/locale/en/pack.toml",
]
+++

A type is what a value is. Faber writes the type before the name, so you
read the kind of thing first. This page is the syntax of types and the
declarations that introduce new ones: `interface` is a contract of
methods, `type` is another name for an existing type, `enum` is a closed
set of named constants, `union` is a tagged choice with variants, and
`schema` describes relational columns.

Absence is a union, not a question mark. A missing integer is
`i32 ∪ none`; the missing value is `null`. There is no `i32?`. Widths are
bare markers (`i32`, `f32`, `b8`, `d64`, `cf32`) or parameterized forms
(`signed[W]`, `unsigned[W]`, `bits[W]`, `float[E, M]`, `decimal[W, S]`),
and bounded capacities use brackets (`string[N]`, `list<T, [N]>`).

Everyday types, type first:

```faber locale=en
import from "norma:console"

main {
    let string name ← "Marcus"
    let i32 age ← 30
    let bool flag ← true
    let list<i32> nums ← [1, 2, 3]
    let i32 ∪ none missing ← null
    console.print("§ (§) flag=§ nums=§ missing=§"(name, age, flag, nums, missing))
}
```

A `type` alias is a transparent name. It does not create a new kind of
value:

```faber locale=en
import from "norma:console"

type Signum = i32
type Nomina = list<string>

main {
    let Signum signum ← 42
    let Nomina sodales ← ["Gaius", "Lucius"]
    console.print("§ §"(signum, sodales))
}
```

Return to the [grammar overview](/en-US/reference/grammar.html).

## Terms {#terms}

These are the words you write in this part of the language. Each links to its
page. The second column names the grammar rule the word belongs to.

| Term | Grammar rule |
|---|---|
| [`interface`](/en-US/corpus/interface.html) | `implendum_decl` |
| [`const`](/en-US/corpus/const.html), [`size`](/en-US/corpus/generics.html) | `implendum_size_decl` |
| [`fn`](/en-US/corpus/fn.html) | `implendum_method_decl` |
| [`type`](/en-US/corpus/type.html) | `typus_decl` |
| [`enum`](/en-US/corpus/enum.html) | `ordo_decl` |
| [`union`](/en-US/corpus/union.html) | `discretio_decl` |
| [`schema`](/en-US/corpus/schema.html) | `schema_decl` |
| [`column`](/en-US/corpus/column.html) | `schema_column` |
| `copy`, [`ref`](/en-US/corpus/ref.html), `own`, [`mut`](/en-US/corpus/mut.html) | `union_hole_type` |
| `copy`, [`ref`](/en-US/corpus/ref.html), `own`, [`mut`](/en-US/corpus/mut.html) | `owned_type` |
| `unsigned`, `signed` | `param_int_type` |
| [`float`](/en-US/corpus/float.html) | `param_float_type` |
| `decimal` | `param_decimal_type` |
| [`bits`](/en-US/corpus/bits.html) | `param_bits_type` |
| [`record`](/en-US/corpus/record.html) | `ratio_type` |
| `wrapping` | `type_head` |
| [`size`](/en-US/corpus/generics.html) | `sized_range_argument` |
| [`size`](/en-US/corpus/generics.html) | `range_bound` |
| [`size`](/en-US/corpus/generics.html) | `spelled_lift` |
## Formal grammar {#formal-grammar}

The rules for this part of the language are the parser's own definition of it.
They are written for models and tools, so this page does not repeat them; the
full list is at [every production](/agents/grammar/productions.md).
