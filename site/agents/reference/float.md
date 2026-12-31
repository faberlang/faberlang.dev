# float

Binary floating-point values and their operations.

**Term** `float` · **Kind** `keyword` · **Category** `type`

## Syntax

```
float | f16 | bf16 | f32 | f64 | float[S, E, M]
```

## Usage

Floating-point values have finite precision. Use `value.abs()`, `value.sign()` and `value.minimum(other)` for magnitude, sign and minimum. Use `x.approx(y, tolerance)` to specify a comparison tolerance explicitly. The methods `finite()`, `infinite()` and `nan()` test the classification of a value. Converting to an integer requires a rounding policy, such as `via floor`.

## Grammar

```ebnf
base_type ::= hole_type | function_type | param_int_type | param_float_type | param_decimal_type | param_bits_type | bounded_text_type | width_type_sugar | ratio_type | punctum_type | 'size' | 'stream' '<' type_annotation alternate_exit_clause? '>' | failable_promissum_type | qualified_type type_arguments?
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

See also: [`numerus`](numerus.md), [`↦`](conversion.md).

Fetch list: https://faberlang.org/agents/index.md
