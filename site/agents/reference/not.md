# not

Negates a boolean expression.

**Term** `not` · **Kind** `keyword` · **Category** `logic` · **Also** `!`

## Syntax

```
¬ <expression>
```

## Model

Logical NOT is the complement of the Boolean algebra
B = {0, 1}: ¬ 0 = 1 and ¬ 1 = 0. It is an
involution, ¬¬ b = b, which is exactly what the third test in this
exemplum checks. In Faber it is the glyph `¬` (U+00AC), the sole
logical NOT, and it takes booleans only; the bitwise complement of an integer
is the separate glyph `∼`.

The split between words and glyphs follows one rule. `and`, `or`
and `coalesce` (la `et`, `aut`, `vel`) stay words
because they short-circuit: the left side decides whether the right side runs,
so they are control flow rather than value operators. Every pure value operator
is a glyph, which is why NOT is `¬` and why the word `not` is
free to be an ordinary name. The prefix words `not` and `non`
are retired.

## Recommended Patterns

  - Negate a Boolean with `¬ flag`.
  - Prefer `a ≢ b` to `¬ (a ≡ b)`: it is the same relation
        with one operator.
  - Parenthesize when negating a comparison, as in
        `¬ (a ≡ 2)`.

## Common Mistakes

  - **Writing `!x` (`E1851`) or `not x`
        (`E1885`):** the ASCII bang is not Faber syntax, and
        `not` is an ordinary identifier now. `&&` and
        `||` are `E0080`; the words are `and` and
        `or`.
  - **Applying `¬` to an integer (`E1884`):** it needs
        a Boolean, and the diagnostic points to `∼`, the bitwise NOT.
        On text it is `E1112`.
  - **Forgetting that a unary operator binds first:**
        `¬ a ≡ 2` negates `a` before comparing, so for an
        integer `a` it is `E1884`; write
        `¬ (a ≡ 2)` or `a ≢ 2`.
  - **Confusing negation with inequality:** `¬` complements one
        Boolean; `≢` compares two values.

## Grammar

```ebnf
unary_expr ::= ('-' | '∼' | '¬' | '√' | '∛' | '∜') unary_expr | MATH_WORD NO_NEWLINE unary_expr | rounding_expr | finge_expr | cast_expr
```

## Example

```fab
import from "norma:console"

test "non negates falsum" {
    let bool flag ← false
    let bool negated ← ¬ flag
    assert negated
}

test "non negates verum" {
    let bool flag ← true
    let bool negated ← ¬ flag
    assert negated ≡ false
}

test "non applied twice returns the original" {
    let bool flag ← false
    let bool negated ← ¬ flag
    let bool bis ← ¬ negated
    assert bis ≡ false
}

main {
    let bool flag ← false
    let bool negated ← ¬ flag
    console.out ⇇ "§\n"(negated)
}
```

See also: [`true`](true.md), [`false`](false.md).

Fetch list: https://faberlang.org/agents/index.md
