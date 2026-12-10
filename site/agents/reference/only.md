# only

Marks a test as the only test to run.

**Term** `only` · **Kind** `keyword` · **Category** `testing`

## Syntax

```
only
```

## Model

`only` focuses the run. If F is the set of cases marked `only`,
the executed set is
run = F when F ≠ ∅ and the whole selection otherwise.
Unmarked cases are left out of the run entirely, so a green result says
nothing about them. It exists for the edit loop, to run one case without
changing the runner's configuration.

## Recommended Patterns

  - Add it while working on one case and remove it before committing.
  - Run CI with `faber test --forbid-only`: a case still marked
        `only` then fails instead of hiding the rest of the suite.
  - To run a case without editing it, select by name or tag with a filter
        or `--tag`.

## Common Mistakes

  - **Committing it:** the other cases stop running and nothing
        complains, because the run still passes.
  - **Confusing it with `only_in`:** `only` focuses
        one case, while `only_in "ci"` gates a case to an
        environment. They are separate modifiers.
  - **Combining it with `skip`:** the case is still skipped;
        `skip` wins over focus.

## Grammar

```ebnf
proba_modifier ::= 'expect_failure' | 'skip' STRING | 'todo' STRING | 'only' | 'tag' STRING | 'timeout' NATURAL | 'bench' | 'repeat' NATURAL | 'flaky' NATURAL | 'only_in' STRING
```

## Example

```fab
test "focus me" only {
    assert true
}
```

See also: [`skip`](skip.md), [`todo`](todo.md).

Fetch list: https://faberlang.org/agents/index.md
