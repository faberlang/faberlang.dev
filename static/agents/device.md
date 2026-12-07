# Kernels and device blocks

A kernel is a function that runs on a device. `kernel` takes the place of `fn`,
and an optional tier word — **`relaxed`** or **`unsafe`** — follows the
parameter list (the old `fragment` mode is retired: `E0350`). Other annotations
such as `@ public` stand above the head.

```faber locale=en
@ public
kernel scale(tf32[4] a, f32 k) relaxed → tf32[4] {
    return a * k
}
```

Legacy `@ kernel` above an `fn` stays accepted; `faber format` keeps whichever
head it finds, and `faber migrate --id normalize-kernel-heads` rewrites it to
the `kernel` head. Combining both on one declaration is `E0349`. Write `kernel`
in new code.

## Device selection and execution tiers

- `--device cpu|metal|cuda|amd` selects the execution device explicitly (`auto`
  is GPU-only and never silently falls back to CPU).
- `--safe` lowers every kernel at the default tier (checked indexing, IEEE
  floats).
- `--deterministic` pins FMA contraction and reduction ordering across device
  runs.

`f64` is legal in a kernel. The CPU device and CUDA run it natively; Metal and
WGSL refuse it by name, and AMD refuses it pending a verified native path.
Nothing narrows `f64` silently; pass `--device cpu` when running without a
compatible GPU.

Device tensor views support signed and unsigned 16-bit cells. Lane kernels
support OCP float bitcasts and widening, and half-precision fused multiply-add
on CPU, Metal, and PTX; bfloat fused multiply-add remains unsupported. Eligible
rank-one pipelines may use smaller slabs and proven local halos, and proven
elementwise writes may use local output slabs. Read-modify-write expressions
retain the conservative fallback. Vector loads require the applicable alignment
and safety proofs, with scalar fallbacks and tails. Aligned lane-tiled read
windows also require proven non-wrapping address arithmetic. Elementwise window
addressing, slab origins, and fault lane arbitration support 64-bit indices;
reshape shape literals are accepted by kernel legality checks.

## Argument exclusivity

A writable kernel argument (`mut` or `own`) may not overlap another argument of
the call: the same tensor twice, a `←` alias, or a view of it (`E1559`, or
`E1573` when a read-only tensor view aliases a writable argument). Read-only
arguments may overlap. Bind `← copy t` or call `materialize()` to pass
independent storage.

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

## `do batch`, `do device`, and `do eligible`

`do batch { … }` (legacy alias `do all`) runs its kernel launches under
deferred fault delivery. A kernel declaring `⇥ string` can fail on many lanes
at once, and the handler receives the lowest lane's error once when the block
exits:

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

main {
    let tensor<f32, [4]> src ↤ [1.0, -2.0, 3.0, -4.0]
    mut tensor<f32, [4]> dst ← tf32[4] {}
    do batch {
        scale(src, mut dst)
        scale(src, mut dst)
    }
    catch err {
        console.print(err)
    }
    console.print("done")
}
```

`faber run --device cpu` prints `negative lane` once, then `done`.

`do device { … } catch err { … }` adds a device-residency check to `do batch`:
host calls, host I/O, inner tensor allocations, conditions reading device
values, inline lane loops, escaping control flow, and nested `do device` blocks
are each refused by name.

```faber locale=en
import from "norma:console"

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
    catch err {
        console.print(err)
    }
}
```

`faber check --device cpu` (or `metal`, `cuda`, `amd`) builds the device image
without running it and reports region placement diagnostics (`I0001`–`I0007`).
Device inspection can lower kernels without runtime operands; check advice
reports lane units that cannot be placed. Host-loop kernel calls use separate
launches bound to their actual buffers, including setup and finalization calls.

`do eligible { … }` grants device-eligibility permission to its body and
synchronous callees with ordinary `do` fault timing. Each `do` takes at most
one runtime modifier (`batch`, `all`, `device`, or `eligible`); nest blocks to
combine runtime regions, or add discipline modifiers (`pure`, `readonly`,
`static`) alongside it.

Parent: https://faberlang.dev/agents/tensors.md

Fetch list: https://faberlang.dev/agents/index.md
