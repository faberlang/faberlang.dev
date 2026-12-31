# is

Tests whether a value's runtime type is a given type.

**Term** `is` · **Kind** `keyword` · **Category** `logic`

## Syntax

```
<expression> ⊨ <type>
```

## Model

`x ⊨ T` reads “$`x`$ satisfies the type $`T`$”: it asks whether the
value held in $`x`$ inhabits $`T`$. A union `A ∪ B` is a tagged sum, a
coproduct, and each value carries the tag of the summand it was injected
through; the test reads that tag without extracting the payload. The right
operand is a type, never a value, so the relation is
``` math
\texttt{⊨}\; :\; \mathrm{Value} \times \mathrm{Type} \to \mathbb{B},
  \qquad \texttt{x ⊭ T} \;=\; \lnot\,(\texttt{x ⊨ T}).
```
The null test is the same relation at the unit type, `x ⊨ none`. The
relation sits in the equality tier of the grammar, so it joins with
`and` like any comparison. It is a glyph, not a word, because it is a
pure value operator: it never decides whether another operand runs. After
`if x ⊨ T { ... }` the name `x` is narrowed to `T` in
the branch, and after `if x ⊭ none` an optional is non-null.

The old words `is` (la `est`) and `not is` (la
`non est`) are retired in favour of `⊨` and `⊭`. A
`value` or `any` holding a list remembers only that it is a list:
element types are erased, so `xs ⊨ list<string>` is true of a boxed list
of integers too.

## Recommended Patterns

- Test for absence with `x ⊨ none` and for presence with
  `x ⊭ none`; the null value itself is `null`.
- Dispatch on a dynamic value with `if v ⊨ signed { ... }` and read
  the narrowed name inside the branch.
- Compare values with the equality family (`≡`, `≢`), as in
  `enabled ≡ true`, never with `⊨`.

## Common Mistakes

- **Writing the retired word (`E1886`):**
  `x is signed` and `x not is signed` are refused; the
  diagnostic names `⊨` and `⊭`.
- **Putting a value on the right (`E0420`):**
  `x ⊨ 3` tests types; use `x ≡ 3` for a value.
- **Putting a type on the right of an equality (`E0505`):**
  `x ≡ signed` is not a comparison, because a type name alone is not
  a value.
- **Expecting element types to be tested:** for a boxed list the
  test checks the list shape only.

## Grammar

```ebnf
equality_tail ::= ('≡' | '≢' | '≅' | '≇' | '≈' | '≉') comparison | ('⊨' | '⊭') type_annotation
```

## Example

```fab
import from "norma:console"

fn explora(signed ∪ none x) → string {
    if x ⊨ none then return "nihil est"

    return "aliud est"
}

fn explora_bivalens(bool x) → string {
    if x ≡ true then return "verum est"

    if x ≡ false then return "falsum est"

    return "aliud est"
}

main {
    let signed ∪ none forsitan ← null
    let _ nihil_est ← forsitan ⊨ none
    console.out ⇇ "§\n"(nihil_est)

    let _ enabled ← true
    let _ verum_est ← enabled ≡ true
    console.out ⇇ "§\n"(verum_est)

    let _ disabled ← false
    let _ falsum_est ← disabled ≡ false
    console.out ⇇ "§\n"(falsum_est)

    let string ∪ none nomen ← null
    let _ defectum_debet ← nomen ⊨ none and enabled ≡ true
    console.out ⇇ "§\n"(defectum_debet)

    let _ utraque_nihil ← forsitan ⊨ none and nomen ⊨ none
    console.out ⇇ "§\n"(utraque_nihil)

    console.out ⇇ "§\n"(explora(null))
    console.out ⇇ "§\n"(explora_bivalens(true))
    console.out ⇇ "§\n"(explora(42))

    let value name ↤ "faber"
    let value quantitas ↤ 42
    let value notae ↤ ["a", "b"]
    let value active ↤ true
    let value proportio ↤ 1.5
    assert name ⊨ string
    assert quantitas ⊨ signed
    assert notae ⊨ list<value>
    assert active ⊨ bool
    assert proportio ⊨ float
    assert quantitas ⊭ string
    assert name ⊭ signed
}
```

See also: [`⊭`](not-satisfies.md), [`≡`](eq-eq.md).

Fetch list: https://faberlang.org/agents/index.md
