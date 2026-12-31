# bench

Marks a test for measured execution.

**Term** `bench` · **Kind** `keyword` · **Category** `testing`

## Syntax

```
bench
```

## Model

`bench` (`metior`) marks a test for measured execution.
It is a test modifier, placed after the test name and before its body.
`faber test` refuses to run benchmarks; the example is checked for
compilation rather than executed as an ordinary test.

## Recommended Patterns

- Give the measured test a descriptive name and keep its body focused.

## Common Mistakes

- **Using the Latin spelling in an English file:** write
  `bench`, not `metior`.
- **Expecting an ordinary test run to execute it:** benchmark
  cases are not run by `faber test`.

## Grammar

```ebnf
proba_modifier ::= 'expect_failure' | 'skip' STRING | 'todo' STRING | 'only' | 'tag' STRING | 'timeout' NATURAL | 'bench' | 'repeat' NATURAL | 'flaky' NATURAL | 'only_in' STRING
```

## Example

```fab
test "measured arithmetic" bench {
    assert 1 + 1 ≡ 2
}
```

See also: [`test`](test.md), [`timeout`](timeout.md), [`first`](first.md).

Fetch list: https://faberlang.org/agents/index.md
