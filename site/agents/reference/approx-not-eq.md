# ≇

Numeric value equality (≅) after promotion join — exact, not fuzzy float.

**Term** `≇` · **Kind** `operator` · **Category** `comparison`

## Syntax

```
<expression> ≅ <expression> | <expression> ≇ <expression>
```

## Usage

Use `≅` to compare numeric values across types without rounding an integer to a floating-point value first. The integer 9007199254740993 remains distinct from the binary64 value 9007199254740992. The operator `≇` negates the comparison.

These comparisons use no tolerance. For a relative tolerance, use `≈`. For comparable values within a numeric family, including integers of different widths, `≡` and `≢` may suffice. The compiler warns about a redundant `≅` when both operand types already match (W0065).

## Grammar

```ebnf
equality_tail ::= ('≡' | '≢' | '≅' | '≇' | '≈' | '≉') comparison | ('⊨' | '⊭') type_annotation
```

## Example

```fab
import from "norma:console"

main {
    let u8 port ← 42 ∷ u8
    let signed count ← 42
    let _ same_width ← port ≅ count
    console.out ⇇ "§\n"(same_width)
    let _ int_float ← 1 ≅ 1.0
    console.out ⇇ "§\n"(int_float)
    let f32 fractional ← 42.145
    let f64 whole ← 42.0
    let _ not_fuzzy ← fractional ≅ whole
    console.out ⇇ "§\n"(not_fuzzy)
    let _ differs ← 1 ≇ 2.0
    console.out ⇇ "§\n"(differs)

    let i64 signed_negative ← -1
    let u64 unsigned_max ← 18446744073709551615
    let _ sign_equal ← signed_negative ≅ unsigned_max
    let _ sign_different ← signed_negative ≇ unsigned_max
    console.out ⇇ "§\n"(sign_equal)
    console.out ⇇ "§\n"(sign_different)

    let i64 above_precision ← 9007199254740993
    let u64 below_precision ← 9007199254740992
    let _ cross_width ← above_precision ≅ below_precision
    console.out ⇇ "§\n"(cross_width)

    let f64 float_boundary ← 9007199254740992.0
    let bool int_float_honesty ← above_precision ≅ float_boundary
    console.out ⇇ "§\n"(int_float_honesty)
}
```

See also: [`≡`](eq-eq.md), [`≢`](bang-eq.md), [`↦`](conversion.md), [`assert`](assert.md).

Fetch list: https://faberlang.org/agents/index.md
