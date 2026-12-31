# none

The absent-member type: `none` is the type, `null` is its value.

**Term** `none` · **Kind** `type` · **Category** `logic`

## Syntax

```
T ∪ none | null
```

## Model

`none` (Latin `nihil`) is the type with exactly one inhabitant,
and `null` (Latin `nulla`) is that inhabitant. In a nullable union
$`T \sqcup \mathbf{1}`$, written `T ∪ none`, the unit type is the
*absent* summand. The two words live in different worlds: `none`
appears where a type is expected and is never a value, and `null`
appears where a value is expected and is never a type. A variable can be of type
`none` itself, as in `let none nothing ← null`, which prints as
`none`. The test `x ⊨ none` checks the type, and a value literal
cannot stand on the right of `⊨`.

## Recommended Patterns

- Write the nullable type as `T ∪ none` and the value as
  `null`.
- Test the type with `⊨ none` and `⊭ none`.
- Write `none` only in type positions.

## Common Mistakes

- **Using `none` as a value (`E0409`):**
  `let signed ∪ none a ← none`; the value is `null`.
- **Using `null` as a type (`E0427`):**
  `signed ∪ null`; the union is `T ∪ none`.
- **Testing against the value (`E0420`):**
  `x ⊨ null` tests types, and `null` is a value; compare
  a value with `x ≡ null`, or test the type with
  `x ⊨ none`.
- **Using the `?` suffix (`E0428`):** `signed?` is
  replaced by `signed ∪ none`.

## Grammar

```ebnf
base_type ::= hole_type | function_type | param_int_type | param_float_type | param_decimal_type | param_bits_type | bounded_text_type | width_type_sugar | ratio_type | punctum_type | 'size' | 'stream' '<' type_annotation alternate_exit_clause? '>' | failable_promissum_type | qualified_type type_arguments?
```

## Example

```fab
import from "norma:console"

main {
    let none nothing ← null
    console.out ⇇ "§\n"(nothing)
}
```

See also: [`∪`](cup.md), [`optional`](optional.md), [`null`](null.md).

Fetch list: https://faberlang.org/agents/index.md
