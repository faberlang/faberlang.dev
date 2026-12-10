# tensor

tensor<T, Figura> declaration shell with a rank-0 `empty` shape.

**Term** `tensor` · **Kind** `type` · **Category** `tensor`

## Syntax

```
tensor<T, Figura> | tensor<T, []>
```

## Model

`tensor<T, S>` is a dense array of elements of type T whose shape S
lists one extent per axis, [d_1, …, d_r] with rank r. It holds

```text

  ∏_{k=1}^{r} d_k

```

elements, and `length()` reports that count; the empty product makes the
rank-zero shape `[]` hold exactly one element, which is why the example
prints `1`. A tensor is an aliasing container: binding it to a
`mut` name shares the storage, and `copy` makes an independent
tensor. `tf32[2, 3]` is the sugar for `tensor<f32, [2, 3]>`.

## Recommended Patterns

  - Always write the shape: `tensor<f32, [2, 3]>`, or the sugar
        `tf32[2, 3]`.
  - Pass tensors through functions with their full type so shape and rank
        are checked at the call.
  - Take `copy t` when an independent tensor is meant, since an
        unmarked `mut` bind shares the storage.

## Common Mistakes

  - **Leaving out the shape (`E0249`):** `tensor<f32>`
        is refused; a tensor type needs its shape.
  - **Binding a `let` tensor to a `mut` name
        (`E1662`):** read-only is deep; write `mut u ← copy t`.
  - **Mistaking it for a register vector:** a `tensor` aliases
        on bind, while a `vector` copies.

## Grammar

```ebnf
qualified_type ::= type_head ('.' IDENTIFIER)*
type_arguments ::= '<' type_argument (',' type_argument)* '>'
shape_suffix ::= '[' figura_list? ']'
```

## Example

```fab
import from "norma:console"

fn identity(tensor<f32, []> value) → tensor<f32, []> {
    return value
}

main {
    let tensor<f32, []> empty ← empty
    let tensor<f32, []> roundtrip ← identity(empty)
    console.out ⇇ "§\n"(roundtrip.length())
}
```

See also: [`tensor`](tensor.md), [`list`](list.md).

Fetch list: https://faberlang.org/agents/index.md
