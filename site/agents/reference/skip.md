# skip

Marks a test case as skipped with a reason.

**Term** `skip` · **Kind** `keyword` · **Category** `testing`

## Syntax

```
test <name> skip <reason> <block>
```

## Model

`skip "reason"` removes a case from the executed set while keeping it
in the report: run = cases ∖ skipped.
The reason is mandatory, so every exclusion documents itself, and the case
shows up as a skipped row carrying that reason. The body is still compiled and
type-checked; this exemplum's body, `assert false`, would fail if it
ran, and it does not run. Placed on a `describe`, the modifier skips
every case in the suite.

## Recommended Patterns

  - Skip with a reason that names the blocker:
        `test "database connection" skip "blocked" { ... }`.
  - Skip a whole suite by putting `skip "reason"` on its
        `describe`.
  - Treat it as temporary: a skipped case guards nothing, so remove the
        modifier as soon as the blocker is gone.

## Common Mistakes

  - **Leaving out the reason (`E0149`):**
        `test "a" skip { ... }` is refused; a string literal must
        follow.
  - **Expecting a skipped body to be ignored by the compiler:** a
        type error inside it is still reported (for example `E0900`).
  - **Combining it with `only`:** the case stays skipped;
        `skip` wins over focus.

## Grammar

```ebnf
proba_modifier ::= 'expect_failure' | 'skip' STRING | 'todo' STRING | 'only' | 'tag' STRING | 'timeout' NATURAL | 'bench' | 'repeat' NATURAL | 'flaky' NATURAL | 'only_in' STRING
```

## Example

```fab
test "database connection" skip "blocked" {
    assert false
}
```

See also: [`test`](test.md), [`todo`](todo.md).

Fetch list: https://faberlang.org/agents/index.md
