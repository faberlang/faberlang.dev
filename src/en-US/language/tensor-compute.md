+++
title = "Tensor computation"
section = "language"
order = 8
sources = []
+++

*Reductions, carried folds, ordered scans, tensor algebra, edge policies, kernels, and device regions.*

A tensor, matrix, or range folds to a value with `reduce via` (or a carried
state with `reduce … carry`), and to a tensor of running values with `scan via`.
A `kernel` is a function compiled through the device-neutral kernel IR
(`radix-kir`) for CPU workers or GPUs. The device blocks `do batch`,
`do device`, and `do eligible` control fault delivery and device admission.

Host examples run directly with `faber run` (`clif-jit`). Kernel examples run
on a chosen device route: `--device cpu`, `--device metal`, `--device cuda`, or
`--device amd` (plus `--device interpreter` only in source builds compiled with
`--features interpreter`; official release binaries omit the MIR interpreter).
Pass `--safe` to clamp every kernel to the default tier and `--deterministic`
to disable FMA contraction and reduction reordering.

Static-axis gathers and ordered scatters lower to typed KIR plans; scatter-add
accepts signed or unsigned IDs, with shared ID validation and ordered update
handling. Supported lazy block-scaled rank-two contractions retain their scaled
operand through lowering, including transposed weights and weights on either
side of `⋅`. Cross-entropy accepts rank-one `i32` or `u32` class IDs and
optional weights, subject to the existing rank, type, batch, weight, and alias
checks. Cached attention accepts runtime cursor and scale arguments, including
basic arithmetic scales in fused kernels; cursor types are checked. Ordered
loops require a combine; ordered collectives are refused until their execution
schedule is available. Reverse-mode differentiation of tensor permutations
applies the inverse axis map to the cotangent, including for composed views.

Device tensor views support signed and unsigned 16-bit cells. Lane kernels
support OCP float bitcasts and widening, and half-precision fused multiply-add
on CPU, Metal, and PTX; bfloat fused multiply-add remains unsupported.
Eligible rank-one pipelines can use smaller slabs and proven local halos;
elementwise output writes can be partitioned when proven safe, while
read-modify-write expressions keep the conservative fallback. Vector loads
likewise require proven alignment or other applicable safety facts, with scalar
fallbacks and tails. Aligned lane-tiled read windows also require proven
non-wrapping address arithmetic. Elementwise window addressing, slab origins,
and fault lane arbitration support 64-bit indices; reshape shape literals are
accepted by kernel legality checks.

## Reductions and math glyphs {#reduce}

`reduce via <op> from <source>` folds every element into one value. The
operators are `sum`, `product`, `max`, `min`, `argmax`, `argmin`, `all`, `any`,
`count`, and `first`. `sum`, `product`, `max`, and `min` need no body; `count`,
`all`, `any`, and `first` take a predicate body (`let s { return … }` or
`let s ∴ …`). `at [i]` binds coordinates, and written/implied ranges (`exclusive N`,
`inclusive N`, `range a ‥ b`) work as reduction sources too.

Mathematical reduction glyphs `∑`, `∏`, `∀`, and `∃` provide compact spellings
for `sum`, `product`, `all`, and `any`.

```faber locale=en
import from "norma:console"

fn total(tf32[4] a) → f32 {
    return reduce via product from a
}

fn big(tf32[4] a) → int {
    return reduce via count from a at [i] let s { return s ≻ 2.0 }
}

fn triangle(int n) → int {
    return reduce via sum inclusive n let k { return k }
}

main {
    let tf32[4] a ↤ [3.0, 1.0, 3.0, 2.0]
    console.out ⇇ "§ § §\n"(total(a), big(a), triangle(5))
}
```

This prints `18.0 2 15`. Generic functions can also forward a `<via V>` policy
parameter directly into `reduce via V` or `scan via V` (writing the expected
result type explicitly, `E1791` when omitted).

### Carried-state reductions — `reduce … carry` / `stop` {#carry}

When a fold needs custom accumulator state or early termination, write
`reduce <head> carry <init> as <state> [let <binders>] { … }`:

- Every path returns the next state with `return <next>`, or terminates early
  with `stop` (returning the last accepted state).
