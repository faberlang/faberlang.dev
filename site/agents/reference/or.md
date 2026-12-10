# or

Combines boolean expressions with logical or.

**Term** `or` · **Kind** `operator` · **Category** `logic`

## Syntax

```
<expression> or <expression>
```

## Model

Logical `or` (la `aut`) is the join of the two-element Boolean
lattice, a ∨ b, and `and` (la `et`) is its meet. Both are
words, not glyphs, because they short-circuit: the left operand decides
whether the right one runs at all, so they are control flow rather than value
operators. `false and loud()` never calls `loud`. The same holds
for `coalesce` (la `vel`) and the conditional
`when ... then ... else`. Every pure value operator is a glyph, which
is why the bitwise forms are `∧`, `∨`, `⊻`, `⇐`
and `⇒`.

This exemplum is a tour of the binary ladder, loosest to tightest:
`when`, `or`, `and`, equality, comparison, `∨`,
`⊻`, `∧`, shifts, ranges, `+ -`, `* / ÷ %`,
`coalesce`, then the unary operators. So
`0 ≺ 5 and 5 ≺ 10` is (0 < 5) ∧ (5 < 10), and
`vexilla ∧ persona ≡ 0` is (vexilla & persona) = 0.

## Recommended Patterns

  - Join conditions with `and` / `or` and let the left side
        guard the right: `ready and check()`.
  - Write an interval test as `0 ≺ x and x ≺ 10`, or as
        `x ∈ 0 ‥ 10`.
  - Keep bit work in the glyphs (`flags ∧ mask`) and Boolean work
        in the words; the two never mix.

## Common Mistakes

  - **Writing `||` or `&&` (`E0080`):** the
        operators are `or` and `and`.
  - **Using `or` on non-Booleans (`E1113`):**
        `1 or 2` is not a default operator; use `coalesce`.
  - **Applying a bitwise glyph to Booleans (`E1174`):**
        `true ∧ false` needs integer operands; use `and`.
  - **Chaining comparisons (`E1208`):**
        `0 ≺ x ≺ 10` compares a Boolean with a number; join two
        comparisons with `and`.

## Grammar

```ebnf
aut_expr ::= et_expr (('or') et_expr)*
et_expr ::= equality (('and') equality)*
vel_expr ::= unary_expr (('coalesce' | '⁇') 'each'? vel_rhs)*
ternary ::= 'when' aut_expr 'then' expression 'else' ternary | aut_expr ('✓' expression '✗' ternary)?
bitwise_or_expr ::= bitwise_xor_expr ('∨' bitwise_xor_expr)*
bitwise_xor_expr ::= bitwise_and_expr ('⊻' bitwise_and_expr)*
bitwise_and_expr ::= shift_expr ('∧' shift_expr)*
shift_expr ::= range_expr (('⇐' | '⇒') range_expr)*
```

## Example

```fab
import from "norma:console"

fn carum() → bool {
    console.out ⇇ "§\n"("hoc non videatur")
    return true
}

main {
    let int summa ← 10 + 5
    console.out ⇇ "§\n"(summa)
    let int differentia ← 10 - 5
    console.out ⇇ "§\n"(differentia)
    let _ productum ← 10 * 5
    console.out ⇇ "§\n"(productum)
    let _ quotiens ← 10 / 5
    console.out ⇇ "§\n"(quotiens)
    let _ reliquum ← 10 % 3
    console.out ⇇ "§\n"(reliquum)

    mut int index ← 0
    index ← index + 10
    index ↑
    index ↓
    index ← index * 2
    console.out ⇇ "§\n"(index)

    let _ aequalis ← 10 ≡ 10
    console.out ⇇ "§\n"(aequalis)
    let _ diversus ← 10 ≢ 5
    console.out ⇇ "§\n"(diversus)
    let _ minor ← 5 ≺ 10
    console.out ⇇ "§\n"(minor)
    let _ maior ← 10 ≻ 5
    console.out ⇇ "§\n"(maior)
    let _ medius ← 0 ≺ 5 and 5 ≺ 10
    console.out ⇇ "§\n"(medius)

    let _ ambo ← true and true
    console.out ⇇ "§\n"(ambo)
    let _ alterutrum ← false or true
    console.out ⇇ "§\n"(alterutrum)
    let _ neutrum ← false and false
    console.out ⇇ "§\n"(neutrum)
    let _ short ← false and carum()
    console.out ⇇ "§\n"(short)

    let string ∪ none nomen ← null
    let _ solutum ← nomen coalesce "defectum"
    console.out ⇇ "§\n"(solutum)
    let string ∪ none primum ← null
    let string ∪ none secundum ← null
    let string tertium ← "inventum"
    let _ inventum ← (primum coalesce secundum) coalesce tertium
    console.out ⇇ "§\n"(inventum)

    let _ aetas ← 25
    let _ condicio ← when aetas ≽ 18 then "adultus" else "minor"
    console.out ⇇ "§\n"(condicio)
    let _ puncta ← 85
    let _ gradus ← when puncta ≽ 80 then "B" else "F"
    console.out ⇇ "§\n"(gradus)

    let _ vexilla ← 10
    let _ persona ← 12
    let _ coniuncta ← vexilla ∧ persona
    console.out ⇇ "§\n"(coniuncta)
    let _ velata ← vexilla ∨ persona
    console.out ⇇ "§\n"(velata)
    let _ diversa ← vexilla ⊻ persona
    console.out ⇇ "§\n"(diversa)

    let _ sinistra ← 1 ⇐ 4
    console.out ⇇ "§\n"(sinistra)
    let _ dextra ← 16 ⇒ 2
    console.out ⇇ "§\n"(dextra)
    let _ persona_vacua ← vexilla ∧ persona ≡ 0
    console.out ⇇ "§\n"(persona_vacua)
}
```

See also: [`and`](and.md), [`coalesce`](coalesce.md), [`⊻`](bitwise-xor.md).

Fetch list: https://faberlang.dev/agents/index.md
