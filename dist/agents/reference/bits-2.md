# bits (bits)

A raw-bits generic type parameter stays opaque while accepting b8 through b64 witnesses.

**Term** `bits` · **Section** CONCEPTS

## Syntax

```
fn keep<bits B>(B value) → B — the word `bits` constrains B to b8, b16, b32 or b64
```

## Example

```fab
fn keep<bits B = b32>(B value) → B {
    return value
}

fn named<bits>(bits value) → bits {
    return value
}

main {
    let b8 small ← (255 ↦ u8) ↦ b8
    let b64 wide ← (1 ↦ u64) ↦ b64
    print keep(small)
    print keep(wide)
    print keep<b16>((513 ↦ u16) ↦ b16)
    print named(4)
}
```

Fetch list: https://faberlang.dev/agents/index.md
