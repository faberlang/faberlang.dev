# Tensors

A tensor or matrix folds to a value with `reduce via` (`sum`, `product`, `max`,
`min`, `argmax`, `argmin`, `all`, `any`, `count`, `first`) or with the prefix
reduction glyphs **`∑`**, **`∏`**, **`∀`**, and **`∃`**. Use **`↤`** to
convert a list literal into a typed tensor without repeating the tensor type.

```faber locale=en
import from "faber:console"

fn total(tf32[4] a) → f32 {
    return reduce via product from a
}

fn double_sum(tf32[4] a) → f32 {
    return ∑ from a at [i] let x ∴ 2.0 * x
}

fn all_positive(tf32[4] a) → bool {
    return ∀ from a at [i] let x ∴ x ≻ 0.0
}

fn count_big(tf32[4] a) → signed {
    return reduce via count from a at [i] let s { return s ≻ 2.0 }
}

main {
    let tf32[4] a ↤ [3.0, 1.0, 3.0, 2.0]
    console.print("§ § § §"(total(a), double_sum(a), all_positive(a), count_big(a)))
}
```

## `reduce via first` and carried-state `reduce … carry`

`reduce via first` selects the first matching element in row-major order and
always returns `T ∪ none` (lists use `xs.find(pred)` instead).

For general folds with early exit, **`reduce <head> carry <init> as <acc>`**
threads an immutable accumulator through every iteration; each path ends with
`return <next>` or `stop` (which terminates immediately with the last accepted
state):

```faber locale=en
import from "faber:console"

fn pick(tf32[3] xs) → f32 ∪ none {
    return reduce via first from xs let x { return x ≻ 2.0 }
}

fn sum_until_six() → signed {
    return reduce exclusive 10 carry 0 as acc let i {
        if acc ≽ 6 {
            stop
        }
        return acc + i
    }
}

main {
    let tf32[3] xs ↤ [1.0, 5.0, 3.0]
    console.print("§ §"(pick(xs), sum_until_six()))
}
```

## Shaped comparisons (`⊏ ⊑ ⊐ ⊒`) and in-place copy (`⇇`)

Numeric `tensor`, `vector`, and `matrix` values support fused all-element
boolean comparisons `⊏` (`below`), `⊑` (`beloweq`), `⊐` (`above`), and `⊒`
(`aboveeq`) without allocating a mask buffer.

Use **`dst ⇇ src`** to write values in place into existing writable tensor
storage (`←` only rebinds a host name and is `E1561` on a `mut` kernel tensor
parameter):

```faber locale=en
import from "faber:console"

main {
    let tf32[3] a ↤ [1.0, 2.0, 3.0]
    let tf32[3] b ↤ [2.0, 3.0, 4.0]
    mut tf32[3] dst ← tf32[3] {}
    dst ⇇ a
    console.print("§ § §"(a ⊏ b, a ⊑ dst, dst))
}
```

## Grouped reductions (`per`), `scan via`, and `.edge<via …>()`

`per key` groups reduction terms into buckets and returns a result tensor.
`scan via` keeps the running prefix value at every position inside a `kernel`
with `thread lane`. In the example, `order desc` visits each group in descending index order and `total exclusive` omits the current element from its prefix. Shifted stencil views
declare their boundary rule with
`.edge<via clamp>()`, `.edge<via reflect>()`, or `.edge<via wrap>()` (save as `scan.fab`):

```faber locale=en
import from "faber:console"

fn per_bucket(tf32[6] weights, tensor<signed, [6]> rows) → tf32[3] {
    return reduce via sum from weights at [i] per rows[i] let s { return s }
}

@ public
kernel running(tf32[8] xs) → tf32[8] {
    return scan via sum total exclusive from xs at [i] per i % 2 order desc thread lane let v { return v }
}

main {
    let tf32[6] weights ↤ [1.0, 2.0, 3.0, 4.0, 5.0, 6.0]
    let tensor<signed, [6]> rows ↤ [0, 0, 1, 1, 0, 1]
    let tf32[8] xs ↤ [1.0, 2.0, 3.0, 4.0, 1.0, 2.0, 3.0, 4.0]
    let tf32[3] base ↤ [1.0, 2.0, 3.0]
    let tf32[3] clamped ← base.shift([1]).edge<via clamp>()
    console.print("§ § §"(per_bucket(weights, rows), running(xs), clamped.flatten()))
}
```

Run on CPU (pass `--device cpu` on hosts without a supported GPU):

```sh
faber run --device cpu scan.fab
```

Static-axis gathers and ordered scatters lower to device plans; scatter-add
accepts signed or unsigned IDs, with ID validation and ordered updates. Lazy
block-scaled weights are supported for validated rank-two contractions,
including transposed weights and weights on either side of `⋅`. Cross-entropy
accepts rank-one `i32` or `u32` class IDs, optionally with weights, subject to
its rank, type, batch, weight, and alias checks. Cached attention accepts
runtime cursor and scale arguments, including basic arithmetic scales in fused
kernels; cursor types are checked.

Next: https://faberlang.org/agents/device.md

Fetch list: https://faberlang.org/agents/index.md
