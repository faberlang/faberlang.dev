# unknown

Primitive types `bool`, `void`, and `unknown`.

**Term** `unknown` · **Kind** `keyword` · **Category** `type`

## Syntax

```
bool | void | unknown
```

## Model

Three primitive types sit at the edges of the type lattice. `bool` is the
two-element set {`false`, `true`} and the type a condition
requires. `void` is the result of a call evaluated only for its effect: it
carries no value to bind. `unknown` (also spelled `any`, and
`object`) is the top type ⊤: every value inhabits it, and because it
says nothing about the value the checker stops tracking one, which it reports as
a warning (`W0023`). To use such a value you test it, as in
`value ⊨ none`, or convert it, as in `value ↦ int ⊥ 0`.

## Recommended Patterns

  - Use `bool` for flags and conditions, and compare explicitly:
        `if value ≡ true`.
  - Mark a function that only acts with `→ void`, or omit the return
        clause.
  - Keep `unknown` at a boundary and convert it to a concrete type
        once, with a fallback.

## Common Mistakes

  - **Using an `unknown` value as a concrete one
        (`E1208`, `E1040`):** `value + 1` is not numeric,
        and returning the value as an `int` does not match the
        signature.
  - **Expecting truthiness (`E0877`):** `if n` with an
        `int` is refused; write `n ≢ 0`.
  - **Comparing across types (`E0872`):**
        `flag ≡ 1` compares a `bool` with an `int`;
        equality needs identical types.
  - **Treating `unknown` as a free pass:** a program that is
        full of it has lost the checking the other types provide; the warning
        is the reminder.

## Grammar

```ebnf
base_type ::= hole_type | function_type | param_int_type | param_float_type | param_decimal_type | param_bits_type | bounded_text_type | width_type_sugar | ratio_type | failable_promissum_type | qualified_type type_arguments?
```

## Example

```fab
import from "norma:console"

fn ping() → void {
    console.out ⇇ "§\n"("primitiva smoke")
}

fn describe(any value) → string {
    if value ⊨ none then return "nihil est"

    return "aliud est"
}

fn describe_boolean(bool value) → string {
    if value ≡ true then return "verum est"

    return "aliud est"
}

main {
    ping()
    console.out ⇇ "§\n"(describe(null))
    console.out ⇇ "§\n"(describe_boolean(true))
    console.out ⇇ "§\n"(describe(42))
}
```

See also: [`true`](true.md), [`false`](false.md), [`fn`](fn.md), [`∷`](ascription.md), [`void`](void.md).

Fetch list: https://faberlang.org/agents/index.md
