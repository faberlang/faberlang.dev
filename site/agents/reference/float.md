# float

Primitive floating-point number type.

**Term** `float` · **Kind** `keyword` · **Category** `type`

## Syntax

```
float
```

## Model

`float` is the binary floating-point type; `f16`, `bf16`,
`f32` and `f64` are its fixed widths, and on the host a bare
`float` holds `f64` precision. Arithmetic is destination-owned: an
expression over literals is exact, and the value rounds once into the width of
the cell that stores it. So `let f32 h ← -7 ÷ 2` and
`let f64 h ← -7 ÷ 2` both hold -3.5, and the same expression stored in
an `int` is refused (`E0877`); `let float h ← 0.1 + 0.2`
stores 0.3 because the sum was exact until the store. A sum of run-time
values rounds as it is computed, which is why such a sum need not equal the
literal 0.3.

The comparison methods are total on the floats with IEEE conventions.
`abs()` and `sign()` map x to |x| and to ± 1.0 by the sign
bit, so ± 0 carry their own sign. `minimum` and `maximum` take
the lattice meet and join, ordering -0 < +0, and a NaN operand makes the
result NaN.

## Recommended Patterns

  - Call the methods on the value:
        `value.abs()`, `value.sign()`,
        `value.minimum(2.5)`, `value.maximum(2.5)`.
  - Compare computed floats with the fuzzy `≈` (relative tolerance
        10^{-9}) instead of `≡`.
  - Classify with `x.finite()`, `x.infinite()` and
        `x.nan()`.

## Common Mistakes

  - **Calling methods that do not exist (`E0547`):**
        `.approx()`, `.signum()` and `.min()` are not
        float methods; the spellings are `≈`, `sign()` and
        `minimum()`.
  - **Storing a float in an integer (`E0877`):**
        `let int n ← x.abs()` is refused, and `x ↦ int` needs a
        rounding word (`E1367`).
  - **Comparing computed floats with `≡`:** equality is exact,
        so a sum of run-time values compared with `≡` to the literal
        0.3 is false.

## Grammar

```ebnf
base_type ::= hole_type | function_type | param_int_type | param_float_type | param_decimal_type | param_bits_type | bounded_text_type | width_type_sugar | ratio_type | failable_promissum_type | qualified_type type_arguments?
```

## Example

```fab
import from "norma:console"

main {
    let float value ← -3.75
    let float absolutus ← value.abs()
    let float signum ← value.sign()
    let float minor ← value.minimum(2.5)
    let float maior ← value.maximum(2.5)
    console.out ⇇ "§ § § §\n"(absolutus, signum, minor, maior)
}
```

See also: [`int`](int.md), [`↦`](conversion.md).

Fetch list: https://faberlang.dev/agents/index.md
