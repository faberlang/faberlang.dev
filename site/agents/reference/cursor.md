# cursor

The generator posture word marks a synchronous stream function.

**Term** `cursor` · **Section** KEYWORDS

## Syntax

```
fn name() generator → T
```

## What this teaches

- Preferred stream posture — write `generator` for a synchronous stream or `async generator` for an asynchronous stream.
- The `generator` posture word follows the function parameters.

## Common mistakes

- Using `yield` outside a stream body — `yield` is valid only inside `generator` or `async generator` bodies.

## Grammar

```
callablePosture :← 'fiunt' | 'fiet' 'fiunt'
```

## Expected output

```
Scalar stdout smoke (see body).
```

## Backend

```
Cross-ref: futura/futura.fab, itera/cursor-iteratio.fab; Go whitelist: cursor/cursor.fab.
```

## Example

```fab
fn stream() generator → int {
    yield 1
    yield 2
}

main {
    print stream()
}
```

See also: [`generator`](generator.md), [`async`](async.md), [`yield`](yield.md).

Fetch list: https://faberlang.dev/agents/index.md
