# capture

Marks a closure or function type as capturing outer bindings.

**Term** `capture` · **Section** MODIFIERS

## Syntax

```
(<params>) capture → <type>
```

## Example

```fab
+++ toml
locale = "la"
+++ faber
fn adde_unum(int x) pure → int {
    return x + 1
}

fn applica((int) capture → int f, int v) → int {
    return f(v)
}

main {
    let int basis ← 10
    let (int) capture → int f ← fn (int x) capture → int ∴ x + basis
    write f(32)
    write applica(f, 9)
    write applica(adde_unum, 9)
}
```

See also: [`pure`](pure.md), [`lambda`](lambda.md).

Fetch list: https://faberlang.dev/agents/index.md
