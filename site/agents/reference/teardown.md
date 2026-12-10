# teardown

Registers an after-each test hook.

**Term** `teardown` · **Kind** `keyword` · **Category** `testing`

## Syntax

```
teardown <block>
```

## Model

A case with a before-each hook s and an after-each hook t runs as
s ;\ c ;\ t. `teardown` supplies the suffix t: it runs after each
case of the suite that holds it, to undo what the case or its
`setup` left behind. Each case runs in its own process, so a hook's
effects are rebuilt per case, not shared. The hook runs after a body that
completes; after a failed assertion, which aborts the case, it does not run.
Hook output is shown with `faber test --nocapture`.

## Recommended Patterns

  - Pair each `teardown` with the `setup` that creates the
        state it removes, inside the same `describe`.
  - Use `teardown all` when nested suites need the same cleanup.
  - Do not rely on it to clean up after failures: make the matching
        `setup` start from a clean state instead.

## Common Mistakes

  - **Expecting it to run after a failing case:** a failed assertion
        aborts the case and the hook is skipped.
  - **Mixing it up with `setup`:** they sit at opposite ends
        of each case.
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
    teardown {
        console.out ⇇ "§\n"("after each")
    }
    test "sample" {
        assert true
    }
}
```

See also: [`setup`](setup.md), [`all`](all.md).

Fetch list: https://faberlang.org/agents/index.md
