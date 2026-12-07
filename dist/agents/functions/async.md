# Async

The `async` posture word follows the parameter list, before `→`. Calling an
`async` function returns a `promise<T>` (or `promise<T ⇥ E>` when failable).
The async program entry is `main async`.

Inside `main async` or an `async` function, resolve a promise with:

- `let T x ↢ fut` / `mut T x ↢ fut` — await-directed declaration initializer (`let T ? ↢ fut` awaits and discards).
- `let T x ← await fut` / `mut T x ← await fut` — declaration with `await` (also supports array and object destructuring).
- `return await fut` — await and return from an `async` function.
- `yield await fut` — await and yield from an `async generator` function.
- `await fut` — await and discard a non-failable promise as a statement.

`await` is not a nested expression operator (`E1850`); bind or return it
directly.

```faber locale=en
import from "norma:console"

fn fetch_answer() async → int {
    return 42
}

fn forward_answer() async → int {
    return await fetch_answer()
}

fn stream_answers() async generator → int {
    yield await fetch_answer()
}

main async {
    let int answer ↢ fetch_answer()
    let int forwarded ← await forward_answer()
    console.print("§ §"(answer, forwarded))
    for from stream_answers() let item {
        console.print("§"(item))
    }
}
```

Parent: https://faberlang.dev/agents/functions.md
Next: https://faberlang.dev/agents/functions/entry.md
