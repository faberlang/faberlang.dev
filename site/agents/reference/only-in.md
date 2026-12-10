# only_in

Restricts a test to a named environment or target.

**Term** `only_in` · **Kind** `keyword` · **Category** `testing`

## Syntax

```
only_in <string> <string>
```

## Model

`only_in "name"` gates a case to an environment, a predicate on the
run rather than on the program:
run(c) ⇔ env = name. The environment is the
operating-system name of the host, such as `macos` or `linux`,
or an alias given on the command line with `--only-in <name>`. A case
whose name does not match is reported as skipped with the reason
*only in* that name. The environment variables of the process are not
consulted. This exemplum runs under `faber test` as skipped unless
`--only-in ci` is given.

## Recommended Patterns

  - Gate cases that need a platform or an external service:
        `test "uses epoll" only_in "linux" { ... }`.
  - Have CI pass `--only-in ci` so cases written for it run there
        and are skipped on a laptop.

## Common Mistakes

  - **Expecting a `CI` environment variable to select it:**
        only the OS name and the `--only-in` alias count.
  - **Mismatching the case:** the comparison is exact, so
        `only_in "CI"` does not match `--only-in ci`.
  - **Giving a non-string (`E0149`):**
        `only_in 5` is refused.
  - **Confusing it with `only`:** `only` focuses one
        case and takes no argument.

## Grammar

```ebnf
proba_modifier ::= 'expect_failure' | 'skip' STRING | 'todo' STRING | 'only' | 'tag' STRING | 'timeout' NATURAL | 'bench' | 'repeat' NATURAL | 'flaky' NATURAL | 'only_in' STRING
```

## Example

```fab
test "ci only" only_in "ci" {
    assert true
}
```

Fetch list: https://faberlang.dev/agents/index.md
