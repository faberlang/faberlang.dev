# await

Awaits a `promise` and discards the success value.

**Term** `await` · **Kind** `keyword` · **Category** `async`

## Syntax

```
await future
```

## Model

A `promise<T>` is a value that is not available yet. `await e`
(Latin `exspecta`) is its elimination: it suspends until the promise
settles and then continues. As a statement it discards the result,
T → 1, so it keeps the wait and its effects and drops the value. It is
legal only in an asynchronous context, a function marked `async` or the
entry `main async`.

For a failable promise `promise<T ⇥ E>` the failure channel joins the
awaiting context: the caller must carry a matching `⇥ E`, or the await
must sit inside `do { ... } catch err { ... }`. The same word also
forms `return await e` (return after waiting), `yield await e`
(yield after waiting) and the right-hand side `let T x ← await e`.

## Recommended Patterns

  - Use `await f()` when only the side effect or the completion
        of `f` matters, and `let T x ↢ f()` when the value is
        needed.
  - Forward a result with `return await f()` instead of binding a
        name only to return it.
  - Give a caller of a failable promise the same alternate exit,
        `async → T ⇥ E`, so the failure propagates unchanged.

## Common Mistakes

  - **Awaiting in a synchronous function (`E1073`):** make the
        function `async`, or the entry `main async`.
  - **Awaiting something that is not a promise
        (`E0851`):** `await` on a plain call is refused.
  - **Nesting it in an expression (`E1850`):**
        `await f() + 1` is a parse error; await in a statement or as
        the whole initializer.
  - **Awaiting a failable promise with no matching exit
        (`E0836`, `E0835`):** no `⇥` at all is
        `E0836`; a `⇥` of another type is `E0835`.

## Grammar

```ebnf
exspecta_stmt ::= 'await' expression
await_rhs ::= 'await' expression
redde_stmt ::= 'return' ('thread' expression? | 'await' expression | expression?)
cede_stmt ::= 'yield' ('await' expression | expression)
```

## Example

```fab
import from "norma:console"

fn answer() async → int {
    return 1
}

main async {
    await answer()
    console.out ⇇ "§\n"("done")
}
```

See also: [`return`](return.md), [`async`](async.md), [`promise`](promise.md).

Fetch list: https://faberlang.org/agents/index.md
