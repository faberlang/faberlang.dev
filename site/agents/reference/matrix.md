# matrix

matrix<T, [R, C]> is a register-class type distinct from tensor.

**Term** `matrix` · **Kind** `type` · **Category** `device`

## Syntax

```
matrix<T, [R, C]> | mf32[R, C]
```

## Model

`matrix<T, [R, C]>` is a fixed R × C block of numbers,
M ∈ T^{R × C}, with both extents literal. It is a register-class
value: the whole matrix is copied on every bind and store, so the markers
markers such as `copy` are refused. It is a different type from
`tensor<T, [R, C]>`, a buffer-backed collection of any rank, and a
tensor is not accepted where a matrix is declared. `mf32[R, C]` is the sugar for
`matrix<f32, [R, C]>`, and `mf32[2, 2] {}` is the zero matrix.
Element-wise `left.added(right)` requires equal shapes.

On the host a matrix is an ordinary value. A kernel that builds one inside a
lane loop is not launched: the CPU device and Metal both decline it by name
(`E_DEVICE_UNSUPPORTED`, an aggregate construction). The exemplum is
check-only.

## Recommended Patterns

  - Use `matrix` for small fixed blocks and `tensor` for data
        whose size comes from the input.
  - Prefer the sugar `mf32[2, 2]` in signatures and `{}`
        for the zero value.
  - Pass matrices by value; no access marker is needed or allowed.

## Common Mistakes

  - **A shape that is not two-dimensional:** a bare
        `matrix<f32>` is a parse error (`E0195`), and
        `[2]` or `[2, 2, 2]` is `E0661`.
  - **Treating it as a tensor (`E0877`):** returning a
        `tensor<f32, [2, 2]>` where a `matrix` is declared is
        refused, and tensor methods such as `rank` do not exist on a
        matrix (`E0547`).
  - **Adding unequal shapes (`E0899`, `E0825`):**
        `mf32[2, 2]` with `mf32[2, 3]` is refused.
  - **Using an access marker (`E0739`):**
        `copy a` on a matrix is refused; it already copies.

## Grammar

```ebnf
width_type_sugar ::= WIDTH_MARKER | COMPLEX_WIDTH_SUGAR | LISTA_WIDTH_SUGAR | (TENSOR_WIDTH_SUGAR | SPARSA_WIDTH_SUGAR | VECTOR_WIDTH_SUGAR) shape_suffix? | MATRIX_WIDTH_SUGAR shape_suffix
MATRIX_WIDTH_SUGAR ::=
shape_suffix ::= '[' figura_list? ']'
type_arguments ::= '<' type_argument (',' type_argument)* '>'
```

## Example

```fab
fn keep_matrix(matrix<f32, [2, 2]> m) → matrix<f32, [2, 2]> {
    return m
}

fn add_matrix(mf32[2, 2] left, mf32[2, 2] right) → mf32[2, 2] {
    return left.added(right)
}
```

See also: [`tensor`](tensor.md), [`vector`](vector.md), [`f16`](f16.md).

Fetch list: https://faberlang.dev/agents/index.md
