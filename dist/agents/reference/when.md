# when

The value conditional: when c then a else b, one level only.

**Term** `when` · **Section** OPERATORS · **Also resolves** `✓`, `✗`

## Syntax

```
when <condition> then <then-expr> else <else-expr>
```

## What this teaches

- The value conditional — `when c then a else b` (Latin `when c then an else b`) yields `a` when `c` holds, else `b`. `when` is contextual: a call or binding named `when` stays one. The glyph spelling `c ✓ a ✗ b` (U+2713 CHECK MARK, U+2717 BALLOT X, the same in every locale) is temporarily accepted on input; formatting emits the prefix form.
- Narrowing — the branches narrow like `if` branches: after `x not is none` the `then` branch sees `x` as non-`null`.
- One level only — a conditional inside another (in the condition or in either branch, in either spelling) is rejected. More than two outcomes read better as `if`/`elif`/`else`, a `match`, or a small function that `return`s each case (shown below with early returns).

## Common mistakes

- Writing `c ? a : b` or `c yields a else b` — both were removed; the compiler points to `when c then a else b`.
- Using the heavy emoji `✔` / `✘` for the glyph spelling — the lexer suggests `✓` / `✗`.
- Chaining `when c then a else when d then b else e` — nesting is rejected; use a function.
- `k * when c then p else 1.0` — a conditional inside a tighter operand needs parentheses: `k * (when c then p else 1.0)`.

## Expected output

```
ternarius.expected — one-level conditionals and the function alternative.
More than two outcomes: a function that returns each case, not a chain.
```

## Example

```fab
fn gradus(int puncta) → string {
    if puncta ≽ 90 then return "A"

    if puncta ≽ 80 then return "B"

    if puncta ≽ 70 then return "C"

    return "F"
}

main {
    let int aetas ← 25

    # One level: two outcomes
    let string gradusaetatis ← when aetas ≽ 18 then "adultus" else "minor"
    # "adultus"
    print gradusaetatis

    # Several outcomes go through a function
    # "B"
    print gradus(85)

    # In expressions
    let int maximum ← when aetas ≻ 30 then aetas else 30
    print "maximum: §"(maximum)

    # Narrowing: the then branch sees a non-null string
    mut string ∪ none forsitan ← null ∷ string ∪ none
    let string solutum ← when forsitan not is none then forsitan else "defectum"
    # "defectum"
    print solutum
    let string licentia ← when aetas ≽ 21 then "licet bibere" else "bibere not licet"
    print licentia
}
```

See also: [`if`](if.md), [`elif`](elif.md), [`match`](match.md).

Fetch list: https://faberlang.dev/agents/index.md
