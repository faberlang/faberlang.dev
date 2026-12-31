# call

Requests the reply from a non-generator route.

**Term** `call` · **Kind** `keyword` · **Category** `endpoint`

## Syntax

```
call '@owner/pkg:op' (value)
```

## Usage

A declared route supplies the argument and result types. The caller receives the reply directly and handles any declared failure through the usual error channel. For a route that yields multiple replies, use `open` to obtain a `channel<O, R>`. Calling a generator with `call` is rejected with E1963.

A route name must be scoped, built in, or use a prefix declared under `[routes]`. The example calls its local handler. The external clock contract is declared but never invoked.

## Grammar

```ebnf
ad_expr ::= 'call' ASCII_STRING ad_opener?
ad_opener ::= '(' expression ')'
```

## Example

```fab
import from "faber:console"

answer '@demo/greetings:hello' (string name) → string {
    return "Hello, " + name
}

answer '@demo/clock:time' () external → string

main {
    let string reply ← call '@demo/greetings:hello' ("Ada")
    console.out ⇇ "§\n"(reply)
}
```

Fetch list: https://faberlang.org/agents/index.md
