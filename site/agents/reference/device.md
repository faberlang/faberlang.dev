# device

A checked device region: `do device { … } catch e { … }` holds kernel launches that stay on the device, with one fault report at the block exit.

**Term** `device` · **Kind** `keyword` · **Category** `kernel` · **Also** `fac machina`

## Syntax

```
do device <block> catch <name> <block>
```

## Model

`do device { ... } catch e { ... }` (Latin `fac machina`) is a
region whose body is checked as device-resident: it may launch kernels, loop
and branch on values already known on the host, and keep `mut` scalar
state, and nothing else. Restricting the body to launches and host-known
control flow is what lets the compiler keep the data on the device from one
launch to the next. The optional `catch` handler is part of the block’s
syntax, as for `do`, and the handler itself runs outside the region, so
it may print.

The region is checked in place by `faber check`, before any code is
generated, and it runs on both the CPU device and Metal. A recoverable kernel
error inside the block is deferred to its `catch` handler at the block
exit, as with `do all`; a host read that synchronizes device data may
surface it earlier. `faber check --device` lowers the package and
advises, without running anything, where its kernels run serialized on that
device. The region is checked, not compiled differently: it lowers as
`do all`, with the same launches.

## Recommended Patterns

- Allocate tensors before the block, launch kernels inside it, and read
  or print the results after it.
- Drive the block with host-known values: `for exclusive 8 let k`
  bounds and `if k % 2 ≡ 0` guards over captured scalars.
- Put parallel work in a kernel called from the block, never in a lane
  loop written in the block itself.

## Common Mistakes

- **Host work in the region (`E0678`, `E0677`):**
  printing and other host effects, and calls to a function that is not a
  kernel, are refused.
- **Building things in the region (`E0688`,
  `E0690`):** allocating a tensor or writing a lane loop of your
  own is refused.
- **Steering host control by a device value (`E0689`,
  `E0674`):** an `if` on a value just computed by a kernel
  is refused, and so is a `break` that leaves the region.
- **Nesting or stacking (`E0622`, `E0363`):** a
  region inside a region is refused, and `do all device` has two
  runtime words.

## Grammar

```ebnf
fac_modifier ::= 'all' | 'batch' | 'device' | 'eligible' | 'pure' | 'readonly' | 'static'
fac_stmt ::= 'do' fac_modifier* block_stmt cape_clause?
```

## Example

```fab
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
        for exclusive 8 let k {
            bump(z, mut t, k ↦ i32)

            if k % 2 ≡ 0 {
                bump(z, mut t, 1)
            }
        }
    }
    catch err {
        console.out ⇇ "§\n"(err)
    }
}
```

See also: [`do`](do.md), [`catch`](catch.md), [`all`](all.md).

Fetch list: https://faberlang.org/agents/index.md
