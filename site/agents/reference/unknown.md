# unknown

Explicit dynamic types lose static type information.

**Term** `unknown` · **Kind** `keyword` · **Category** `type`

## Syntax

```
unknown | any | object
```

## Usage

A parameter declared `any` can receive values of different types. Use `⊨` to inspect the type at runtime. An explicit unknown annotation produces W0023. Use a finite union when the alternatives are known.

## Grammar

```ebnf
base_type ::= hole_type | function_type | param_int_type | param_float_type | param_decimal_type | param_bits_type | bounded_text_type | width_type_sugar | ratio_type | punctum_type | 'size' | 'stream' '<' type_annotation alternate_exit_clause? '>' | failable_promissum_type | qualified_type type_arguments?
```

## Example

Expected warning W0023. This example deliberately declares a parameter with an unknown type.

```fab
@ public
fn is_absent(any value) → bool {
    return value ⊨ none
}

main {
    assert is_absent(null)
    assert ¬ is_absent(42)
}
```

See also: [`true`](true.md), [`false`](false.md), [`fn`](fn.md), [`∷`](ascription.md), [`void`](void.md).

Fetch list: https://faberlang.org/agents/index.md
