# exclusive

Creates an implied zero-start exclusive range with the English `exclusive` keyword.

**Term** `exclusive` · **Kind** `keyword` · **Category** `range`

## Syntax

```
for exclusive <expression> let <name> { … }
```

## Model

`exclusive n` (Latin `ante`) is the implied zero-start half-open
interval

```text

  [0, n) = {  0, 1, …, n - 1  },

```

which has n members, ascends from zero and leaves n out. Those are exactly
the valid indexes of a collection of length n, so
`for exclusive xs.length() let i` visits each position once. For
n ≥ 0 it is the set written `0 ‥ n`, but an implied range only
ascends: a negative bound is the empty set, whereas the explicit
`for range 0 ‥ -3` walks downward through 0, -1, -2.

## Recommended Patterns

  - Count with `for exclusive n let i`; omit the binder series
        entirely when the value is not needed.
  - Walk the positions of a list with
        `for exclusive xs.length() let i`.
  - Add `step k` to stride (`for exclusive 10 step 3` visits
        0, 3, 6, 9), and write `for range a ‥ b` when the start is
        not zero.

## Common Mistakes

  - **Putting a type before the binder (`E0367`):**
        `for exclusive 4 let int i` is refused; convert after the name,
        `let i ↦ int`.
  - **Writing the loop the mainstream way (`E0181`):**
        `for i in 0 ‥ 4` and `for 0 ‥ 4 let i` need
        `from` or `range` after `for`.
  - **Using a non-integer bound (`E1177`):**
        `for exclusive 2.5` is refused; a range bound is an integer or
        an instant.
  - **Expecting a negative bound to count down:** it runs zero times;
        write the explicit range.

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

Fetch list: https://faberlang.dev/agents/index.md
