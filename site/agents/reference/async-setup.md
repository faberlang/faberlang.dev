# async_setup

Registers an async before-each test hook.

**Term** `async_setup` · **Kind** `keyword` · **Category** `testing`

## Syntax

```
async_setup <block>
```

## Model

`async_setup` is the before-each hook of the `describe` that
holds it, marked asynchronous, with the same place in the lifecycle as
`setup`: a case runs as s ;\ c ;\ t and the hook is the leading s.
`setup async` is a second spelling of the same hook. The marker records
the kind of hook; it does not turn the body into an async context. Each case
runs in its own process, so the hook runs again before every case.

## Recommended Patterns

  - Pair it with `async_teardown` so the two ends of each case
        match.
  - Write the modifiers in the order the grammar fixes: `all`, then
        `async`, as in `setup all async { ... }`.
  - Prefer plain `setup` when the preparation has no asynchronous
        part.

## Common Mistakes

  - **Swapping the order of the modifiers (`E0113`):**
        `setup async all { ... }` is refused; `all` comes
        before `async`.
  - **Expecting an await binding in the body (`E0833`):** the
        hook body is not an async context, so `↢` is refused there.
  - **Confusing it with `async_teardown`:** they sit at
        opposite ends of each case.

## Grammar

```ebnf
praepara_block ::= ('setup' | 'async_setup' | 'teardown' | 'async_teardown') 'all'? 'async'? block_stmt
```

## Example

```fab
import from "norma:console"

describe "async hooks" {
    async_setup {
        console.out ⇇ "§\n"("before each async")
    }
    test "sample" {
        assert true
    }
}
```

See also: [`setup`](setup.md), [`async_teardown`](async-teardown.md).

Fetch list: https://faberlang.dev/agents/index.md
