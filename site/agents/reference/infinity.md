# ∞

Non-finite floating-point literals with contextual width, unary negation, and fail-closed integer contexts.

**Term** `∞` · **Kind** `literal` · **Category** `literal`

## Syntax

```
∞ | -∞ | NaN
```

## Model

The binary floats extend the reals with two infinities and a NaN,
$`\mathbb{R} \cup \{-\infty, +\infty\} \cup \{\mathrm{NaN}\}`$. `∞` is the
positive infinity, an exact atom that takes the width of the cell that stores
it (`f16`, `f32`, `f64`), and `-∞` is its unary
negation, not a second token. `NaN` is the one NaN literal in every
locale and follows the same rule. Neither is an integer: there is no element of
$`\mathbb{Z}`$ to hold them, so integer, decimal and `inf` destinations
refuse them (`E0877`). NaN is unordered, so `n ≡ n` is false for
it and `n ≢ n` is true; classify with `.nan()`,
`.infinite()` and `.finite()`.

## Recommended Patterns

- Name the width at the store: `let f32 narrow ← ∞`.
- Use `-∞` for a lower sentinel, as in `let f64 low ← -∞`.
- Test with the classification methods rather than comparing to
  `NaN`.

## Common Mistakes

- **Storing a non-finite literal in an integer-like cell
  (`E0877`):** `let signed a ← ∞`, `let signed a ← NaN`,
  and `let d64 a ← ∞`.
- **Taking `inf` for infinity (`E0877`):**
  `inf` is the opt-in unbounded integer type, so
  `let inf a ← ∞` is refused. The float prints as `inf`
  but is written `∞`.
- **Using another spelling (`E1819`, `E0510`):**
  `nan` is retired as the NaN spelling, and `inf` or
  `Infinity` are not values.
- **Comparing with `NaN`:** `x ≡ NaN` is always
  false.

## Grammar

```ebnf
literal ::= NUMBER | STRING | ASCII_STRING | BACKTICK_STRING | OCTETI_STRING | 'true' | 'false' | 'null' | 'pass' | '∞' | 'NaN' | 'π'
```

## Example

```fab
import from "norma:console"

main {
    let f64 positive ← ∞
    let f32 narrow ← ∞
    let f64 negative ← -∞
    let f32 quiet ← NaN
    console.out ⇇ "§\n"(positive)
    console.out ⇇ "§\n"(narrow)
    console.out ⇇ "§\n"(negative)
    console.out ⇇ "§\n"(quiet)
}
```

See also: [`float`](float.md), [`numerus`](numerus.md).

Fetch list: https://faberlang.org/agents/index.md
