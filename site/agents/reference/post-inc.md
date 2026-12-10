# ↑

Postfix increment statement for a mutable `int` place.

**Term** `↑` · **Kind** `operator` · **Category** `arithmetic` · **Also** `postfix increment`, `increment statement`

## Syntax

```
<place> ↑
```

## Model

`p ↑` and `p ↓` are unit steps on an assignable place:
p ← p + 1 and p ← p - 1, written as postfix
*statements* that produce no value. They are the only increment forms,
since `x ← x + 1` is the general store and compound assignment does not
exist. The operand is an integer place, which may be a binding or an
element (`xs[0] ↑`). The step is an ordinary store, so the destination
checks it: an unsigned cell at its maximum traps on `↑`.

## Recommended Patterns

  - Count with `count ↑` on a `mut` integer, as in the
        loop body `exclusivus ↑`.
  - Step an element in place with `xs[i] ↑`.
  - Prefer `for exclusive n let i` to a hand-kept counter when the
        loop only counts.

## Common Mistakes

  - **Writing `x++` or `x += 1` (`E0397`):**
        neither is a statement; use `x ↑` or `x ← x + 1`.
  - **Using the step as an expression (`E0397`):**
        `return x ↑` and `let y ← x ↑` are refused; it is a
        statement only.
  - **Stepping a `let` (`E1502`):** the place must be
        `mut`.
  - **Stepping a float or a string (`E1232`):** the operand
        must be an integer.

## Grammar

```ebnf
inc_dec_stmt ::= place ('↑' | '↓')
```

## Example

```fab
import from "norma:console"

main {
    mut int count ← 0
    count ↑
    console.out ⇇ "§\n"(count)
    count ↓
    console.out ⇇ "§\n"(count)
    mut int exclusivus ← 0

    for exclusive 3 {
        exclusivus ↑
    }

    console.out ⇇ "§\n"(exclusivus)
}
```

See also: [`↓`](post-dec.md), [`mut`](mut.md), [`←`](assign.md), [`int`](int.md).

Fetch list: https://faberlang.org/agents/index.md
