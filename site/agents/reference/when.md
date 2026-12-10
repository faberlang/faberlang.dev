# when

The value conditional: when c then a else b, one level only.

**Term** `when` · **Kind** `operator` · **Category** `branch` · **Also** `✓`, `✗`

## Syntax

```
when <condition> then <then-expr> else <else-expr>
```

## Model

The value conditional is the piecewise function

```text

  cond(c, a, b)  = 
   a & if  c ;  b & otherwise, 

```

written `when c then a else b` (la `ubi c ergo a secus b`). A
scalar condition evaluates only the arm it selects. The branches narrow the
way `if` branches do: after `x ⊭ none` the `then` arm
sees `x` as non-null. The glyph spelling `c ✓ a ✗ b` is still
accepted on input, and the formatter emits the word form. One level only: a
conditional may not appear inside the condition or either arm of another.

## Recommended Patterns

  - Use it for exactly two outcomes that produce a value:
        `let string g ← when age ≽ 18 then "adultus" else "minor"`.
  - Narrow an optional in place:
        `when s ⊭ none then s else "defectum"`.
  - For three or more outcomes write a small function that returns each
        case early, or an `if`/`elif`/`else` chain.

## Common Mistakes

  - **Writing `c ? a : b` (`E0383`):** the operator
        was removed; use `when c then a else b`.
  - **Nesting or chaining (`E0382`):**
        `when a then x else when b then y else z` is rejected.
  - **Leaving it unparenthesized in a tighter operand
        (`E1864`):** write `k * (when c then p else 1.0)`.
  - **A non-Boolean condition or mismatched arms
        (`E0877`, `E0856`):** the condition is a Boolean and the
        two arms must agree on a type.
  - **Using the heavy marks `✔` / `✘`
        (`E0079`):** the lexer suggests `✓` and `✗`.

## Grammar

```ebnf
ternary ::= 'when' aut_expr 'then' expression 'else' ternary | aut_expr ('✓' expression '✗' ternary)?
```

## Example

```fab
import from "norma:console"

fn gradus(int puncta) → string {
    if puncta ≽ 90 then return "A"

    if puncta ≽ 80 then return "B"

    if puncta ≽ 70 then return "C"

    return "F"
}

main {
    let int aetas ← 25

    let string gradusaetatis ← when aetas ≽ 18 then "adultus" else "minor"
    console.out ⇇ "§\n"(gradusaetatis)

    console.out ⇇ "§\n"(gradus(85))

    let int maximum ← when aetas ≻ 30 then aetas else 30
    console.out ⇇ "§\n"("maximum: §"(maximum))

    mut string ∪ none forsitan ← null ∷ string ∪ none
    let string solutum ← when forsitan ⊭ none then forsitan else "defectum"
    console.out ⇇ "§\n"(solutum)
    let string licentia ← when aetas ≽ 21 then "licet bibere" else "bibere non licet"
    console.out ⇇ "§\n"(licentia)
}
```

See also: [`if`](if.md), [`elif`](elif.md), [`match`](match.md).

Fetch list: https://faberlang.org/agents/index.md
