# setup

Registers a before-each test hook.

**Term** `setup` · **Kind** `keyword` · **Category** `testing`

## Syntax

```
setup <block>
```

## Model

A case with a before-each hook s and an after-each hook t runs as
s ;\ c ;\ t. `setup` supplies the prefix s: it runs before each case
of the `describe` that holds it, so every case starts from the same
prepared state without repeating the preparation. Each case runs in its own
process, so what a hook builds is rebuilt per case, not shared between them.
A plain `setup` serves only the suite's own cases; `setup all`
also reaches nested suites. Hook output is shown with
`faber test --nocapture`.

## Recommended Patterns

  - Keep one `setup` per suite for the preconditions shared by its
        cases, and leave the assertions to the cases.
  - Use `setup all` in an outer suite when nested suites need the
        same preparation.
  - Pair it with `teardown` when the preparation has effects that
        must be undone.

## Common Mistakes

  - **Expecting it to run once per suite:** it runs before every
        case, `all` or not.
  - **Expecting an outer plain `setup` to reach nested
        suites:** it does not; only `setup all` does.
  - **Putting other statements in the suite (`E0250`):** a
        suite body holds hooks, `test` cases and nested
        `describe` blocks only.

## Grammar

```ebnf
praepara_block ::= ('setup' | 'async_setup' | 'teardown' | 'async_teardown') 'all'? 'async'? block_stmt
```

## Example

```fab
import from "norma:console"

describe "hooks" {
    setup {
        console.out ⇇ "§\n"("before each")
    }
    test "sample" {
        assert true
    }
}
```

See also: [`teardown`](teardown.md), [`all`](all.md).

Fetch list: https://faberlang.org/agents/index.md
