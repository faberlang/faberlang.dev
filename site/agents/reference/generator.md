# generator

Callable posture for synchronous stream (generator) functions.

**Term** `generator` · **Kind** `keyword` · **Category** `async`

## Syntax

```
fn name(…) generator → T
```

## Model

`generator` (Latin `fiunt`) is the callable posture for a
function whose result is a sequence: `generator → T` declares a producer
of T values and the body gives them one at a time with `yield v`. It
follows the parameter list and precedes `→`. Combined as
`async generator` the sequence is asynchronous, and each item may
itself be awaited before it is produced. The call returns an
`iterator<T>`, the reading end of the sequence.

## Recommended Patterns

  - Write `fn f() generator → T { yield a yield b }` and read it
        with `for from f() let x`.
  - Use `async generator → T` with `yield await g()` for a
        stream whose items need a promise.
  - State the element type once, in the return clause; every
        `yield` must match it.

## Common Mistakes

  - **Using the retired annotation (`E0293`):**
        `@ cursor` on a function is refused; write `generator`
        after the parameters.
  - **Yielding outside a stream body (`E0850`):**
        `yield` is valid only inside `generator` or
        `async generator`.
  - **Reversing the words (`E0289`):** the asynchronous
        stream is `async generator`; `generator async` is
        refused.
  - **Yielding the wrong type (`E0877`):**
        `yield "a"` in a `generator → int` body.

## Grammar

```ebnf
callable_posture ::= ('async' 'generator'?) | 'generator'
cede_stmt ::= 'yield' ('await' expression | expression)
```

## Example

```fab
import from "norma:console"

fn stream() generator → int {
    yield 1
    yield 2
}

main {
    console.out ⇇ "§\n"(stream())
}
```

See also: [`cursor`](cursor.md), [`yield`](yield.md), [`async`](async.md).

Fetch list: https://faberlang.org/agents/index.md
