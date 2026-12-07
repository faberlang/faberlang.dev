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

`←` stores a value at run time, `↤` converts into a typed destination, and
`⇇` writes in place into tensor storage or a `Sink<T>`. `and` / `or` / `not`
are the boolean words, and `c ✓ a ✗ b` is the value conditional. `coalesce`
is the nullish default: if the left side is `null`, the value is the right
side. A `"…"` (or `«…»`) literal with `§` holes is a template; the
parentheses after it supply the arguments, which is not a function call.

```faber locale=en
import from "norma:console"

fn greet(string nomen) → string {
    return "Salve, §!"(nomen)
}

main {
    let i32 a ← 7
    let i32 b ← 2
    console.print("§"(a / b))
    console.print("§"(a ≽ b and b ≢ 0))
    console.print(greet("munde"))
}
```

`coalesce` fills in a missing value:

```faber locale=en
import from "norma:console"

main {
    let i32 ∪ none missing ← null
    let i32 n ← missing coalesce 0
    console.print("§"(n))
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
| [`await`](/en-US/corpus/await.html) | `await_rhs` |
| `copy`, `own` | `value_marker` |
| `copy` | `assignment` |
| [`or`](/en-US/corpus/or.html) | `aut_expr` |
| [`and`](/en-US/corpus/and.html) | `et_expr` |
| [`is`](/en-US/corpus/is.html), [`not`](/en-US/corpus/not.html) | `equality_tail` |
| [`step`](/en-US/corpus/step.html) | `range_tail` |
| `each`, [`coalesce`](/en-US/corpus/coalesce.html) | `vel_expr` |
| [`step`](/en-US/corpus/step.html) | `vel_range_tail` |
| [`not`](/en-US/corpus/not.html) | `unary_expr` |
| `via` | `via_clause` |
| `axis`, [`spread`](/en-US/corpus/spread.html) | `argument` |
| `copy`, [`ref`](/en-US/corpus/ref.html), `own`, [`mut`](/en-US/corpus/mut.html) | `call_marker` |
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
| [`and`](/en-US/corpus/and.html), [`from`](/en-US/corpus/from.html), [`map`](/en-US/corpus/map.html), [`let`](/en-US/corpus/let.html) | `mapa_expr` |
| `reduce`, `via` | `reducta_head` |
| `with`, [`from`](/en-US/corpus/from.html) | `reducta_expr` |
| `argmax`, `argmin`, `product`, `max`, `min`, `count`, [`all`](/en-US/corpus/all.html), `first`, `any`, [`sum`](/en-US/corpus/sum.html) | `reducta_op` |
| [`exclusive`](/en-US/corpus/exclusive.html), [`step`](/en-US/corpus/step.html), [`inclusive`](/en-US/corpus/inclusive.html) | `implied_range_tight` |
| `per` | `reducta_group` |
| `with`, [`if`](/en-US/corpus/if.html), [`let`](/en-US/corpus/let.html), [`mut`](/en-US/corpus/mut.html) | `reducta_body` |
| [`ref`](/en-US/corpus/ref.html), `carry`, `reduce`, [`if`](/en-US/corpus/if.html), [`let`](/en-US/corpus/let.html), [`as`](/en-US/corpus/as.html), [`mut`](/en-US/corpus/mut.html) | `carried_reducta_expr` |
| [`from`](/en-US/corpus/from.html), `scan`, [`exclusive`](/en-US/corpus/exclusive.html), [`inclusive`](/en-US/corpus/inclusive.html), `total`, [`let`](/en-US/corpus/let.html), `via` | `scan_expr` |
| `argmax`, `argmin`, `product`, `max`, `min`, `count`, [`all`](/en-US/corpus/all.html), `first`, `any`, [`sum`](/en-US/corpus/sum.html) | `scan_op` |
| `per` | `scan_group` |
| `asc`, `desc`, `order` | `scan_order_clause` |
| [`ref`](/en-US/corpus/ref.html), [`from`](/en-US/corpus/from.html), `sort`, `via` | `sort_expr` |
| `asc`, `desc` | `sort_direction` |
| [`let`](/en-US/corpus/let.html), [`mut`](/en-US/corpus/mut.html) | `sort_body` |
| `thread` | `filum_clause` |
| `trap` | `capta_expr` |
## Formal grammar {#formal-grammar}

The rules for this part of the language are the parser's own definition of it.
They are written for models and tools, so this page does not repeat them; the
full list is at [every production](/agents/grammar/productions.md).
