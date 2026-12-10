# call

`call` opens a `channel` endpoint and materializes the stream with an explicit `conversion` target.

**Term** `call` · **Kind** `keyword` · **Category** `endpoint`

## Syntax

```
call 'runtime:echo' (payload) ↦ string
```

## Model

`call 'module:route'` (Latin `ad`) names a capability by a static
route, a pair `module:operation` written as an ASCII string literal. The
optional `(expr)` after it is the opener: the first request sent to that
endpoint. The result is not a value of the reply's type but a conversation
handle (`channel`, Latin `sermo`), a stream of frames that flows
back from the endpoint.

`↦ T` materializes that stream. It reads the frames and converts them to
the stated type, channel → T, which is why the target type must
match what the endpoint returns. In the exemplum the `runtime:echo`
endpoint returns the opener as one text frame, so `↦ string` yields the
opener back.

## Recommended Patterns

  - Write the whole exchange as one expression with its target type:
        `call 'runtime:echo' (payload) ↦ string`.
  - Keep the handle as a `channel` only when the frames are read
        piecewise, with `s.send<T>()` and `s.receive<T>()`.
  - Treat a route as a typed contract: pick the `↦` target from the
        endpoint's documented reply, not by trial.

## Common Mistakes

  - **A route that is not an ASCII literal in single quotes
        (`E0094`):** `call route`, with a variable, and
        `call "runtime:echo"`, with double quotes, are both refused.
  - **Leaving the opener open (`E0095`):** the optional
        opener is closed with `)`.
  - **Dropping `↦ T` (`E0877`):**
        `let string t ← call 'runtime:echo' ("x")` stores a handle in a
        string slot; add the conversion.
  - **Expecting a misspelled route to be caught while checking:** the
        route is resolved when the call runs, so an unknown route fails at run
        time, not at `faber check`.

## Grammar

```ebnf
ad_expr ::= 'call' ASCII_STRING ad_opener?
ad_opener ::= '(' expression ')'
```

## Example

```fab
main {
    let string t ← call 'runtime:echo' ("salve, munde") ↦ string
    assert t ≡ "salve, munde"
}
```

See also: `conversio`.

Fetch list: https://faberlang.dev/agents/index.md
