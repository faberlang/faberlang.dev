# int

Primitive integer number type.

**Term** `int` · **Kind** `keyword` · **Category** `type` · **Also** `integer`

## Syntax

```
int
```

## Model

`int` is the host integer, the signed 64-bit interval, and the sized
forms `signed[W]` and `unsigned[W]` are its parameterized family.
Integer expressions are exact: the host computes over Z with the
smallest container that holds the result, and the cell that stores the value
applies its policy once. The methods are the ordinary functions on
Z: `abs()` is |x|, `sign()` is
sgn(x) ∈ {-1, 0, 1}, and `minimum` and
`maximum` are the meet and join of the order. Because the result is exact
it can exceed the argument's own width, so `abs()` of an `i8` holding
-128 is 128, and storing that into an `i8` traps at the store, not
inside `abs`. Division follows the same exactness: `/` floors
(`-7 / 2` is -4), `%` takes the divisor's sign, and true
division is `÷`.

## Recommended Patterns

  - Call the methods on the value: `value.abs()`,
        `value.sign()`, `value.minimum(3)`,
        `value.maximum(3)`.
  - Clamp with a pair: `x.maximum(lo).minimum(hi)`.
  - Store an intermediate in an inferred or wider destination when it may
        outgrow the operand's width.

## Common Mistakes

  - **Using other languages' names (`E0547`):**
        `.signum()` and `.min()` do not exist; the spellings are
        `sign()` and `minimum()`.
  - **Mixing a float into an integer method (`E0825`):**
        `value.minimum(2.5)` on an `int` is an argument type
        mismatch.
  - **Storing a true quotient in an integer (`E0877`):**
        `let int h ← -7 ÷ 2` holds -3.5 before the store, and an
        `int` cannot take it.
  - **Forgetting the store check:** `abs()` of the lowest
        value is exact, but a destination of the same width cannot hold it and
        the store fails at run time.

## Grammar

```ebnf
base_type ::= hole_type | function_type | param_int_type | param_float_type | param_decimal_type | param_bits_type | bounded_text_type | width_type_sugar | ratio_type | failable_promissum_type | qualified_type type_arguments?
```

## Example

```fab
import from "norma:console"

main {
    let int value ← -7
    let int absolutus ← value.abs()
    let int signum ← value.sign()
    let int minor ← value.minimum(3)
    let int maior ← value.maximum(3)
    console.out ⇇ "§ § § §\n"(absolutus, signum, minor, maior)
}
```

See also: [`float`](float.md), [`↦`](conversion.md).

Fetch list: https://faberlang.org/agents/index.md
