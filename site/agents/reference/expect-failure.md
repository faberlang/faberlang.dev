# expect_failure

Defines a single test case and its modifiers.

**Term** `expect_failure` · **Kind** `keyword` · **Category** `testing`

## Syntax

```
test <name> [modifiers] [async] <block>
```

## Model

A test case is a named proposition about the program:
$`\mathrm{pass}(c) \iff`$ the body completes without a failed assertion. Each
case runs in its own process, so one case cannot disturb another.
`test "name" modifiers { ... }` declares it at the top level of a
file or inside a `describe`. Modifiers shape how the runner treats the
case without changing its body: `tag`, `skip`, `todo`,
`only`, `only_in`, `timeout` and `repeat`. With
`expect_failure` the verdict is inverted: the case passes when the body
fails, and a body that completes cleanly is reported as a failure. An optional
`async` after the modifiers makes the test body an async context; plain
tests remain synchronous even when their suite contains async hooks.

## Recommended Patterns

- Test one behaviour per case and say it in the name:
  `test "arithmetic passes" tag "math" { assert 1 + 1 ≡ 2 }`.
- A case needs no suite; reach for `describe` only to share hooks
  or a modifier.
- Select cases with `faber test file filter`, or by tag with
  `faber test file --tag math`.

## Common Mistakes

- **Writing the name as an identifier (`E0149`):**
  `test a { ... }` is refused; the name is a string literal.
- **Giving `tag` something other than a string
  (`E0149`):** `tag 5` is refused.
- **Putting `expect_failure` on a case that passes:** it
  fails with *expected the test body to fail*.

## Grammar

```ebnf
proba_stmt ::= 'test' STRING proba_modifier* 'async'? block_stmt
proba_modifier ::= 'expect_failure' | 'skip' STRING | 'todo' STRING | 'only' | 'tag' STRING | 'timeout' NATURAL | 'bench' | 'repeat' NATURAL | 'flaky' NATURAL | 'only_in' STRING
```

## Example

```fab
test "arithmetic passes" tag "math" {
    assert 1 + 1 ≡ 2
}
```

See also: [`describe`](describe.md), [`assert`](assert.md), [`skip`](skip.md), [`todo`](todo.md).

Fetch list: https://faberlang.org/agents/index.md