- Empty sources return `<init>`.
- Bodies stay pure (host I/O and outer writes are refused with `E0992`, while
  pure static helper calls are admitted).

```faber locale=en
import from "norma:console"

fn sum_until_negative(list<int> xs) → int {
    return reduce from xs carry 0 as acc let x {
        if x ≺ 0 then stop
        return acc + x
    }
}

main {
    console.print("§"(sum_until_negative([4, 5, -1, 100])))
}
```

This prints `9`.

### First match {#first}

`reduce via first` selects the first element (in row-major or range order) for
which the predicate holds. The result is always `T ∪ none`:

```faber locale=en
import from "norma:console"

fn pick(tf32[3] xs) → f32 ∪ none {
    return reduce via first from xs let x { return x ≻ 2.0 }
}

fn pick_cell(tf32[2, 2] m) → f32 ∪ none {
    return reduce via first from m at [i, j] let x { return x ≻ 1.0 }
}

main {
    let tf32[3] xs ↤ [1.0, 5.0, 3.0]
    let tf32[3] low ↤ [1.0, 0.5, 2.0]
    let tf32[2, 2] m ↤ [[0.5, 2.0], [3.0, 4.0]]
    console.out ⇇ "§ § §\n"(pick(xs), pick(low), pick_cell(m))
}
```

This prints `5.0 none 2.0`. The predicate evaluates over every element (first
live in order, not short-circuiting). For short-circuiting search on a `list<T>`,
use `xs.find(pred)` or `xs.position(pred)`.

## Grouped reductions {#per}

`per key` groups terms into buckets and returns a result tensor whose shape is
given by the destination type:

```faber locale=en
import from "norma:console"

fn per_bucket(tf32[6] weights, tensor<int, [6]> rows) → tf32[3] {
    return reduce via sum from weights at [i] per rows[i] let s { return s }
}

fn per_cell(tf32[2, 2, 3] cube) → tf32[2, 2] {
    return reduce via sum from cube at [i, j, k] per [i, j] let s { return s }
}

main {
    let tf32[6] weights ↤ [1.0, 2.0, 3.0, 4.0, 5.0, 6.0]
    let tensor<int, [6]> rows ↤ [0, 0, 1, 1, 0, 1]
    let tf32[2, 2, 3] cube ↤ [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0, 11.0, 12.0]
    console.out ⇇ "§\n§\n"(per_bucket(weights, rows), per_cell(cube))
}
```

Empty buckets keep the operator identity (`0.0` for `sum`, `0` for `count`);
grouped `max`/`min` require a `coalesce` identity (`E1006`), and grouped
`argmax`/`argmin` return optional winning coordinates per bucket (`coalesce each v`
fills empty buckets in the same pass).

## Tensor algebra and all-element comparisons {#algebra}

Numeric `tensor`, `vector`, and `matrix` values support dedicated algebra and
comparison glyphs:

- **Algebra:** inner product / matrix multiplication `a ⋅ b`, outer product
  `a ⊗ b`, Hadamard product/division `a ⊙ b` / `a ⊘ b`, 3D cross product
  `a × b`, and rank-2 postfix transpose `m ⊺`.
- **Shaped all-element comparisons (`⊏ ⊑ ⊐ ⊒`):** return a single scalar `bool`
  via a fused boolean reduction without allocating an intermediate mask buffer
  (`a ⊏ b` / `a.below(b)`, `a ⊑ b` / `a.beloweq(b)`, `a ⊐ b` / `a.above(b)`,
  `a ⊒ b` / `a.aboveeq(b)`). Any `NaN` makes all four return `false`; empty
  shapes return `true`. Elementwise mask comparisons keep `≺ ≼ ≻ ≽` and
  `.eq()` / `.neq()`.

```faber locale=en
import from "norma:console"

main {
    let tf32[2, 2] a ↤ [[1.0, 2.0], [3.0, 4.0]]
    let tf32[2, 2] b ↤ [[2.0, 3.0], [4.0, 5.0]]
    let tf32[2, 2] prod ← a ⋅ b
    let tf32[2, 2] trans ← a ⊺
    let bool strictly_below ← a ⊏ b
    console.out ⇇ "§ § §\n"(prod, trans, strictly_below)
}
```

## Ordered scans {#scan}

