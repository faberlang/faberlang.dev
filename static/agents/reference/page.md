# page

`page` marks a page-aligned buffer generic type parameter; it cannot be combined with a `@ radix type` bound.

**Term** `page` · **Section** KEYWORDS

## Syntax

```
fn f<page P>(ref P x) → words[32]
```

## Example

```fab
+++ toml
locale = "la"
+++ faber
@ radix type P in pages[1] pages[4]
fn bad<pagina P>(ref P x) → words[32] {
    return x[0]
}
```

Fetch list: https://faberlang.dev/agents/index.md
