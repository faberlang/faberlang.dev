# ≡

Equality and ordering comparisons returning `bool`.

**Term** `≡` · **Kind** `operator` · **Category** `comparison` · **Also** `eq`

## Syntax

```
<expression> ≡ <expression> | <expression> ≢ <expression> | <expression> ≼ <expression> | <expression> ≽ <expression>
```

## Model

`≡` is equality, an equivalence relation on one type: reflexive,
symmetric and transitive. It requires identical types, so `1 ≡ 1.0`
is refused; numbers of different types are compared with `≅`. Integer
values compare exactly across widths and signedness (an `i64` -1 is
not equal to the `u64` maximum). `≢` is its negation.

`≺ ≻ ≼ ≽` are the strict and inclusive orders on an ordered type. They
sit one tier above equality, so `a ≺ b ≡ c` reads as
(a < b) = c. Orders are not chained: an interval is two comparisons joined
by `and`. With IEEE floats every order comparison against `NaN`
is false and `NaN ≢ NaN` is true.

## Recommended Patterns

  - Write an interval as `0 ≺ x and x ≺ 10`, or as
        `x ∈ 0 ‥ 10`.
  - Compare values of the same type with `≡`; cross the type
        boundary on purpose with `≅`, or convert with `↦`.
  - Test for the null value with `x ≡ null` and for a type with
        `x ⊨ T`.

## Common Mistakes

  - **Writing `==`, `!=`, `<`, `>`,
        `<=` or `>=` (`E0381`):** comparison is spelled
        `≡ ≢ ≺ ≻ ≼ ≽`.
  - **Chaining orders (`E1208`):**
        `0 ≺ x ≺ 10` compares a Boolean with a number.
  - **Comparing different types (`E0872`):** `1 ≡ 1.0`
        needs `≅` or a conversion, and `T ∪ none` against
        `T` needs a null test first.

## Grammar

```ebnf
equality_tail ::= ('≡' | '≢' | '≅' | '≇' | '≈' | '≉') comparison | ('⊨' | '⊭') type_annotation
comparison ::= format_expr (('≺' | '≻' | '≼' | '≽' | '∈' | '∉' | '⊂' | '⊆' | '⊃' | '⊇' | '⊏' | '⊑' | '⊐' | '⊒') format_expr)*
```

## Example

```fab
import from "norma:console"

test "equal and not-equal comparisons" {
    assert 10 ≡ 10
    assert 10 ≢ 5
}

test "ordering and chained interval" {
    assert 5 ≼ 10
    assert 10 ≽ 5
    assert 0 ≺ 5 and 5 ≺ 10
}

main {
    let bool aequalis ← 10 ≡ 10
    console.out ⇇ "§\n"(aequalis)
    let bool diversus ← 10 ≢ 5
    console.out ⇇ "§\n"(diversus)
    let bool nonMaior ← 5 ≼ 10
    console.out ⇇ "§\n"(nonMaior)
    let bool nonMinor ← 10 ≽ 5
    console.out ⇇ "§\n"(nonMinor)
    let bool in_range ← 0 ≺ 5 and 5 ≺ 10
    console.out ⇇ "§\n"(in_range)
}
```

See also: [`≢`](bang-eq.md), [`≼`](lt-eq.md), [`≽`](gt-eq.md), [`is`](is.md), [`assert`](assert.md).

Fetch list: https://faberlang.dev/agents/index.md
