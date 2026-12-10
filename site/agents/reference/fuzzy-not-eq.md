# ≉

`≈` between integers is exact tolerance equality: `10^9 ⋅ |a − b| ≤ max(|a|, |b|)` at every width, with no overflow in the difference, the magnitude or the scaled product.

**Term** `≉` · **Kind** `operator` · **Category** `comparison`

## Syntax

```
<integer> ≈ <integer> | <integer> ≉ <integer>
```

## Model

`≈` is tolerance equality, a relation that is reflexive and symmetric but
not transitive. For floats the tolerance is relative, 10^{-9}, with no
absolute floor, so `0.0 ≈ 1e-13` is false. Between integers the rule is
decided in exact arithmetic:

```text

  a  `≈`  b  ⇔  10^{9} | a - b |  ≤ 
  \max(| a |, | b |).

```

The difference, the larger magnitude and the scaled product are never
truncated, so no pair near a width limit changes its answer, and the
magnitude of the smallest signed value is compared exactly. Numbers of
opposite sign are never close unless both are zero. `≉` is the exact
negation.

## Recommended Patterns

  - Use `≈` for measured or accumulated quantities where a
        relative error is the right question, and `≡` for identity.
  - Read the edge of the tolerance as a ratio: a difference of one is
        inside at 10^{9} and outside one below it.
  - On tensors, vectors and matrices `≈` compares the whole value
        and returns one `bool`; use `.eq` for an elementwise
        mask.

## Common Mistakes

  - **Expecting float rounding on large integers:** above 2^{53}
        the rule is integer arithmetic and is not routed through a float.
  - **Using it near zero:** with no absolute tolerance, only
        `0 ≈ 0` holds there.
  - **Applying it to text (`E1211`):** `"a" ≈ "b"` is
        refused; `≈` is numeric, and only `≅` also compares
        text.
  - **Applying it to lists (`E1263`):** fuzzy equality is not
        admitted on a list; use a tensor or compare element by element.

## Grammar

```ebnf
equality_tail ::= ('≡' | '≢' | '≅' | '≇' | '≈' | '≉') comparison | ('⊨' | '⊭') type_annotation
```

## Example

```fab
import from "norma:console"

fn near64(i64 a, i64 b) → bool {
    return a ≈ b
}

fn far64(i64 a, i64 b) → bool {
    return a ≉ b
}

fn near32(i32 a, i32 b) → bool {
    return a ≈ b
}

fn nearU(u64 a, u64 b) → bool {
    return a ≈ b
}

main {
    console.out ⇇ "§\n"(near64(5, -5))
    console.out ⇇ "§\n"(near64(-5, 5))
    console.out ⇇ "§\n"(near64(0, 0))
    console.out ⇇ "§\n"(near64(9223372036854775807, -9223372036854775807))
    console.out ⇇ "§\n"(near64(9223372036854775807, -9223372036854775808))
    console.out ⇇ "§\n"(near32(5, -5))
    console.out ⇇ "§\n"(near32(2147483647, -2147483648))

    console.out ⇇ "§\n"(near64(-9223372036854775808, -9223372036854775807))
    console.out ⇇ "§\n"(near64(-9223372036854775808, -9223372036854775808))
    console.out ⇇ "§\n"(near64(-9223372036854775808, 0))
    console.out ⇇ "§\n"(near32(-2147483648, -2147483647))
    console.out ⇇ "§\n"(near32(-2147483648, -2147483638))

    console.out ⇇ "§\n"(near64(1000000000, 999999999))
    console.out ⇇ "§\n"(near64(999999999, 999999998))
    console.out ⇇ "§\n"(near32(1000000000, 999999999))

    console.out ⇇ "§\n"(nearU(18446744073709551615, 18446744073709550615))
    console.out ⇇ "§\n"(nearU(18446744073709551615, 18446744055262807542))
    console.out ⇇ "§\n"(nearU(18446744073709551615, 18446744055262807541))
    console.out ⇇ "§\n"(nearU(18446744073709551615, 18446744053709551615))
    console.out ⇇ "§\n"(nearU(18446744073709551615, 0))

    console.out ⇇ "§\n"(far64(5, -5))
    console.out ⇇ "§\n"(far64(-9223372036854775808, -9223372036854775807))
}
```

See also: [`≡`](eq-eq.md), [`≅`](approx-eq.md).

Fetch list: https://faberlang.org/agents/index.md
