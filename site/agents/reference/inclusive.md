# inclusive

Creates an implied zero-start inclusive range with the English `inclusive` keyword.

**Term** `inclusive` · **Kind** `keyword` · **Category** `range`

## Syntax

```
for inclusive <expression> let <name> { … }
```

## Model

`inclusive n` (Latin `usque`) is the implied zero-start closed
interval

```text

  [0, n] = {  0, 1, …, n  },

```

which has n + 1 members and ascends from zero. It differs from
`exclusive n` only at the top: the end bound is kept, so
`inclusive 0` yields the single value 0 while `exclusive 0`
yields nothing. Like every implied range it only ascends, and a negative bound
is the empty set.

## Recommended Patterns

  - Use `for inclusive n let i` when the last value n belongs to
        the answer, such as the degrees of a polynomial.
  - Add `step k` to stride over the same set.
  - Write `for range 0 … n` for the explicit two-bound spelling of the
        same interval.

## Common Mistakes

  - **Walking list positions with `inclusive`:**
        `for inclusive xs.length() let i` reaches the length itself, and
        reading `xs[i]` there ends the run with an out-of-range
        failure; positions are `exclusive`.
  - **Putting a type before the binder (`E0367`):** write
        `let i ↦ int`, not `let int i`.
  - **Using a non-integer bound (`E1177`):** a range bound is
        an integer or an instant.

## Grammar

```ebnf
implied_range ::= ('exclusive' | 'inclusive') additive_expr ('step' additive_expr)?
implied_range_tight ::= ('exclusive' | 'inclusive') unary_expr ('step' unary_expr)?
```

## Example

```fab
import from "norma:console"

main {
    for inclusive 3 let i {
        console.out ⇇ "§\n"(i)
    }
}
```

See also: [`exclusive`](exclusive.md), [`…`](ellipsis.md).

Fetch list: https://faberlang.dev/agents/index.md
