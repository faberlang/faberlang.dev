# stream

Callable posture for asynchronous generators.

**Term** `stream` · **Kind** `keyword` · **Category** `async`

## Syntax

```
fn name(…) stream → T
```

## Model

`stream` (Latin `flumen`) declares an asynchronous generator.
Its body yields values of the declared element type, and may await before
producing each value. This posture is distinct from both a finite
asynchronous function and a synchronous generator. The carrier type is
`stream<T>` (Latin `flumen<T>`), or `stream<T ⇥ E>`
when it has an alternate exit channel.

## Recommended Patterns

Use `yield await f()` to await an item before yielding it, and consume
the stream in an asynchronous context.

## Common Mistakes

The retired two-word posture `async generator` is rejected; use the
single posture `stream` instead.

## Grammar

```ebnf
callable_posture ::= 'async' | 'generator' | 'stream'
cede_stmt ::= 'yield' ('await' expression | expression)
```

## Example

```fab
import from "norma:console"

fn value() async → signed {
    return 5
}

fn values() stream → signed {
    yield await value()
}

main async {
    for from values() let n {
        console.out ⇇ "§\n"(n)
    }
}
```

See also: [`generator`](generator.md), [`async`](async.md), [`yield`](yield.md).

Fetch list: https://faberlang.org/agents/index.md
