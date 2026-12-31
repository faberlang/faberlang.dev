# answer

Declares a route handler or an external route contract.

**Term** `answer` · **Kind** `keyword` · **Category** `endpoint`

## Syntax

```
answer '@owner/pkg:op' (T input) → R { … }
```

## Usage

A handler supplies the implementation of a scoped route. A declaration with `external` supplies the interface of a host operation and omits the body. Write the full scope or declare a prefix in `[routes]`. Calling a non-generator handler returns its reply directly. A generator handler produces a stream accessed with `open`.

## Grammar

```ebnf
answer_decl ::= annotation* 'answer' ASCII_STRING '(' param_list ')' func_modifier* (callable_posture? return_clause? alternate_exit_clause? statement_body | 'external' callable_posture? return_clause? alternate_exit_clause?)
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

See also: [`call`](call.md).

Fetch list: https://faberlang.org/agents/index.md
