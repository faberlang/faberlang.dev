# async_teardown

Registers an async after-each test hook.

**Term** `async_teardown` · **Kind** `keyword` · **Category** `testing`

## Syntax

```
async_teardown <block>
```

## Model

`async_teardown` is the after-each hook of the `describe` that
holds it, marked asynchronous, with the same place in the lifecycle as
`teardown`: a case runs as s ;\ c ;\ t and the hook is the final
t. `teardown async` is a second spelling of the same hook. The
marker records the kind of hook; it does not turn the body into an async
context. Each case runs in its own process, and the hook runs only after a
body that completes.

## Recommended Patterns

  - Pair it with `async_setup` so the two ends of each case match.
  - Write the modifiers in the order the grammar fixes: `all`, then
        `async`, as in `teardown all async { ... }`.
  - Prefer plain `teardown` when the cleanup has no asynchronous
        part.

## Common Mistakes

  - **Swapping the order of the modifiers (`E0113`):**
        `teardown async all { ... }` is refused; `all` comes
        before `async`.
  - **Expecting an await binding in the body (`E0833`):** the
        hook body is not an async context, so `↢` is refused there.
  - **Confusing it with `async_setup`:** they sit at opposite
        ends of each case.

## Grammar

```ebnf
praepara_block ::= ('setup' | 'async_setup' | 'teardown' | 'async_teardown') 'all'? 'async'? block_stmt
```

## Example

```fab
import from "norma:console"

describe "async hooks" {
    async_teardown {
        console.out ⇇ "§\n"("after each async")
    }
    test "sample" {
        assert true
    }
}
```

See also: [`teardown`](teardown.md), [`async_setup`](async-setup.md).

Fetch list: https://faberlang.dev/agents/index.md
