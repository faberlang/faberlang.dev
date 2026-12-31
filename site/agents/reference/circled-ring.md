# ⊚

Unrecognized glyph in Faber 1.45.0 (E0080).

**Term** `⊚` · **Kind** `operator` · **Category** `binding`

## Syntax

```
Rejected by the lexer
```

## Usage

This spelling has a lookup entry but the lexer rejects it. For assignment use `←`, for equality `≡`, and for elementwise multiplication `⊙`.

## Example

Expected rejection E0080. The glyph is not an operator in this release.

```fab
main {
    let signed ? ← 1 ⊚ 2
}
```

See also: [`=`](equals.md), [`const`](const.md), [`mut`](mut.md), [`↑`](post-inc.md), [`↓`](post-dec.md).

Fetch list: https://faberlang.org/agents/index.md
