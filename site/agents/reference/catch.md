# catch

Starts a catch block.

**Term** `catch` · **Kind** `keyword` · **Category** `error`

## Syntax

```
<structured-statement> catch <name> <block>
```

## Model

A failable block has two exits: it returns normally, or it leaves along the
checked error channel carrying a value t ∈ T. A handler closes the second
exit: in `do { B } catch e { H }` a throw out of B transfers
control to H with e = t, and the whole statement then completes normally.
Without a handler the error channel stays open and is passed to the caller's
`⇥` type. The handler's name binds the thrown value at its own type: a
string for `throw "..."`, the declared error union for a
`⇥ E` call, which can be read with `match`.

## Recommended Patterns

  - Attach `catch` to the narrowest construct that can recover.
        It is accepted on `do`, `while`, `for`,
        `switch`, and on each `if` / `elif` /
        `else` arm.
  - When the caller can decide better than this function, skip the
        handler and declare `⇥ E`, so the error propagates.
  - Use `call() ⊥ default` when a fallback value is all the
        recovery needed.

## Common Mistakes

  - **Expecting `catch` to intercept `panic` or
        `assert`:** only the checked channel is caught; a panic aborts
        the program from inside the block.
  - **Throwing from the handler (`E0889`):** the handler is
        outside its own `do` block, so a `throw` there needs an
        enclosing `⇥` type or another handler.
  - **Leaving a failable call unhandled (`E1137`):** outside a
        `do` / `catch`, a `⊥ default` or an enclosing
        `⇥ E`, a failing call is rejected.
  - **Putting `catch` after a trailing `while`
        (`E0362`):** in `do { } catch e { } while c` the
        handler comes first.

## Grammar

```ebnf
cape_clause ::= 'catch' IDENTIFIER block_stmt
```

## Example

```fab
import from "norma:console"

main {
    mut int attempt ← 0

    do {
        attempt ← attempt + 1

        if attempt ≻ 1 {
            throw "simulated failure"
        }

        console.out ⇇ "§\n"("attempt §"(attempt))
    }
    catch err {
        console.out ⇇ "§\n"("caught")
    }
}
```

See also: [`do`](do.md), [`throw`](throw.md), [`⇥`](exit-arrow.md).

Fetch list: https://faberlang.org/agents/index.md
