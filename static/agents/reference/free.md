# free

Marks a closure or function type as capture-free.

**Term** `free` · **Section** MODIFIERS

## Syntax

```
(<params>) free → <type>
```

## Example

```fab
+++ toml
locale = "la"
+++ faber
fn adde_unum(int x) pure → int {
    return x + 1
}

fn applica((int) → int f, int v) → int {
    return f(v)
}

main {
    let (int) free → int f ← (int x) free → int ∴ adde_unum(x)
    write f(41)
    write applica(f, 9)
}
```

See also: [`pure`](pure.md), [`lambda`](lambda.md).

Fetch list: https://faberlang.dev/agents/index.md
