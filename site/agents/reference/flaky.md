# flaky

Rejected by faber test because flaky retries are not executed.

**Term** `flaky` · **Kind** `keyword` · **Category** `testing`

## Syntax

```
flaky <number>
```

## Model

A test case is meant to be a deterministic predicate on the program. A
`flaky N` modifier would turn it into a retry policy,
∃ k ≤ N such that run k passes, and that hides real failures
behind luck. The grammar accepts `flaky` followed by an integer, but
`faber test` refuses to honour it: the case is reported as failed with
the reason *flaky retries are not executed*, and its body does not run.
This exemplum is therefore only checked, never run.

## Recommended Patterns

  - Remove the cause of the flakiness instead of retrying around it.
  - Use `repeat N` to reproduce an intermittent failure: it needs
        every run to pass.
  - While a case is under repair, mark it `skip "reason"` or
        `todo "reason"` so the suite stays honest.

## Common Mistakes

  - **Expecting retry-until-pass:** the runner does not retry; the
        modifier makes the case fail.
  - **Expecting it to tolerate failure:** it is not an
        allow-failure marker. For a case that must fail, use
        `expect_failure`.
  - **Giving a non-integer count (`E0251`):**
        `flaky "x"` is refused at parse time.

## Grammar

```ebnf
proba_modifier ::= 'expect_failure' | 'skip' STRING | 'todo' STRING | 'only' | 'tag' STRING | 'timeout' NATURAL | 'bench' | 'repeat' NATURAL | 'flaky' NATURAL | 'only_in' STRING
```

## Example

```fab
test "fragilis is rejected" flaky 1 {
    assert true
}
```

Fetch list: https://faberlang.dev/agents/index.md
