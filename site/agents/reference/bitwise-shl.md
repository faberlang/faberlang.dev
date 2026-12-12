# ⇐

Bitwise and, or, xor, not, and shifts on `int` operands.

**Term** `⇐` · **Kind** `operator` · **Category** `bits`

## Syntax

```
<expression> ∧ <expression> | <expression> ⊻ <expression> | ∼ <expression> | <expression> ⇐ <expression> | <expression> ⇒ <expression>
```

## Model

An integer is read as its two's-complement bit string, extended without limit.
`∧` and `⊻` are bitwise AND and XOR. `∼ x` is the
complement, -x - 1, and has no width of its own. The shifts are
exact: x  `⇐`  n = x ⋅ 2^{n} and
x  `⇒`  n = ⌊ x / 2^{n} ⌋, so a right shift of a
negative number keeps its sign (`-8 ⇒ 1` is `-4`).

Raw bits (`b8`, `b16`, `b32`, `b64`) are not
integers. They act at their own width on every operation: `∼` flips
exactly that many bits, and a shift drops the bits that leave the word.

Precedence follows the ladder `∨`, `⊻`, `∧`, shifts,
`+ -`: `1 ⇐ 2 + 1` is `8`, and
`10 ∧ 12 ≡ 8` compares the masked value.

## Recommended Patterns

  - Test and clear flags with `flags ∧ mask` and
        `flags ∧ ∼ mask`.
  - Toggle with `⊻`; scale by a power of two with `⇐` and
        `⇒` instead of repeated arithmetic.
  - Choose a `b8` / `b32` word when the width is part of the
        contract, and a plain integer when it is not.

## Common Mistakes

  - **Using C operators:** `&` and `\^{}` are
        `E0080`, `<<` and `>>` are `E0381`, and
        `\~{}x` is `E1851`; the glyphs are `∧`,
        `⊻`, `⇐`, `⇒` and `∼`.
  - **Complementing with `¬` (`E1884`):**
        `¬` is logical NOT for Booleans; bitwise NOT is `∼`.
  - **Applying a bit operator to a float or a Boolean
        (`E1174`):** the operands must be integers or raw bits.
  - **Mixing raw-bit widths (`E1108`):**
        `b8 ∧ b16` is rejected; convert to one width first.
  - **A negative shift count (`E1057`):** a literal count is
        refused at check time, and a run-time count faults.

## Grammar

```ebnf
bitwise_and_expr ::= shift_expr ('∧' shift_expr)*
bitwise_xor_expr ::= bitwise_and_expr ('⊻' bitwise_and_expr)*
shift_expr ::= range_expr (('⇐' | '⇒') range_expr)*
unary_expr ::= ('-' | '∼' | '¬' | '√' | '∛' | '∜') unary_expr | MATH_WORD NO_NEWLINE unary_expr | rounding_expr | finge_expr | cast_expr
```

## Example

```fab
import from "norma:console"

main {
    let _ vexilla ← 10
    let _ persona ← 12
    let _ coniuncta ← vexilla ∧ persona
    console.out ⇇ "§\n"(coniuncta)
    let _ diversa ← vexilla ⊻ persona
    console.out ⇇ "§\n"(diversa)
    let _ sinistra ← 1 ⇐ 4
    console.out ⇇ "§\n"(sinistra)
    let _ dextra ← 16 ⇒ 2
    console.out ⇇ "§\n"(dextra)
}
```

See also: [`∨`](bitwise-or.md), [`⊻`](bitwise-xor.md), [`∼`](bitwise-not.md), [`⇐`](bitwise-shl.md), [`⇒`](bitwise-shr.md).

Fetch list: https://faberlang.org/agents/index.md
