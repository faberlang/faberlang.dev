# vector

vector type declarations: long form and vf32 sugar.

**Term** `vector` · **Kind** `type` · **Category** `vector`

## Syntax

```
vector<T, [N]> | vf32[N]
```

## Model

`vector<T, [N]>` is a fixed-width register value: an element of
T^{N} whose width N is part of its type. Being a value, it is copied on
every bind, so changing a copy never changes the original, and it admits no
`ref`. That separates it from `tensor<T, S>`, which is an
aliasing container. The sugar `vf32[N]` is
`vector<f32, [N]>`, and a vector literal must supply exactly N
elements.

## Recommended Patterns

  - Use the sugar `vf32[4]` in signatures and the long form
        `vector<f32, [4]>` in conversions.
  - Build one from a list literal with
        `[1.0, 2.0, 3.0, 4.0] ↦ vector<f32, [4]>`.
  - Pick `tensor` for data that is large or shared, and
        `vector` for small fixed-width values.

## Common Mistakes

  - **Leaving out the width (`E0263`):** `vector<f32>`
        is refused.
  - **Supplying the wrong number of elements (`E1322`):** a
        three-element literal converted to `vector<f32, [4]>` is
        refused.
  - **Taking a `ref` of a vector (`E0739`):** a
        register value takes no access marker.
  - **Mixing it with a tensor (`E0877`):** binding a
        `vf32[4]` to a `tf32[4]` is a type mismatch; convert
        explicitly.

## Grammar

```ebnf
qualified_type ::= type_head ('.' IDENTIFIER)*
type_arguments ::= '<' type_argument (',' type_argument)* '>'
width_type_sugar ::= WIDTH_MARKER | COMPLEX_WIDTH_SUGAR | LISTA_WIDTH_SUGAR | (TENSOR_WIDTH_SUGAR | SPARSA_WIDTH_SUGAR | VECTOR_WIDTH_SUGAR) shape_suffix? | MATRIX_WIDTH_SUGAR shape_suffix
shape_suffix ::= '[' figura_list? ']'
```

## Example

```fab
fn takes(vector<f32, [4]> v, vf32[4] w) → int {
    return 0
}

fn declSmoke() → int {
    return 0
}
```

Fetch list: https://faberlang.dev/agents/index.md
