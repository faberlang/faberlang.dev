# axis

A size-generic kernel reduces along an axis of a tensor whose extents are fixed per instantiation.

**Term** `axis` · **Kind** `keyword` · **Category** `kernel`

## Syntax

```
tensor.sum(axis dimension)
```

## Model

A tensor of shape [R, C] is a rectangular array x_{rc}. Reducing along an
axis deletes that axis from the shape and folds the entries that agree on the
other coordinate with one operation ⊕ (`sum`, `max` or
`min`):

```text

  y_r = ⊕_{c} x_{rc} ∈ [R]   (`axis 1`),
    
  z_c = ⊕_{r} x_{rc} ∈ [C]   (`axis 0`).

```

For the 2 × 3 grid with rows (1, 2, 3) and (4, 5, 6) the row sums
are (6, 15) and the column sums are (5, 7, 9). The axis fixes the result's
shape, so it must be a literal or constant known while compiling.

`<size R, size C>` turns the two extents into parameters of the kernel.
Each call binds them from the shape of its argument, and a name used twice is
an equality constraint. One body therefore serves a 2 × 3 and a
3 × 2 grid, and each instantiation sees fixed extents. `axis` is
also a marker word, like `mut`: a parameter declared `axis` is
passed as `axis 1`.

## Recommended Patterns

  - Make the reduction the whole `return` of a kernel and write the
        result shape from the input extents: `→ tensor<f32, [R]>`
        for `axis 1`, `→ tensor<f32, [C]>` for `axis 0`.
  - Mark the kernels the host launches `@ public`; an unmarked
        kernel is a private helper for other kernels, and calling it from host
        code is refused (`E0683`).
  - Run it with `faber run --device cpu`. At the time of writing
        Metal declines a kernel whose body is an axis reduction with
        `E_DEVICE_UNSUPPORTED` (reported under `E0478`) rather
        than running it somewhere else.

## Common Mistakes

  - **A run-time axis (`E0839`):** `xs.sum(axis k)`
        with a variable `k` is refused, because the result shape depends
        on it. Write `axis 1` or a constant.
  - **An axis the tensor does not have (`E0840`,
        `E0841`):** `axis 2` on a rank-2 tensor is out of range,
        and a rank-1 tensor takes no axis reduction; write
        `xs.sum()` for the whole sum.
  - **Two extents under one size name (`E0825`,
        `E0899`):** a kernel whose signature repeats `N` refuses
        a call with a length-3 and a length-4 tensor.
  - **Mixing up the marker (`E1547`, `E1548`):** an
        argument for an `axis` parameter must be written
        `axis 1`, and the marker on an ordinary parameter is refused.

## Grammar

```ebnf
argument ::= template_argument | (call_marker | 'axis')? 'spread'? expression
parameter ::= 'rest'? 'axis'? type_annotation name_slot ('as' IDENTIFIER)? ('coalesce' expression)?
kernel_decl ::= annotation* 'kernel' IDENTIFIER generic_params? '(' param_list ')' func_modifier* kernel_mode? return_clause? alternate_exit_clause? statement_body
generic_params ::= '<' (type_param_list (',' size_param_list)? (',' policy_param_list)? | size_param_list (',' policy_param_list)? | policy_param_list) '>'
```

## Example

```fab
import from "norma:console"

@ public
kernel row_sums<size R, size C>(tensor<f32, [R, C]> xs) → tensor<f32, [R]> {
    return xs.sum(axis 1)
}

@ public
kernel col_sums<size R, size C>(tensor<f32, [R, C]> xs) → tensor<f32, [C]> {
    return xs.sum(axis 0)
}

@ public
kernel row_maxs<size R, size C>(tensor<f32, [R, C]> xs) → tensor<f32, [R]> {
    return xs.max(axis 1)
}

@ public
kernel col_mins<size R, size C>(tensor<f32, [R, C]> xs) → tensor<f32, [C]> {
    return xs.min(axis 0)
}

main {
    let list<f32> flat ← [1.0, 2.0, 3.0, 4.0, 5.0, 6.0]
    let tensor<f32, [2, 3]> grid_a ← flat ↦ tensor<f32, [2, 3]>
    console.out ⇇ "§\n"(row_sums(grid_a))
    console.out ⇇ "§\n"(col_sums(grid_a))
    console.out ⇇ "§\n"(row_maxs(grid_a))
    console.out ⇇ "§\n"(col_mins(grid_a))

    let tensor<f32, [3, 2]> grid_b ← flat ↦ tensor<f32, [3, 2]>
    console.out ⇇ "§\n"(row_sums(grid_b))
}
```

See also: [`tensor`](tensor.md).

Fetch list: https://faberlang.org/agents/index.md
