# async

Declares an asynchronous function with one eventual result.

**Term** `async` · **Kind** `keyword` · **Category** `async`

## Syntax

```
fn name(…) async → T
```

## Usage

Calling this function produces an `async<T>`. A failable declaration with `⇥ E` produces `async<T ⇥ E>`. Await it at a statement boundary, for example `let T result ↢ pending` or `return await pending`. Use `stream` for an asynchronous sequence and `generator` for a synchronous one.

## Grammar

```ebnf
callable_posture ::= 'async' | 'generator' | 'stream'
entry_header ::= ('args' IDENTIFIER)? 'async'? ('exit' expression)?
praepara_block ::= ('setup' | 'async_setup' | 'teardown' | 'async_teardown') 'all'? 'async'? block_stmt
```

## Example

```fab
import from "norma:console"

fn answer() async → signed {
    return 42
}

main async {
    let _ reply ↢ answer()
    console.out ⇇ "§\n"(reply)
}
```

See also: [`promissum`](promissum.md), [`await`](await.md).

Fetch list: https://faberlang.org/agents/index.md
