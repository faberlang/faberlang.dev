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

type PurusCallback = (int) pure → int

main {
    mut int x ← 10
    let (int) pure → int inc ← fn (int n) pure → int ∴ n + 1
    let (int) → int nuda ← inc
    let PurusCallback ∪ none opt ← fn (int n) pure → int ∴ n + 2

    if opt is not none then write opt(5)

    let string ∪ (int) pure → int mixta ← fn (int n) pure → int ∴ n + 2

    if mixta est string then write mixta
    else then write mixta(3)

    write accumula(mut x, 5)
    write x
    write nuda(7)
}
```

See also: [`capture`](capture.md), [`readonly`](readonly.md).

Fetch list: https://faberlang.dev/agents/index.md
