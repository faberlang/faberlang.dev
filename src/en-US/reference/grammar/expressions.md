+++
title = "Expressions & operators"
section = "grammar-expressions"
order = 7
translate_spans = false  # rule names are the Latin identity, not a spelling
sources = [
  "radix/grammar/EBNF.md",
  "radix/grammar/sources/grammar.jsonl",
  "radix/locale/en/pack.toml",
]
+++

An expression produces a value. This family is the operator stack:
assignment at the root, then `or` and `and`, then comparison and
arithmetic, then calls, members, and the literals — numbers, strings,
`true` / `false` / `null`, lists, tuples, and inline JSON.

`←` stores a value at run time. `and` / `or` / `not` are the boolean
words. `coalesce` is the nullish default: if the left side is `null`, the
value is the right side. A `"…"` literal with `§` holes is a template;
the parentheses after it supply the arguments, which is not a function
call.

```faber locale=en
fn greet(string nomen) → string {
    return "Salve, §!"(nomen)
}

main {
    let i32 a ← 7
    let i32 b ← 2
    print a / b
    print a ≽ b and b ≢ 0
    print greet("munde")
}
```

`coalesce` fills in a missing value:

```faber locale=en
main {
    let i32 ∪ none missing ← null
    let i32 n ← missing coalesce 0
    print n
}
```

Return to the [grammar overview](/en-US/reference/grammar.html).

## Terms {#terms}

These are the words you write in this part of the language. Each links to its
page. The second column names the grammar rule the word belongs to.

| Term | Grammar rule |
|---|---|
| [`exclusive`](/en-US/corpus/exclusive.html), [`step`](/en-US/corpus/step.html), [`inclusive`](/en-US/corpus/inclusive.html) | `implied_range` |
| [`step`](/en-US/corpus/step.html) | `unbounded_range` |
| [`or`](/en-US/corpus/or.html) | `aut_expr` |
| [`and`](/en-US/corpus/and.html) | `et_expr` |
| [`is`](/en-US/corpus/is.html), [`is`](/en-US/corpus/is.html), [`not`](/en-US/corpus/not.html) | `equality_tail` |
| [`exclusive`](/en-US/corpus/exclusive.html), [`step`](/en-US/corpus/step.html), [`inclusive`](/en-US/corpus/inclusive.html) | `range_tail` |
| [`coalesce`](/en-US/corpus/coalesce.html) | `vel_expr` |
| [`exclusive`](/en-US/corpus/exclusive.html), [`step`](/en-US/corpus/step.html), [`inclusive`](/en-US/corpus/inclusive.html) | `vel_range_tail` |
| [`not`](/en-US/corpus/not.html) | `unary_expr` |
| [`spread`](/en-US/corpus/spread.html) | `argument` |
| [`ref`](/en-US/corpus/ref.html), [`mut`](/en-US/corpus/mut.html) | `call_marker` |
| [`spread`](/en-US/corpus/spread.html) | `template_argument` |
| [`false`](/en-US/corpus/false.html), [`null`](/en-US/corpus/null.html), [`true`](/en-US/corpus/true.html) | `literal` |
| [`self`](/en-US/corpus/self.html) | `primary` |
| [`call`](/en-US/corpus/call.html) | `ad_expr` |
| [`tuple`](/en-US/corpus/tuple.html) | `iuncta_expr` |
| [`from`](/en-US/corpus/from.html) | `construction_source` |
| [`variant`](/en-US/corpus/variant.html) | `finge_expr` |
| [`comptime`](/en-US/corpus/comptime.html) | `praefixum_expr` |
| [`format`](/en-US/corpus/format.html) | `scriptum_expr` |
| [`read`](/en-US/corpus/read.html), [`line`](/en-US/corpus/line.html) | `lege_expr` |
| [`and`](/en-US/corpus/and.html), [`from`](/en-US/corpus/from.html) | `reducta_expr` |
| [`all`](/en-US/corpus/all.html), [`sum`](/en-US/corpus/sum.html) | `reducta_op` |
| [`exclusive`](/en-US/corpus/exclusive.html), [`step`](/en-US/corpus/step.html), [`inclusive`](/en-US/corpus/inclusive.html) | `implied_range_tight` |
| [`per`](/en-US/corpus/step.html) | `reducta_group` |
| [`and`](/en-US/corpus/and.html), [`if`](/en-US/corpus/if.html), [`let`](/en-US/corpus/let.html), [`mut`](/en-US/corpus/mut.html) | `reducta_body` |
| [`ref`](/en-US/corpus/ref.html), [`if`](/en-US/corpus/if.html), [`let`](/en-US/corpus/let.html), [`as`](/en-US/corpus/as.html), [`mut`](/en-US/corpus/mut.html) | `carried_reducta_expr` |
| [`from`](/en-US/corpus/from.html), [`exclusive`](/en-US/corpus/exclusive.html), [`inclusive`](/en-US/corpus/inclusive.html), [`let`](/en-US/corpus/let.html) | `scan_expr` |
| [`all`](/en-US/corpus/all.html), [`sum`](/en-US/corpus/sum.html) | `scan_op` |
| [`per`](/en-US/corpus/step.html) | `scan_group` |
| [`ref`](/en-US/corpus/ref.html), [`from`](/en-US/corpus/from.html) | `sort_expr` |
| [`let`](/en-US/corpus/let.html), [`mut`](/en-US/corpus/mut.html) | `sort_body` |
## Formal grammar {#formal-grammar}

The rules for this part of the language are the parser's own definition of it.
They are written for models and tools, so this page does not repeat them; the
full list is at [every production](/agents/grammar/productions.md).
