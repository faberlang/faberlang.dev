# Async

The `async` posture word follows the parameter list, before `→`. Calling an
`async` function returns a `async<T>` (or `async<T ⇥ E>` when failable).
The async program entry is `main async`.

Inside `main async` or an `async` function, resolve a promise with:

- `let T x ↢ fut` / `mut T x ↢ fut` — await-directed declaration initializer (`let T ? ↢ fut` awaits and discards).
- `let T x ← await fut` / `mut T x ← await fut` — declaration with `await` (also supports array and object destructuring).
- `return await fut` — await and return from an `async` function.
- `yield await fut` — await and yield from a `stream` function.
- `await fut` — await and discard a non-failable promise as a statement.

`stream` declares an asynchronous generator; `async generator` is retired
with `E0282`. A stream is consumed in an asynchronous context.

`await` is not a nested expression operator (`E1850`); bind or return it
directly.

```faber locale=en
import from "faber:console"

fn fetch_answer() async → signed {
    return 42
}

fn forward_answer() async → signed {
    return await fetch_answer()
}

fn stream_answers() stream → signed {
    yield await fetch_answer()
}

main async {
    let signed answer ↢ fetch_answer()
    let signed forwarded ← await forward_answer()
    console.print("§ §"(answer, forwarded))
    for from stream_answers() let item {
        console.print("§"(item))
    }
}
```

Parent: https://faberlang.org/agents/functions.md
Next: https://faberlang.org/agents/functions/entry.md
