# π

The built-in floating-point constant π.

**Term** `π` · **Kind** `operator` · **Category** `arithmetic`

## Syntax

```
π
```

## Usage

The compiler supplies a finite decimal approximation to π. Assigning it to a floating-point destination rounds it to that representation. Use the destination precision when reasoning about comparisons or accumulated error.

## Grammar

```ebnf
literal ::= NUMBER | STRING | ASCII_STRING | BACKTICK_STRING | OCTETI_STRING | 'true' | 'false' | 'null' | 'pass' | '∞' | 'NaN' | 'π'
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

Fetch list: https://faberlang.org/agents/index.md
