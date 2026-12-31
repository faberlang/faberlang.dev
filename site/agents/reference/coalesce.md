# coalesce

Provides a default when the left side holds `null`.

**Term** `coalesce` · **Kind** `operator` · **Category** `logic` · **Also** `nullish coalescing`, `unwrap_or`

## Syntax

```
<expression> coalesce <expression>
```

## Model

`x coalesce d` (la `x vel d`) is the eliminator of the optional
type $`T \cup \mathsf{none}`$:
``` math
x \;\texttt{coalesce}\; d \;=\;
  \begin{cases} d & x = \texttt{null} \\ x & \text{otherwise.}
  \end{cases}
```
Only the null value triggers the default, so `0`, the empty string and
`false` are values and survive. It is a word because it short-circuits:
the right side runs only when the left side is null, so
`fortasse(true) coalesce supplementum(9)` never calls
`supplementum`. It is not logical `or`. It binds tighter than
`*`, so `n coalesce 2 * 3` is $`(n\ \texttt{coalesce}\ 2) \cdot 3`$,
and it chains to the left.

## Recommended Patterns

- Default an optional inline: `name coalesce "ignotus"`.
- Chain fallbacks and end with a value that cannot be null:
  `(a coalesce b) coalesce c`.
- Use `coalesce` for an absent value and `call() ⊥ default`
  for a failing call; the two are different channels.

## Common Mistakes

- **Using `or` as a default (`E1113`):**
  `x or 2` needs Boolean operands.
- **Writing `??` (`E0383`):** the operator is the
  word `coalesce`.
- **Coalescing a non-optional (`E0877`):**
  `1 coalesce 2` has nothing to default; the left side must be
  `T ∪ none`.
- **A fallback of another type (`E0855`):**
  `n coalesce "x"` for a `signed ∪ none` is rejected.

## Grammar

```ebnf
vel_expr ::= unary_expr (('coalesce' | '⁇') 'each'? vel_rhs)*
vel_rhs ::= unary_expr vel_range_tail?
```

## Example

```fab
import from "norma:console"

test "vel supplies a fallback for nihil" {
    let string ∪ none nomen ← null
    let _ ostensum ← nomen coalesce "ignotus"
    assert ostensum ≡ "ignotus"
}

test "vel preserves non-nihil values" {
    let signed ∪ none nihilum ← 0
    let string ∪ none vacuus ← ""
    let bool ∪ none falsus2 ← false
    assert nihilum coalesce 999 ≡ 0
    assert vacuus coalesce "defectum" ≡ ""
    assert falsus2 coalesce true ≡ false
}

test "vel chains to the first non-nihil value" {
    let string ∪ none a ← null
    let string ∪ none b ← null
    let string ∪ none c ← "inventum"
    let _ primum ← ((a coalesce b) coalesce c) coalesce "nihil"
    assert primum ≡ "inventum"
}

fn fortasse(bool adest) → signed ∪ none {
    if adest then return 7

    return null
}

fn supplementum(signed valor) → signed {
    console.out ⇇ "§\n"("supplementum")
    return valor
}

main {
    let string ∪ none nomen ← null
    let _ ostensum ← nomen coalesce "ignotus"
    console.out ⇇ "§\n"(ostensum)

    let string ∪ none adest ← "Marcus"
    let _ ostensum2 ← adest coalesce "ignotus"
    console.out ⇇ "§\n"(ostensum2)

    let signed ∪ none nihilum ← 0
    let string ∪ none vacuus ← ""
    let bool ∪ none falsus2 ← false

    console.out ⇇ "§\n"(nihilum coalesce 999)
    console.out ⇇ "§\n"(vacuus coalesce "defectum")
    console.out ⇇ "§\n"(falsus2 coalesce true)
    let _ alter ← nomen coalesce "defectum"
    console.out ⇇ "§\n"(alter)

    let string ∪ none a ← null
    let string ∪ none b ← null
    let string ∪ none c ← "inventum"
    let _ primum ← ((a coalesce b) coalesce c) coalesce "nihil"
    console.out ⇇ "§\n"(primum)

    console.out ⇇ "§\n"(fortasse(true) coalesce supplementum(9))
    console.out ⇇ "§\n"(fortasse(false) coalesce supplementum(9))
}
```

See also: [`none`](none.md).

Fetch list: https://faberlang.org/agents/index.md
