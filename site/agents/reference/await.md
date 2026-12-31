# await

Suspends at a statement boundary until the asynchronous result is available.

**Term** `await` · **Kind** `keyword` · **Category** `async`

## Syntax

```
await pending | let T result ↢ pending | return await pending
```

## Usage

A finite asynchronous call produces `async<T>` or `async<T ⇥ E>`. Use `await` at a statement boundary. A `stream` can also use `yield await`. Handle a failure from the awaited operation through the usual error channel.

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

fn answer() async → signed {
    return 1
}

main async {
    await answer()
    console.out ⇇ "§\n"("done")
}
```

See also: [`return`](return.md), [`async`](async.md), [`promissum`](promissum.md).

Fetch list: https://faberlang.org/agents/index.md
