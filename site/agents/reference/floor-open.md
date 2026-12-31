# ⌊

Rounding glyphs: floor, ceiling, and nearest with ties to the even neighbour.

**Term** `⌊` · **Kind** `operator` · **Category** `arithmetic`

## Syntax

```
⌊x⌋ floor | ⌈x⌉ ceiling | ⌊x⌉ nearest (ties to even)
```

## Model

The three bracket pairs are the classical rounding functions. `⌊x⌋` is
the floor, the greatest integer not above $`x`$; `⌈x⌉` is the ceiling,
the least integer not below it; and `⌊x⌉` is the nearest integer, with
a tie going to the even neighbour (*round half to even*):
``` math
\lfloor 2.5 \rceil = 2, \qquad \lfloor 3.5 \rceil = 4, \qquad
  \lfloor -2.5 \rceil = -2.
```
Each is total on the reals, so unlike a float-to-integer conversion no
rounding choice has to be named and no failure is possible. The result is an
uncommitted whole number: left unconstrained it defaults to a signed integer,
an integer destination takes it directly, and a float destination keeps it a
float. The glyphs are the infallible twins of `.floor()`,
`.ceiling()` and `.round()`, and they lift over float tensors.

## Recommended Patterns

- Use `⌊x⌉` when ties must not drift upward, as in accumulated
  rounding.
- Use `⌊x⌋` and `⌈x⌉` for index and bucket arithmetic.
- Store into the width you need: `let signed b ← ⌊2.5⌋` gives
  `2`, and `let f64 c ← ⌊2.5⌋` gives `2.0`.

## Common Mistakes

- **Mixing the delimiters (`E0378`):** `⌈x⌋` is not a
  rounding form; write `⌊x⌉` for nearest.
- **Expecting ties to round up:** `⌊2.5⌉` is `2`
  while `⌊3.5⌉` is `4`.
- **Rounding an integer (`E0547`):** `⌊n⌋` with an
  `signed` has no method behind it; the operand must be a float.

## Grammar

```ebnf
rounding_expr ::= '⌊' expression ('⌋' | '⌉') | '⌈' expression '⌉'
```

## Example

```fab
import from "norma:console"

main {
    let float half ← 2.5
    console.out ⇇ "§\n"(⌊half⌋)
    console.out ⇇ "§\n"(⌈half⌉)
    console.out ⇇ "§\n"(⌊half⌉)
    console.out ⇇ "§\n"(⌊3.5⌉)
    console.out ⇇ "§\n"(⌊-2.5⌉)
    console.out ⇇ "§\n"(⌊2.4⌉)
    console.out ⇇ "§\n"(⌊2.6⌉)
}
```

Fetch list: https://faberlang.org/agents/index.md
