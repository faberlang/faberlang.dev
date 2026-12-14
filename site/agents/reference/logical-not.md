# ¬

Unary negation, logical not, sign comparisons, and optional presence tests.

**Term** `¬` · **Kind** `operator` · **Category** `arithmetic`

## Syntax

```
-<expr> | ¬ <expr> | <expr> ≻ 0 | <expr> ⊨ none | <expr> ⊭ none
```

## Model

Unary operators bind tighter than every binary operator. `-x` is the
additive inverse on numbers. `¬ b` is logical NOT, the complement of the
Boolean lattice, and it takes booleans only: the bitwise complement of an
integer is the separate glyph `∼`. Because each pure value operator is a
glyph, the word `not` is free as an ordinary name; the prefix words
`not` and `non` are retired. The sign of a number is read with a
comparison against zero (`a ≻ 0`), and the presence of an optional is
read with a type test, `x ⊨ none` or `x ⊭ none`.

## Recommended Patterns

  - Negate a Boolean with `¬ flag`, and prefer
        `a ≢ b` to `¬ (a ≡ b)`.
  - Test for the absence of a value with `x ⊨ none` and for its
        presence with `x ⊭ none`.
  - Parenthesize when negating a comparison:
        `¬ (a ≡ 2)`.

## Common Mistakes

  - **Writing `!x` or `not x` (`E1851`,
        `E1885`):** logical NOT is `¬`, and `not` is an
        ordinary identifier.
  - **Applying `¬` to an integer (`E1884`):** it needs a
        Boolean; bitwise NOT is `∼`. Applied to a string it is
        `E1112`.
  - **Forgetting that unary binds first:** `¬ a ≡ 2` negates
        `a` before comparing, so it is read as `(¬ a) ≡ 2`.
  - **Negating a non-number (`E1207`):**
        `-"x"` and `-true` are refused.

## Grammar

```ebnf
unary_expr ::= ('-' | '∼' | '¬' | '√' | '∛' | '∜') unary_expr | MATH_WORD NO_NEWLINE unary_expr | rounding_expr | finge_expr | cast_expr
equality_tail ::= ('≡' | '≢' | '≅' | '≇' | '≈' | '≉') comparison | ('⊨' | '⊭') type_annotation
```

## Example

```fab
import from "norma:console"

main {
    let int x ← 5
    let int neg ← -x
    console.out ⇇ "§\n"(neg)

    let bool flag ← true
    let bool non_signum ← ¬ flag
    console.out ⇇ "§\n"(non_signum)

    let int a ← 10
    let int b ← -3
    console.out ⇇ "§\n"(a ≻ 0)
    console.out ⇇ "§\n"(a ≺ 0)
    console.out ⇇ "§\n"(b ≻ 0)
    console.out ⇇ "§\n"(b ≺ 0)

    let string ∪ none forsitan ← null
    console.out ⇇ "§\n"(forsitan ⊨ none)
    console.out ⇇ "§\n"(forsitan ⊭ none)
    let string ∪ none adest ← "salve"
    console.out ⇇ "§\n"(adest ⊨ none)
    console.out ⇇ "§\n"(adest ⊭ none)
}
```

See also: [`¬`](logical-not.md), [`∼`](bitwise-not.md), [`⊨`](satisfies.md), [`⊭`](not-satisfies.md).

Fetch list: https://faberlang.org/agents/index.md
