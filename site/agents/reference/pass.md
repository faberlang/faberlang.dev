# pass

Marks an explicit no-op statement.

**Term** `pass` · **Kind** `keyword` · **Category** `jump` · **Also** `silent noop`

## Syntax

```
pass
```

## Model

`pass` is the no-op statement, the unit of sequencing:
s  ;  skip = skip  ;  s = s. It changes no state and
produces no value. It is for the place where the grammar wants a statement
and the intent is to do nothing, so the emptiness is written down, as a
musical rest is written down.

## Recommended Patterns

  - Mark a deliberate empty arm, `else { pass }`, or the short
        form `if c then pass`, so a reader knows nothing was forgotten.
  - Delete the arm entirely when it only holds `pass` and no one
        needs to read the empty case.

## Common Mistakes

  - **Using `pass` as a stub in a function that must return
        (`E1512`):** a path that ends in `pass` gives no result,
        so the function is rejected for a path without a return.
  - **Using it as a value:** `pass` is a statement, so
        `let x ← pass` is an unknown identifier (`E0510`).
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
