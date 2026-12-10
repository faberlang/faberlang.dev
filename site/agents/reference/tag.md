# tag

Attaches a test tag string.

**Term** `tag` · **Kind** `keyword` · **Category** `testing`

## Syntax

```
tag <string>
```

## Model

A tag is a label, and a set of labels induces subsets of the suite:
S_t = {  c  |  t ∈ tags(c)  }.
`tag "name"` adds one to a case, a case may carry several, and a tag on
a `describe` is inherited by every case in it. A tag does not change
what the body does or how the case is judged; it only makes the case
selectable, with `faber test file --tag name`.

## Recommended Patterns

  - Tag by category, such as `"math"` or `"slow"`, and run a
        category with `--tag`.
  - Put the tag on the `describe` when the whole suite belongs to
        the category.
  - Stack tags when one case belongs to several categories:
        `tag "a" tag "b"`.

## Common Mistakes

  - **Giving something other than a string (`E0149`):**
        `tag 5` is refused.
  - **Expecting a partial match:** `--tag` compares the whole
        tag text, so `--tag mat` does not select `"math"`.
  - **Expecting a tag to change the run by itself:** without
        `--tag` the case runs like any other.

## Grammar

```ebnf
proba_modifier ::= 'expect_failure' | 'skip' STRING | 'todo' STRING | 'only' | 'tag' STRING | 'timeout' NATURAL | 'bench' | 'repeat' NATURAL | 'flaky' NATURAL | 'only_in' STRING
```

## Example

```fab
test "tagged case" tag "focus" {
    assert true
}
```

See also: [`only`](only.md), [`timeout`](timeout.md).

Fetch list: https://faberlang.org/agents/index.md
