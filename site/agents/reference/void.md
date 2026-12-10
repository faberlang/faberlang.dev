# void

Primitive no-value return type.

**Term** `void` · **Kind** `keyword` · **Category** `type` · **Also** `unit`

## Syntax

```
void
```

## Model

`void` is the result type of a function evaluated only for its effect:
it returns control and no value, the terminal object 1 of the
types, so there is nothing to bind or inspect. A function written
`→ void`, or with no return clause at all, may end normally or use a bare
`return` to leave early. `void` is not `none`: `none`
is the absent member of a nullable union and `null` is its value, while
`void` has no value.

## Recommended Patterns

  - Declare an effectful helper as `fn log(string message) → void`.
  - Leave a `void` function early with a bare `return`.
  - Call it as a statement, `log("done")`.

## Common Mistakes

  - **Returning a value (`E1040`):** `return 1`, or
        `return null`, in a `void` function does not match its
        signature.
  - **Binding the result (`E0900`):**
        `let int x ← log("a")` has no value to store.
  - **Confusing it with the empty collection (`E1339`):**
        `empty` is the initializer for a typed collection, not a void
        value; `let _ z ← empty` has no declared type to take.

## Grammar

```ebnf
base_type ::= hole_type | function_type | param_int_type | param_float_type | param_decimal_type | param_bits_type | bounded_text_type | width_type_sugar | ratio_type | failable_promissum_type | qualified_type type_arguments?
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

Fetch list: https://faberlang.dev/agents/index.md
