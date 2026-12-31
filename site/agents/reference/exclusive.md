# exclusive

Iterates from zero up to an exclusive bound.

**Term** `exclusive` · **Kind** `keyword` · **Category** `range`

## Syntax

```
for exclusive n let i { … }
```

## Usage

For a positive bound `n`, the loop visits `0` through `n - 1`. For zero or a negative bound it makes no visits. Use `for reverse` with ascending endpoints when descending iteration is required.

## Grammar

```ebnf
implied_range ::= ('exclusive' | 'inclusive') additive_expr ('step' additive_expr)?
implied_range_tight ::= ('exclusive' | 'inclusive') unary_expr ('step' unary_expr)?
```

## Example

```fab
import from "norma:console"

main {
    for exclusive 4 let i {
        console.out ⇇ "§\n"(i)
    }
}
```

See also: [`inclusive`](inclusive.md), [`‥`](range-operator.md).

Fetch list: https://faberlang.org/agents/index.md
