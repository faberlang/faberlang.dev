# π

The math constant π: an exact real that rounds once into the width that stores it.

**Term** `π` · **Kind** `operator` · **Category** `arithmetic`

## Syntax

```
π
```

## Model

`π` is a literal atom: the exact real number, not an `f64`
approximation of it. Expressions built from literals and `π` stay exact
until they are stored, and the store rounds once into the width of the
destination, round_W(π). An `f32` receives the nearest
`f32` to π rather than π rounded to `f64` and then
narrowed, a `d64` receives eight decimal places rounded half to even,
and with no expected type the atom is an `f64`. An expression such as
`π / 2.0` stored into an `f32` also rounds exactly once.
`ℯ` is not an atom: it is an ordinary identifier that normalizes to
`e`.

## Recommended Patterns

  - Store `π` straight into the width that needs it:
        `let f32 narrow_pi ← π`.
  - Write products with explicit operators:
        `2.0 * π * r`.
  - Take natural exponentials with `exp 1.0`, `exp x` or
        `x.exp()`.

## Common Mistakes

  - **Writing implicit multiplication:** `2π r` is not a
        product; the pieces are read as separate items (`E0174` inside
        an argument list).
  - **Storing it in an integer (`E0877`):**
        `let int a ← π` is a type mismatch; round explicitly, for
        example with `⌊π⌉`.
  - **Reaching for `math.PI()` (`E1873`):**
        `norma:math` is retired; the atom is legal anywhere a literal
        is.
  - **Treating `ℯ` as Euler's number:** it is just the name
        `e`, so `let f64 ℯ ← 5.0` binds `e`.

## Grammar

```ebnf
literal ::= NUMBER | STRING | ASCII_STRING | BACKTICK_STRING | OCTETI_STRING | 'true' | 'false' | 'null' | '∞' | 'NaN' | 'π'
```

## Example

```fab
import from "norma:console"

main {
    console.out ⇇ "§\n"(π)

    let f32 narrow_pi ← π
    console.out ⇇ "§\n"(narrow_pi)

    let d64 decimal_pi ← π
    console.out ⇇ "§\n"(decimal_pi)

    let f64 r ← 2.0
    console.out ⇇ "§\n"(2.0 * π * r)
    console.out ⇇ "§\n"(-π)

    let f64 ℯ ← 5.0
    console.out ⇇ "§\n"(e + 1.0)
    let f64 expected ← 2.718281828459045
    let f64 x ← 1.0
    let f64 literal_exp ← exp 1.0
    let f64 prefix_exp ← exp x
    let f64 method_exp ← x.exp()
    let f64 literal_error ← literal_exp - expected
    console.out ⇇ "§\n"(literal_error.abs() ≺ 0.000000000001)
    let f64 prefix_error ← prefix_exp - expected
    console.out ⇇ "§\n"(prefix_error.abs() ≺ 0.000000000001)
    let f64 method_error ← method_exp - expected
    console.out ⇇ "§\n"(method_error.abs() ≺ 0.000000000001)
}
```

See also: [`∞`](infinity.md).

Fetch list: https://faberlang.dev/agents/index.md
