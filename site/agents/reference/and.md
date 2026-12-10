# and

Combines boolean expressions with logical and.

**Term** `and` · **Kind** `operator` · **Category** `logic`

## Syntax

```
<expression> and <expression>
```

## Model

`and` (la `et`) is conjunction, the meet of the two-element
Boolean lattice: a ∧ b is true exactly when both operands are. It is a
word because it short-circuits. The left operand decides whether the right
one runs, so `false and f()` never calls `f`; that makes it
control flow, not a value operator. It binds looser than comparison and
equality and tighter than `or`, so
`x ≻ 0 and x ≺ 10 or x ≡ 99` groups as
((x > 0) ∧ (x < 10)) ∨ (x = 99).

## Recommended Patterns

  - Put the cheap or protecting test on the left:
        `n ≢ 0 and 100 / n ≻ 2`.
  - Join comparisons into an interval with
        `lo ≼ x and x ≼ hi`.
  - Name a compound condition with a `bool` binding, as in
        `let bool currit ← paratus and licet`, when it is reused.

## Common Mistakes

  - **Writing `&&` (`E0080`):** the operator is the
        word `and`.
  - **Using non-Boolean operands (`E1113`):** both sides must
        be `bool`; there is no truthiness of numbers or strings.
  - **Using the bit glyph on Booleans (`E1174`):**
        `true ∧ false` needs integers; `∧` is bitwise AND.
  - **Negating with a word (`E1885`):** `not x` is not
        an operator; logical NOT is the glyph `¬`.

## Grammar

```ebnf
et_expr ::= equality (('and') equality)*
```

## Example

```fab
import from "norma:console"

test "and requires both operands" {
    assert (true and true) ≡ true
    assert (false and true) ≡ false
    assert (true and false) ≡ false
    assert (false and false) ≡ false
}

test "and mirrors the incipit smoke" {
    let bool paratus ← true
    let bool licet ← true
    let bool currit ← paratus and licet
    assert currit ≡ true
}

main {
    let bool paratus ← true
    let bool licet ← true
    let bool currit ← paratus and licet
    console.out ⇇ "§\n"(currit)
}
```

See also: [`or`](or.md), [`not`](not.md).

Fetch list: https://faberlang.dev/agents/index.md
