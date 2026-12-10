# ⇇

Copy-into: target ⇇ value writes every value of a tensor into the existing storage of another tensor; storage identity is preserved and ← only ever rebinds a name.

**Term** `⇇` · **Kind** `operator` · **Category** `tensor` · **Also** `transfer`, `copy-into`

## Syntax

```
<tensor storage> ⇇ <tensor>
```

## Model

`←` rebinds a name; `⇇` writes into storage that already exists.
For tensors of the same shape and element type, `target ⇇ value` performs

```text

  target[i]  :=  value[i]
    for every index  i,

```

over the logical index, so a view such as `source.transpose()` is read
through its own layout and written through the destination's. Storage identity
is preserved, which is why a caller sees the write through a `mut`
parameter and through every alias of the target. The statement has no value and
does not chain, and `⇇` binds below every binary operator and above
assignment, so `target ⇇ source + source` copies the whole sum.

## Recommended Patterns

  - Fill a `mut` tensor, or a `mut` parameter, with
        `target ⇇ value` instead of rebinding it.
  - Copy a view into storage with `target ⇇ source.transpose()`.
  - In a kernel, write an output buffer parameter with `⇇`, never
        `←`.

## Common Mistakes

  - **Rebinding a kernel parameter (`E1561`):**
        `out ← src` on a `mut` tensor parameter of a kernel is
        refused, because the parameter is a device buffer; write
        `out ⇇ src`.
  - **Writing to something that is not writable tensor storage
        (`E1501`, `E1180`, `E1554`):** a `let`
        target, a scalar target, and a view target such as
        `target.slice(0, 1) ⇇ source` are each refused.
  - **Mismatching shape or element type (`E0899`,
        `E0863`):** both sides must agree in shape and in element type.
  - **Chaining or using the result (`E0393`,
        `E0864`):** `a ⇇ b ⇇ c` and `let r ← a ⇇ b` are
        refused. Copying a tensor into itself is `E1552`.

## Grammar

```ebnf
transfer ::= ternary ('⇇' ternary)?
```

## Example

```fab
import from "norma:console"

fn fill_transposed(mut tf32[2, 2] target, tf32[2, 2] source) → void {
    target ⇇ source.transpose()
}

main {
    let list<f32> flat_a ← [1.0, 2.0, 3.0, 4.0]
    let list<f32> flat_b ← [10.0, 20.0, 30.0, 40.0]
    let tf32[2, 2] source ← flat_a ↦ tensor<f32, [2, 2]>
    mut tf32[2, 2] target ← flat_b ↦ tensor<f32, [2, 2]>

    target ⇇ source
    console.out ⇇ "§\n"(target.flatten())

    fill_transposed(mut target, source)
    console.out ⇇ "§\n"(target.flatten())

    target ⇇ source + source
    console.out ⇇ "§\n"(target.flatten())
}
```

See also: [`tensor`](tensor.md).

Fetch list: https://faberlang.dev/agents/index.md
