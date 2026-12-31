# ≡

Equality and ordering comparisons returning `bool`.

**Term** `≡` · **Kind** `operator` · **Category** `comparison` · **Also** `eq`

## Syntax

```
<a> ≡ <b> | <a> ≢ <b>
```

## Usage

Use `≡` and `≢` for equality and inequality of comparable values. Integers of different widths can compare equal. A floating-point NaN compares unequal to itself. Use `x.nan()` to classify it. For tolerance-based comparisons use `≈` or an explicit tolerance with `approx`.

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

Fetch list: https://faberlang.org/agents/index.md
