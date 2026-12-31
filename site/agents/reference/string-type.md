# string (type)

Primitive string/text type.

**Term** `string (type)` · **Kind** `keyword` · **Category** `type` · **Also** `string`

## Syntax

```
string
```

## Model

Over $`\Sigma^{*}`$ the transformations are total functions except slicing.
`uppercase()` and `lowercase()` apply Unicode case mapping, `trim()` removes leading and trailing whitespace,
`replace(a, b)` rewrites every occurrence of `a`, and
`split(sep)` cuts at each separator into a `list<string>` that
`join(sep)` puts back together. `slice(lo, hi)` is partial: it
yields the half-open window $`[lo, hi)`$ of scalars and is defined only for
$`0 \le lo \le hi \le |s|`$. Outside `main` the checker therefore treats it
as failable unless a guard proves the bounds. These are string methods, and no
other type has them.

## Recommended Patterns

- Chain transformations on one value:
  `s.trim().uppercase()`.
- Let inference carry the intermediate types with `let _`.
- Guard or default a slice: `if s.length() ≽ 4 { ... }` or
  `s.slice(1, 4) ⊥ ""`.

## Common Mistakes

- **Using method names from other languages (`E0547`):**
  `toUpperCase`, `substring` and `trimmed` do not
  exist.
- **Calling a text method on a non-string (`E0547`):**
  `n.uppercase()` on a `signed`.
- **Slicing without a proof (`E1137`):** in a function,
  `s.slice(1, 4)` needs a guard, a `⊥` default or a
  `⇥` channel. In `main` an out-of-range slice is a run-time
  error instead.
- **Storing a split as a scalar (`E0877`):**
  `let signed n ← s.split(" ")` gives a list, not a number.

## Grammar

```ebnf
base_type ::= hole_type | function_type | param_int_type | param_float_type | param_decimal_type | param_bits_type | bounded_text_type | width_type_sugar | ratio_type | punctum_type | 'size' | 'stream' '<' type_annotation alternate_exit_clause? '>' | failable_promissum_type | qualified_type type_arguments?
```

## Example

```fab
import from "norma:console"

main {
    let _ nuntius ← " Ave Roma "
    let _ secta ← nuntius.slice(1, 4)
    let _ magna ← nuntius.uppercase()
    let _ parva ← nuntius.lowercase()
    let _ rasa ← nuntius.trim()
    let _ partes ← rasa.split(" ")
    let _ mutata ← rasa.replace("Roma", "Munde")
    console.out ⇇ "§ § §\n"(secta, magna, parva)
    console.out ⇇ "§ § §\n"(rasa, partes, mutata)
}
```

See also: [`string`](string.md), [`format`](format.md), [`↦`](conversion.md).

Fetch list: https://faberlang.org/agents/index.md
