# promise

Promise-like result type associated with async finite functions.

**Term** `promise` · **Section** KEYWORDS

## Syntax

```
promise<T> | promise<T ⇥ E>
```

## What this teaches

- Async return type — `promise<T>` is the return-type wrapper for `async` functions with an `async` posture.
- Failable async return type — `promise<T ⇥ E>` preserves both the resolved value and delayed alternate channel.

## Common mistakes

- Creating a `promise<T>` but never awaiting it with `let`/`mut … ↢`, `return await`, or `await` — the promise goes unobserved.

## Grammar

```
futuraDecl :← funcDecl 'fiet'
```

## Expected output

```
promissum typus notus (promissum.expected).
```

## Example

```fab
fn pass_failable(promise<int ⇥ string> pending) → promise<int ⇥ string> {
    return pending
}

fn compute() async → int {
    return 7
}

main {
    print "promise type notus"
}
```

See also: [`async`](async.md), `future`, [`await`](await.md).

Fetch list: https://faberlang.dev/agents/index.md
