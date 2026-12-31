# ∪

Combines alternatives in a union type.

**Term** `∪` · **Kind** `keyword` · **Category** `type`

## Syntax

```
A ∪ B | T ∪ none
```

## Usage

A value of type `A ∪ B` belongs to one of the alternatives. In `T ∪ none`, the value `null` represents absence. Use a guard or `⁇` before treating the result as a `T`.

## Example

```fab
main {
    let string ∪ none first ← ["Ada"].get(0)
    assert (first ⁇ "anonymous") ≡ "Ada"
}
```

See also: [`class`](class.md), [`interface`](interface.md), [`object`](object.md).

Fetch list: https://faberlang.org/agents/index.md
