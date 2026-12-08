# word

`word` marks a word-aligned generic type parameter; it cannot be combined with a `@ radix type` bound.

**Term** `word` · **Section** KEYWORDS

## Syntax

```
fn f<word W>(W x) → W
```

## Example

```fab
+++ toml
locale = "la"
+++ faber
@ radix type W in words[4] words[8]
fn bad<verbum W>(W a) → W {
    return a
}
```

Fetch list: https://faberlang.dev/agents/index.md
