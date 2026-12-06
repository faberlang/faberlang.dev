# static

Marks a function, method, closure, or function type as allocation-free.

**Term** `static` · **Section** MODIFIERS

## Syntax

```
fn <name>(...) static → <type>
```

## Example

```fab
+++ toml
locale = "la"
+++ faber
fn duplica(int x) pure static → int {
    return x * 2
}

type StaticaCallback = (int) pure static → int

main {
    let (int) static → int inc ← fn (int n) static → int ∴ n + 1
    let (int) → int nuda ← inc
    let StaticaCallback ∪ none opt ← fn (int n) pure static → int ∴ duplica(n) + 1

    if opt is not none {
        print opt(4)
    }

    let string ∪ (int) static → int mixta ← fn (int n) static → int ∴ n + 3

    if mixta est string {
        print mixta
    }
    else {
        print mixta(5)
    }

    print duplica(6)
    print nuda(7)
}
```

See also: [`pure`](pure.md), [`capture`](capture.md), [`readonly`](readonly.md).

Fetch list: https://faberlang.dev/agents/index.md
