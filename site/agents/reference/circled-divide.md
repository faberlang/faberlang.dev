# ⊘

Divides corresponding elements of two equally shaped values.

**Term** `⊘` · **Kind** `operator` · **Category** `binding`

## Syntax

```
a ⊘ b
```

## Usage

The operator `⊘` divides corresponding elements. For example, dividing the vector [6, 8] by [2, 4] gives [3, 2].

## Example

```fab
import from "faber:console"

main {
    let vf32[2] x ↤ [6.0, 8.0]
    let vf32[2] y ↤ [2.0, 4.0]
    console.out ⇇ "§\n"(x ⊘ y)
}
```

See also: [`=`](equals.md), [`const`](const.md), [`mut`](mut.md), [`↑`](post-inc.md), [`↓`](post-dec.md).

Fetch list: https://faberlang.org/agents/index.md
