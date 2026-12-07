# device

A checked device region: `do device { … } catch e { … }` holds kernel launches that stay on the device, with one fault report at the block exit.

**Term** `device` · **Section** KEYWORDS · **Also resolves** `fac machina`

## Syntax

```
do device <block> catch <name> <block>
```

## What this teaches

- `device` between `do` and the block (la `do device`) marks a region whose body is checked as device-resident: kernel launches, `for range` bounds and `if` conditions over captured scalars, `mut` scalar state, and nothing else
- the region is checked in place by `faber check`; `faber check --device` prints its binding list and its launch and host-sync counts
- a fault inside the block runs to the block exit and is reported once to the `catch` handler, exactly as `do all`
- V0 lowers a region exactly as `do all`: same launches, same bytes

## Common mistakes

- printing, calling a host function, or building a tensor in the block — each is a named diagnostic (see region-reject)
- reading a device value to decide control flow — the region refuses it by name until device loop control exists

## Example

```fab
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
        for exclusive 8 let k {
            bump(z, mut t, k ↦ i32)

            if k % 2 ≡ 0 {
                bump(z, mut t, 1)
            }
        }
    }
    catch err {
        print err
    }
}
```

See also: [`do`](do.md), [`catch`](catch.md), [`all`](all.md).

Fetch list: https://faberlang.dev/agents/index.md
