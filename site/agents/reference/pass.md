# pass

Marks an explicit no-op statement or the unit value literal of type void.

**Term** `pass` · **Kind** `keyword` · **Category** `jump` · **Also** `silent noop`

## Syntax

```
pass
```

## Model

`pass` is both the explicit no-op statement and the unit value literal of
type `void` (`la` `vacuum`):
$`s \,;\, \mathrm{skip} = \mathrm{skip} \,;\, s = s`$. It changes no state and
completes the type-to-value table (`bool` $`\leftrightarrow`$
`true`/`false`, `none` $`\leftrightarrow`$ `null`,
`void` $`\leftrightarrow`$ `pass`). Use it where a block or branch
intentionally does nothing, or where an expression of type `void` is
needed — such as inline fault recovery (`f() `$`\bot`$` pass`) or a
`void` value conditional (`when c then act() else pass`).

## Recommended Patterns

- Mark a deliberate empty arm, `else { pass }`, or the short
  form `if c then pass`, so a reader knows nothing was forgotten.
- Recover a failable `void` call inline with `f() `$`\bot`$` pass`.
- Delete an `else` arm entirely when it only holds `pass`
  and no one needs to read the empty case.

## Common Mistakes

- **Using `pass` as a stub in a function that must return a
  non-`void` value (`E1512`):** a path that ends in
  `pass` gives no non-`void` result, so the function is
  rejected for a path without a return.
- **Binding `pass` to a non-`void` slot
  (`E0900`):** `pass` has type `void`, so
  `let signed x `$`\leftarrow`$` pass` is a type mismatch.
- **Using it in an AIR-lane function (`E1624`):**
  `pass` is outside the v1 AIR subset.

## Grammar

```ebnf
tacet_stmt ::= 'pass'
```

## Example

```fab
import from "norma:console"

fn maybeNota(bool cond) → void {
    if cond {
        console.out ⇇ "§\n"("cond verum")
    }
    else {
        pass
    }
}

main {
    maybeNota(true)
    maybeNota(false)

    if false {
        pass
    }

    console.out ⇇ "§\n"("finis")
}
```

See also: [`then`](then.md), [`return`](return.md).

Fetch list: https://faberlang.org/agents/index.md
