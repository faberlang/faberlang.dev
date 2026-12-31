# =

Separates a definition or declared default from its value.

**Term** `=` · **Kind** `operator` · **Category** `binding`

## Syntax

```
const signed LIMIT = 8 | type Index = unsigned
```

## Usage

Use `=` in constant definitions, type aliases, field defaults and annotation metadata. A statement that updates a variable uses `←`. Equality tests use `≡`.

## Example

```fab
const signed LIMIT = 8

main {
    mut signed remaining ← LIMIT
    remaining ← remaining - 1
    assert remaining ≡ 7
}
```

See also: [`const`](const.md), [`mut`](mut.md), [`↑`](post-inc.md), [`↓`](post-dec.md).

Fetch list: https://faberlang.org/agents/index.md
