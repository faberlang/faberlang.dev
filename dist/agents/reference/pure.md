# pure

Marks a function, closure, or function type as effect-free.

**Term** `pure` · **Section** MODIFIERS

## Syntax

```
fn <name>(...) pure → <type>
```

## Example

```fab
+++ toml
locale = "la"
+++ faber
fn accumula(mut int acc, int delta) pure → int {
    mut int res ← acc + delta
    acc ← res
    return res
}

main {
    mut int x ← 10
    let (int) pure → int inc ← (int n) pure → int ∴ n + 1
    let (int) → int nuda ← inc
    write accumula(mut x, 5)
    write x
    write nuda(7)
}
```

See also: [`free`](free.md), [`readonly`](readonly.md).

Fetch list: https://faberlang.dev/agents/index.md
