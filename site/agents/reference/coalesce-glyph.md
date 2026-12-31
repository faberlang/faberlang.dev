# ⁇

Provides a default when the left side holds `null`, written with the `⁇` glyph.

**Term** `⁇` · **Kind** `operator` · **Category** `logic` · **Also** `nullish coalescing glyph`, `optional coalescing`

## Syntax

```
<expression> ⁇ <expression>
```

## Model

`x ⁇ d` is the optional coalescing glyph: the eliminator of the optional
type $`T \cup \mathsf{none}`$ at the same tier as the word form
`x coalesce d` (la `x vel d`):
``` math
x \;\texttt{⁇}\; d \;=\;
  \begin{cases} d & x = \texttt{null} \\ x & \text{otherwise.}\end{cases}
```
The glyph is one scalar in every locale. It binds tighter than
`*`, so `n ⁇ 2 * 3` is $`(n\;\texttt{⁇}\;2) \cdot 3`$, it
chains to the left, and its right side may complete an interval constructor
(`a ⁇ 1 ‥ 5`). The error-channel default `⊥` binds tighter
(still inside the cast tier), so a failable call and an optional unwrap
compose left to right: `f() ⊥ e ⁇ n` is
$`(f()\;\texttt{⊥}\;e)\;\texttt{⁇}\;n`$ — error recovery first, then
optional unwrapping — while `a ⁇ f() ⊥ e` is
$`a\;\texttt{⁇}\;(f()\;\texttt{⊥}\;e)`$.

## Recommended Patterns

- Default an optional inline: `name ⁇ "ignotus"`.
- Fill every absent cell of a shaped aggregate: `tensor ⁇ each 0`.
- Keep `⊥` for a failing call and `⁇` for an absent
  value; the two compose left to right, not interchangeably.

## Common Mistakes

- **Writing `??` (`E1851`):** the glyph is the
  single scalar `⁇`, not two ASCII question marks.
- **Using `⁇` as a conversion default (`E0391`):**
  `s ↦ signed ⁇ 0` needs `⊥`: `s ↦ signed ⊥ 0`.
- **Coalescing a non-optional (`E0877`):**
  `1 ⁇ 2` has nothing to default; the left side must be
  `T ∪ none`.

## Grammar

```ebnf
vel_expr ::= unary_expr (('coalesce' | '⁇') 'each'? vel_rhs)*
vel_rhs ::= unary_expr vel_range_tail?
vel_range_tail ::= ('‥' | '…') unary_expr ('step' unary_expr)?
```

## Example

```fab
import from "norma:console"

fn probe(bool ok) → signed ∪ none ⇥ string {
    if ok then return 7

    throw "miss"
}

fn supplementum(signed valor) → signed {
    console.out ⇇ "§\n"("supplementum")
    return valor
}

main {
    let string ∪ none nomen ← null
    console.out ⇇ "§\n"(nomen ⁇ "ignotus")

    let string ∪ none adest ← "Marcus"
    console.out ⇇ "§\n"(adest ⁇ "ignotus")

    let signed ∪ none n ← 5
    console.out ⇇ "§\n"(n ⁇ 2 * 3)

    let string ∪ none item ← null
    console.out ⇇ "§\n"("prefix" + item ⁇ "")

    console.out ⇇ "§\n"((probe(true) ⊥ null) ⁇ 0)
    console.out ⇇ "§\n"((probe(false) ⊥ (-1)) ⁇ 0)

    let signed ∪ none vacuus ← null
    console.out ⇇ "§\n"(vacuus ⁇ (probe(true) ⊥ 0))

    console.out ⇇ "§\n"(n ⁇ supplementum(9))
    console.out ⇇ "§\n"(vacuus ⁇ supplementum(9))

    let range<signed> ∪ none maybe_range ← null
    console.out ⇇ "§\n"((maybe_range ⁇ 1 ‥ 5).length())

    let list<signed ∪ none> cellae ← [1, null, 3, null]
    let tensor<signed ∪ none, [2, 2]> tabula ← cellae ↦ tensor<signed ∪ none, [2, 2]>
    console.out ⇇ "§\n"((tabula ⁇ each 0).flatten())
}
```

See also: [`coalesce`](coalesce.md), [`⊥`](up-tack.md).

Fetch list: https://faberlang.org/agents/index.md
