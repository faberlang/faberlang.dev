# void

The result type of an operation performed for its effect.

**Term** `void` · **Kind** `keyword` · **Category** `type` · **Also** `unit`

## Syntax

```
void
```

## Usage

The unit value of `void` is `pass`. A function that returns `void` may end normally or use a bare `return`. A handler can discard a recoverable failure with `⊥ pass` when the successful operation also returns `void`. The type `none` and the value `null` instead represent absence.

## Grammar

```ebnf
base_type ::= hole_type | function_type | param_int_type | param_float_type | param_decimal_type | param_bits_type | bounded_text_type | width_type_sugar | ratio_type | punctum_type | 'size' | 'stream' '<' type_annotation alternate_exit_clause? '>' | failable_promissum_type | qualified_type type_arguments?
```

## Example

```fab
import from "norma:console"

fn log(string message) → void {
    console.out ⇇ "§\n"(message)
}

main {
    log("vacuum smoke")
}
```

See also: [`fn`](fn.md), [`return`](return.md).

Fetch list: https://faberlang.org/agents/index.md
