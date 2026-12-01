# unsigned

The Latin markers `signed` and `unsigned` constrain generic type parameters to fixed signed and unsigned integer widths.

**Term** `unsigned` · **Section** CONCEPTS

## Syntax

```
fn tene<signed I>(I value) → I
```

## Example

```fab
+++ toml
locale = "la"
+++ faber
fn tene<signatus I>(I value) → I {
    return value
}

fn serva<insignatus U = u32>(U value) → U {
    return value
}

main {
    let i16 parvus ← -12
    let u8 octetus ← 200
    print tene(parvus)
    print serva(octetus)
}
```

Fetch list: https://faberlang.dev/agents/index.md
