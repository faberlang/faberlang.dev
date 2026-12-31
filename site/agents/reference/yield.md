# yield

Produces one element of a generator or stream.

**Term** `yield` · **Kind** `keyword` · **Category** `async`

## Syntax

```
yield <expression> | yield await <future>
```

## Usage

A `generator` can yield successive values. A `stream` can also suspend, so `yield await` can wait for the next element. A finite `async` function returns a single result.

## Grammar

```ebnf
cede_stmt ::= 'yield' ('await' expression | expression)
callable_posture ::= 'async' | 'generator' | 'stream'
```

## Example

```fab
import from "norma:console"

fn stream() generator → signed {
    yield 1
    yield 2
}

main {
    console.out ⇇ "§\n"(stream())
}
```

See also: [`cursor`](cursor.md), [`generator`](generator.md), [`async`](async.md).

Fetch list: https://faberlang.org/agents/index.md
