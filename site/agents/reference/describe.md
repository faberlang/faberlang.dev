# describe

Groups related test cases into a named suite.

**Term** `describe` · **Kind** `keyword` · **Category** `testing` · **Also** `suite`

## Syntax

```
describe <name> [modifiers] <block>
```

## Model

A suite is a named node in a tree whose leaves are test cases:
S = (name, hooks, cases, suites).
`describe "name" { ... }` builds a node, and suites nest, so a case
is reported by its path, here `arithmetica/implicata/comparatio`. A
modifier on the suite reaches every case beneath it: a `tag` selects
them all, a `skip` skips them all. The body of a suite holds hooks,
`test` cases and nested `describe` blocks, nothing else.

## Recommended Patterns

  - Group cases by the feature they exercise, and nest a suite for a
        sub-area, as the `implicata` suite does.
  - Hang shared preparation on the suite with `setup` and
        `teardown`, instead of repeating it in each case.
  - Run part of a tree by its path:
        `faber test file arithmetica/implicata`.

## Common Mistakes

  - **Putting other statements in the suite (`E0250`):**
        `let int y ← 1` between cases is refused; hooks, cases and
        nested suites only.
  - **Naming the suite with an identifier (`E0149`):**
        `describe foo { ... }` is refused; the name is a string
        literal.
  - **Assuming a case must sit in a suite:** a top-level `test`
        is valid, so a suite is optional structure.

## Grammar

```ebnf
probandum_decl ::= 'describe' STRING proba_modifier* '{' probandum_body '}'
```

## Example

```fab
describe "arithmetica" {
    test "unum plus unum" {
        assert 1 + 1 ≡ 2
    }

    test "multiplicatio" {
        assert 3 * 4 ≡ 12
    }

    describe "implicata" {
        test "comparatio" {
            let _ x ← 10
            assert x ≽ 10
        }
    }
}
```

See also: [`test`](test.md), [`assert`](assert.md).

Fetch list: https://faberlang.org/agents/index.md
