# timeout

Sets a wall-clock timeout in seconds for a test modifier.

**Term** `timeout` · **Kind** `keyword` · **Category** `testing`

## Syntax

```
timeout <number>
```

## Model

`timeout N` bounds a case by wall-clock time, in whole seconds:
pass(c) ⇔ t(c) ≤ N and the body completes. A case that is
still running at the deadline is stopped and reported as failed with
*test exceeded its wall-clock timeout*. The bound applies to each run, so
it composes with `repeat`. Without the modifier a case has no deadline
unless `faber test --test-timeout` sets a default.

## Recommended Patterns

  - Put a generous bound on cases that loop, wait or do I/O, so a hang
        fails fast instead of stalling the suite.
  - Set a blanket default with `--test-timeout` and use
        `timeout` only for the cases that need more or less.

## Common Mistakes

  - **Giving a non-integer bound (`E0251`):**
        `timeout "x"` is refused at parse time, and the unit is whole
        seconds.
  - **Giving zero or a negative bound:** the runner fails the case
        with *temporis requires a positive wall-clock timeout*.
  - **Expecting a timeout to skip the case:** an expired deadline is
        a failure, not a skip.

## Grammar

```ebnf
proba_modifier ::= 'expect_failure' | 'skip' STRING | 'todo' STRING | 'only' | 'tag' STRING | 'timeout' NATURAL | 'bench' | 'repeat' NATURAL | 'flaky' NATURAL | 'only_in' STRING
```

## Example

```fab
test "timed case" timeout 5 {
    assert true
}
```

See also: [`bench`](bench.md), [`repeat`](repeat.md).

Fetch list: https://faberlang.dev/agents/index.md
