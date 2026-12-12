# ⊨

Bitwise or and type-satisfaction operators.

**Term** `⊨` · **Kind** `operator` · **Category** `logic`

## Syntax

```
<expression> ∨ <expression> | <expression> ⊨ <type> | <expression> ⊭ <type>
```

## Model

`∨` is bitwise OR on integers and on matching raw-bit widths, the join
of the bit lattice, and sits at the loosest bitwise tier (`1 ∨ 2 ≡ 3`
is true). It is a value operator, so it is a glyph; Boolean `or`
(la `aut`) is a word because it short-circuits.

The second operator in this exemplum is type satisfaction. `x ⊨ T`
holds when the runtime type of x is a member of the type set T, and
`x ⊭ T` is its negation, both at the equality tier. The right side is
always a type or a union of types, never a value. The null test over
`T ∪ none` is therefore `x ⊭ none`, and a successful test
narrows x in the branch it guards.

## Recommended Patterns

  - Combine flag words with `flags ∨ BIT`, and keep the result an
        integer.
  - Guard an optional with `if x ⊭ none { ... }`; use
        `x ⊨ int ∪ string` to narrow over a union.
  - Compare against the null *value* with `x ≡ null`; the
        type test and the value test are different questions.

## Common Mistakes

  - **Using `∨` on Booleans (`E1174`):** it needs
        integer operands; write `a or b`.
  - **Testing against a value (`E0420`, `E1133`):**
        `x ⊨ null` and `x ⊨ 3` name values, and
        `b ⊨ true` is rejected during checking.
  - **Using the retired word forms (`E1886`):**
        `x not is none` is no longer a type test; `is` and
        `not` are ordinary identifiers now.

## Grammar

```ebnf
bitwise_or_expr ::= bitwise_xor_expr ('∨' bitwise_xor_expr)*
equality_tail ::= ('≡' | '≢' | '≅' | '≇' | '≈' | '≉') comparison | ('⊨' | '⊭') type_annotation
```

## Example

```fab
import from "norma:console"

main {
    let _ vexilla ← 10
    let _ persona ← 12
    let _ velata ← vexilla ∨ persona
    console.out ⇇ "§\n"(velata)
    let string ∪ none praesens ← "salve"
    let string ∪ none absens ← null
    let bool habetValorem ← praesens ⊭ none
    console.out ⇇ "§\n"(habetValorem)
    let bool caretValorem ← absens ⊭ none
    console.out ⇇ "§\n"(caretValorem)
}
```

See also: [`∧`](bitwise-and.md), [`⊻`](bitwise-xor.md), [`∼`](bitwise-not.md), [`and`](and.md), [`or`](or.md), [`coalesce`](coalesce.md), [`⊨`](satisfies.md), [`⊭`](not-satisfies.md).

Fetch list: https://faberlang.org/agents/index.md
