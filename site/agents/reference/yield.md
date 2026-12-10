# yield

Yields one value from a generator.

**Term** `yield` · **Kind** `keyword` · **Category** `async`

## Syntax

```
yield <expression>
```

## Model

A generator is a function whose result is a sequence x_1, x_2, … rather
than one value. Each `yield` (Latin `cede`) appends one element
and suspends the body; the next request resumes it after that statement. The
statement takes one expression of the declared element type, and the posture
word `generator` after the parameter list is what permits it. The call
returns an `iterator<T>` over the yielded values. Treat the sequence of
values as the contract and not the time at which the body runs.

`yield` is not `await`. Waiting for a promise is `await`;
an `async generator` that must wait before it produces an item combines
the two as `yield await f()` (Latin `cede exspecta f()`).

## Recommended Patterns

  - Declare `fn stream() generator → int { yield 1 yield 2 }` and
        read it with `for from stream() let x`.
  - Use `async generator → T` and `yield await f()` when
        each item needs a promise.
  - Bind the call to an `iterator<T>` when it is passed around
        before it is read.

## Common Mistakes

  - **Yielding outside a generator body (`E0850`):** a plain
        function and `main` both refuse `yield`.
  - **Yielding the wrong type (`E0877`):**
        `yield "a"` in a `generator → int` body.
  - **Using `yield` to wait (`E0877`):** in an
        `async generator`, `yield f()` tries to yield the
        promise itself; write `yield await f()`.
  - **Reading the call as one value (`E0877`,
        `E0900`):** `let int x ← stream()` stores an iterator in
        an `int`.

## Grammar

```ebnf
cede_stmt ::= 'yield' ('await' expression | expression)
callable_posture ::= ('async' 'generator'?) | 'generator'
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

See also: [`cursor`](cursor.md), [`generator`](generator.md), [`async`](async.md).

Fetch list: https://faberlang.dev/agents/index.md
