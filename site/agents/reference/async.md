# async

Callable posture for asynchronous finite functions.

**Term** `async` · **Kind** `keyword` · **Category** `async`

## Syntax

```
fn name(…) async → T
```

## Model

`async` (Latin `fiet`) is a callable posture, a word after the
parameter list that changes what a call is. The body is written as if it
returned T, but the call returns `promise<T>`, a delayed value in
the sense of a future: the computation is described now and its result is
consumed later by an await form. Combined with `generator`, as
`async generator`, it makes an asynchronous stream. On the entry,
`main async` makes the program's own body asynchronous so that it may
await.

## Recommended Patterns

  - Write `fn f() async → T` and consume the call with
        `let T x ↢ f()`, `return await f()` or
        `await f()`.
  - Keep a stored promise with `let _ p ← f()` and settle it later
        with `let T x ↢ p`.
  - For a failable body write `async → T ⇥ E`; the call then returns
        `promise<T ⇥ E>`.

## Common Mistakes

  - **Using the call as the value (`E0877`):**
        `let int x ← f()` stores a `promise<int>` in an
        `int`; consume it with `↢` first.
  - **Awaiting outside an asynchronous context
        (`E1073`, `E0833`):** `await` and `↢`
        need an `async` function or `main async`.
  - **Reaching for `yield` to await (`E0850`):**
        `yield` is valid only in a `generator` body; awaiting is
        `await` or `↢`.
  - **Ignoring a failure channel (`E0836`):** awaiting a
        `⇥ E` promise in a caller with no `⇥` is refused.

## Grammar

```ebnf
callable_posture ::= ('async' 'generator'?) | 'generator'
entry_header ::= ('args' IDENTIFIER)? 'async'? ('exit' expression)?
praepara_block ::= ('setup' | 'async_setup' | 'teardown' | 'async_teardown') 'all'? 'async'? block_stmt
```

## Example

```fab
import from "norma:console"

fn answer() async → int {
    return 42
}

main async {
    let _ reply ↢ answer()
    console.out ⇇ "§\n"(reply)
}
```

See also: [`futura`](async.md), [`promise`](promise.md), [`await`](await.md).

Fetch list: https://faberlang.org/agents/index.md
