# repeat

Runs a test N times and passes only if every run passes.

**Term** `repeat` · **Kind** `keyword` · **Category** `testing`

## Syntax

```
repeat <number>
```

## Model

`repeat N` runs the case N times and requires every run to pass:
pass(c) ⇔ ⋀_{i=1}^{N} pass(c_i). That is a
conjunction, the opposite of a retry, which would be a disjunction. The runner
stops at the first run that does not pass and reports that run's verdict, and
the case counts as one row in the summary however many runs it needed. The
count must be positive.

## Recommended Patterns

  - Use it to expose an intermittent failure: a case that passes once but
        fails now and then will fail under `repeat 20`.
  - Keep the count small for cases that are slow, since each run pays the
        full cost.

## Common Mistakes

  - **Treating it as retry-until-pass:** one failing run fails the
        case.
  - **Giving a non-integer count (`E0251`):**
        `repeat "x"` is refused at parse time.
  - **Giving a count of zero or less:** the runner fails the case
        with *repete requires a positive count*.
  - **Confusing it with a loop:** `repeat N` is a test
        modifier written before the block, not a statement inside it.

## Grammar

```ebnf
proba_modifier ::= 'expect_failure' | 'skip' STRING | 'todo' STRING | 'only' | 'tag' STRING | 'timeout' NATURAL | 'bench' | 'repeat' NATURAL | 'flaky' NATURAL | 'only_in' STRING
```

## Example

```fab
test "two passing runs" repeat 2 {
    assert true
}
```

See also: [`flaky`](flaky.md).

Fetch list: https://faberlang.dev/agents/index.md