`scan via <op>` keeps the running prefix value at every position in a result
tensor of the same shape as the source. `scan … thread` is admitted only inside
a [kernel](#kernel); using it outside a kernel is `E1051`.

```faber locale=en
import from "norma:console"

@ public
kernel running(tf32[8] xs) → tf32[8] {
    return scan via sum from xs at [i] thread lane let v { return v }
}

@ public
kernel before(tf32[8] xs) → tf32[8] {
    return scan via sum total exclusive from xs at [i] thread lane let v { return v }
}

@ public
kernel by_parity(tf32[8] xs) → tf32[8] {
    return scan via sum from xs at [i] per i % 2 order desc thread lane let v { return v }
}

main {
    let tf32[8] xs ↤ [1.0, 2.0, 3.0, 4.0, 1.0, 2.0, 3.0, 4.0]
    console.out ⇇ "§\n§\n§\n"(running(xs), before(xs), by_parity(xs))
}
```

With `faber run --device cpu` this prints:

```text
[1.0, 3.0, 6.0, 10.0, 11.0, 13.0, 16.0, 20.0]
[0.0, 1.0, 3.0, 6.0, 10.0, 11.0, 13.0, 16.0]
[8.0, 12.0, 7.0, 10.0, 4.0, 6.0, 3.0, 4.0]
```

Optional scan clauses: `total inclusive` (default) vs `total exclusive`,
`per key` for segmented scans, and `order asc` / `order desc`. `argmax`,
`argmin`, and `first` are reductions only.

## Edge policies {#edge}

A shifted view reads ghost cells outside the border using `.edge<clamp>()`,
`.edge<reflect>()`, `.edge<wrap>()`, or constant fill `coalesce each v`. In
English the method is `edge` (Latin `limes`; writing `.limes` in an English
file is `E0547`):

```faber locale=en
import from "norma:console"

main {
    let tf32[3] base ↤ [1.0, 2.0, 3.0]
    let tf32[3] clamped ← base.shift([1]).edge<clamp>()
    let tf32[3] reflected ← base.shift([1]).edge<reflect>()
    let tf32[3] wrapped ← base.shift([1]).edge<wrap>()
    let tf32[3] filled ← base.shift([1]) coalesce each 0.0
    console.out ⇇ "§\n§\n§\n§\n"(clamped.flatten(), reflected.flatten(), wrapped.flatten(), filled.flatten())
}
```

This prints `[2.0, 3.0, 3.0]`, `[2.0, 3.0, 2.0]`, `[2.0, 3.0, 1.0]`, and
`[2.0, 3.0, 0.0]`. Bind shifted edge views before a lane loop and index them at
the lane coordinate rather than materializing intermediate halo planes.

## Kernels {#kernel}

`kernel` (Latin `nucleum`) declares a device-executable function. Optional
safety tiers (`relaxed` or `unsafe`) follow the parameter list before `→` / `⇥`:

```text
kernel name<T>(params) [relaxed|unsafe] [→ ret] [⇥ string] { … }
```

```faber locale=en
@ public
kernel scale(tf32[4] a, f32 k) → tf32[4] {
    return a * k
}

@ public
kernel scale_fast(tf32[4] a, f32 k) relaxed → tf32[4] {
    return a * k
}
```

- **Default tier:** checked indexing, IEEE-correct floats (FMA contraction and
  reduction reordering permitted unless `--deterministic` is passed).
- **`relaxed`:** adds approximate division/sqrt, fast transcendentals, flushed
  denormals, and float reassociation.
- **`unsafe`:** includes `relaxed` and may omit unproven index bounds checks
  (pass `--safe` to force every kernel back to the default tier).
- The old `fragment` mode is retired (`E0350`); write ordinary `fn` helpers
  instead. Legacy `@ kernel` above `fn` remains accepted, but combining `@ kernel`
  and `kernel` on one declaration is `E0349`, and `@ conversion` on a `kernel`
  head is `E0343`.

### Argument exclusivity {#kernel-exclusivity}

Writable (`mut` / `own`) kernel arguments may not alias any other argument of
the same launch (`E1559`; passing a borrowed view as writable is `E1573`):

```faber locale=en outcome=rejects
@ public
kernel axpy(mut tf32[3] y, tf32[3] x) → void {
    y ⇇ x
}

main {
    mut tf32[3] t ↤ [1.0, 2.0, 3.0]
    axpy(mut t, t)
}
```

Copy into an independent buffer (or `.materialize()` a view) when both inputs
need the same initial data:

```faber locale=en
@ public
kernel axpy(mut tf32[3] y, tf32[3] x) → void {
    y ⇇ x
}

main {
    mut tf32[3] t ↤ [1.0, 2.0, 3.0]
    let tf32[3] snapshot ← copy t
    axpy(mut t, snapshot)
}
```

### Scratch rows {#scratch-rows}

A lane may write its own row of a scratch tensor (`scratch[[i, j]]` where `i` is
the lane coordinate and `j` is an inner `for range` binder). A write that could
collide with another lane reports `E0884`:

```faber locale=en
@ public
kernel row_totals(tf32[4, 3] w, mut tf32[4, 3] scratch, mut tf32[4] totals) → void {
    for from totals at [i] thread lane let ? {
        mut f32 total ← 0.0
        for range 0 ‥ 3 let j {
            scratch[[i, j]] ← w[[i, j]] * 2.0
            total ← total + w[[i, j]]
        }
        totals[[i]] ← total
    }
}
```

## Grouping device work: `do batch`, `do device`, and `do eligible` {#device-regions}

A host-free kernel may declare `⇥ string` and `throw` (other error types report
`E0693`). When multiple lanes fault, the lowest lane's error is delivered, and
the enclosing `do` block controls when delivery happens:

| Block | Behaviour |
|---|---|
| `do { … }` | Ordinary fault delivery per call |
| `do batch { … }` | Defers kernel fault delivery to block exit (legacy `do all` stays accepted; `faber migrate` rewrites it) |
| `do device { … }` | Same deferred delivery, plus checks the body as a device-resident region |
| `do eligible { … }` | Grants device-eligibility permission to its body and synchronous callees (restored on exit; closures capture none) |

```faber locale=en
import from "norma:console"

@ public
kernel scale(tensor<f32, [4]> src, mut tensor<f32, [4]> dst) → void ⇥ string {
    for from src at [i] thread lane let v {
        if v ≺ 0.0 {
            throw "negative lane"
        }
        dst[[i]] ← v * 2.0
    }
}

fn run_batch() → string {
    let tensor<f32, [4]> src ↤ [1.0, -2.0, 3.0, -4.0]
    mut tensor<f32, [4]> dst ← tf32[4] {}
    do batch {
        scale(src, mut dst)
        scale(src, mut dst)
    }
    catch err {
        return err
    }
    return "ok"
}

main {
    console.print(run_batch())
}
```

Inside `do device`, only kernel launches, scalar `for range` loops, scalar `if`
branches, and `mut` scalar locals are allowed. Everything else is refused by
flat diagnostic code:

| Written inside `do device` | Code |
|---|---|
| Host function call | `E0677` |
| Host effect (such as I/O) | `E0678` |
| Tensor allocation inside the region | `E0688` |
| Condition, bound, or scalar store reading a device-computed value | `E0689` |
| Direct `for … thread lane` loop inside the region | `E0690` |
| `return`, `break`, or `continue` leaving the region | `E0674` |
| Nested `do device` block | `E0622` |

```faber locale=en
@ public
kernel bump(tensor<f32, [4]> dom, mut tensor<f32, [4]> t, i32 step) → void {
    for from dom at [i] thread lane let v {
        t[[i]] ← v + (step ↦ f32)
    }
}

main {
    mut tensor<f32, [4]> t ← tf32[4] {}
    let tensor<f32, [4]> z ← tf32[4] {}
    do device {
        for range 0 ‥ 8 let k {
            bump(z, mut t, k ↦ i32)
            if k % 2 ≡ 0 then bump(z, mut t, 1)
        }
    }
}
```

Run `faber check --device cpu` (or `metal`, `cuda`, `amd`) to validate device
lowering without running; placement advice reports as info diagnostics
(`I0001`–`I0007`), not errors.

Related: [Types and values](/language/types.html#tensor),
[Errors and testing](/language/errors.html), and
[GPU targets](/targets/gpu.html).
