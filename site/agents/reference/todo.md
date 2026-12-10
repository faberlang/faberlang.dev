# todo

Marks a test case as pending future work with a reason.

**Term** `todo` · **Kind** `keyword` · **Category** `testing` · **Also** `pending`

## Syntax

```
test <name> todo <reason> <block>
```

## Model

`todo "reason"` marks a case as known pending work. The runner removes
it from the executed set and reports it as skipped with the reason, so a case
for a feature that does not exist yet can be written down without turning the
suite red:
run = cases ∖ pending. The body still has
to compile; it is just never executed. The reason is a string literal, and
the report prints it.

## Recommended Patterns

  - Write the case with the assertions you intend to pass, add
        `todo "needs async support"`, and delete the modifier when the
        feature lands.
  - Name the missing piece in the reason; it is the only trace the report
        keeps.
  - Use it for unfinished features and `skip` for a case blocked
        by something else, so the two kinds of gap stay distinguishable.

## Common Mistakes

  - **Leaving it on a finished case:** the case stays skipped and
        nothing complains, so a passing test silently stops guarding.
  - **Omitting the reason or giving a non-string
        (`E0149`):** `todo 5` is refused; a string literal is
        required.
  - **Expecting it to fail until the feature exists:** the body is
        never run, so it cannot fail either.

## Grammar

```ebnf
proba_modifier ::= 'expect_failure' | 'skip' STRING | 'todo' STRING | 'only' | 'tag' STRING | 'timeout' NATURAL | 'bench' | 'repeat' NATURAL | 'flaky' NATURAL | 'only_in' STRING
```

## Example

```fab
test "async file operations" todo "needs async support" {
    assert true
}
```

See also: [`test`](test.md), [`skip`](skip.md).

Fetch list: https://faberlang.org/agents/index.md
