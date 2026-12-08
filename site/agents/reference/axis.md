# axis

A size-generic kernel reduces along an axis of a tensor whose extents are fixed per instantiation.

**Term** `axis` · **Section** KEYWORDS

## Syntax

```
tensor.sum(axis dimension)
```

## Example

```fab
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
    print row_sums(grid_a)
    print col_sums(grid_a)
    print row_maxs(grid_a)
    print col_mins(grid_a)

    let tensor<f32, [3, 2]> grid_b ← flat ↦ tensor<f32, [3, 2]>
    print row_sums(grid_b)
}
```

See also: [`tensor`](tensor.md).

Fetch list: https://faberlang.dev/agents/index.md
