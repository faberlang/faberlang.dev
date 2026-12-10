# ≇

Numeric value equality (≅) after promotion join — exact, not fuzzy float.

**Term** `≇` · **Kind** `operator` · **Category** `comparison`

## Syntax

```
<expression> ≅ <expression> | <expression> ≇ <expression>
```

## Model

`≅` is value equality after a promotion join. Both operands are widened
losslessly into one exact carrier and compared as the mathematical numbers
they denote, so

```text

  a  `≅`  b ⇔ ι(a) = ι(b)

```

where ι is the exact embedding of each operand's type into the joined
type. A signed negative does not wrap into an unsigned value (`-1 ≇` the
`u64` maximum), and an integer is never rounded to a float first, so
2^{53} + 1 stays distinct from the float 2^{53}. There is no
tolerance: `42.145 ≅ 42.0` is false. `≡` is the contrasting
relation: it requires identical types. `≅` also compares text by
character sequence, and on lists, tensors, vectors and matrices it compares
whole values and returns one `bool`.

## Recommended Patterns

  - Compare numbers of different types with `≅`:
        `port ≅ count` for a `u8` and an `int`.
  - Keep `≡` for values of one type, and use `≈` when a
        relative tolerance is the real question.
  - Check a sign boundary or a large integer against a float with
        `≅`; it never rounds the integer side.

## Common Mistakes

  - **Expecting `≅` to be approximate:** it is exact; use
        `≈` for tolerance.
  - **Using `≡` across types (`E0872`):**
        `1 ≡ 1.0` is refused, and the diagnostic points to `≅`.
  - **Treating `-1` as the unsigned maximum:** the
        sign-boundary comparison is false, not a wrapped match.
  - **Comparing unlike kinds (`E1211`):** value equality
        takes numbers, or text for `≅` and `≇` only.

## Grammar

```ebnf
equality_tail ::= ('≡' | '≢' | '≅' | '≇' | '≈' | '≉') comparison | ('⊨' | '⊭') type_annotation
```

## Example

```fab
import from "norma:console"

main {
    let u8 port ← 42 ∷ u8
    let int count ← 42
    let _ same_width ← port ≅ count
    console.out ⇇ "§\n"(same_width)
    let _ int_float ← 1 ≅ 1.0
    console.out ⇇ "§\n"(int_float)
    let _ not_fuzzy ← 42.145 ∷ f64 ≅ 42.0 ∷ f64
    console.out ⇇ "§\n"(not_fuzzy)
    let _ differs ← 1 ≇ 2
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
