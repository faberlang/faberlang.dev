# bool

Boolean values are true or false.

**Term** `bool` · **Kind** `keyword` · **Category** `type`

## Syntax

```
bool
```

## Usage

A Boolean is either `true` or `false`. A condition requires a Boolean. Use `≡` to compare values, `¬` for negation, and `and` or `or` for short-circuit evaluation.

## Grammar

```ebnf
base_type ::= hole_type | function_type | param_int_type | param_float_type | param_decimal_type | param_bits_type | bounded_text_type | width_type_sugar | ratio_type | punctum_type | 'size' | 'stream' '<' type_annotation alternate_exit_clause? '>' | failable_promissum_type | qualified_type type_arguments?
```

## Example

```fab
import from "norma:console"

fn ping() → void {
    console.out ⇇ "§\n"("primitiva smoke")
}

fn describe(signed ∪ none value) → string {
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
