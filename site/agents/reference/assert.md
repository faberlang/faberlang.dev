# assert

Asserts that a condition is true at runtime.

**Term** `assert` · **Kind** `keyword` · **Category** `testing`

## Syntax

```
assert <expression> [panic <expression>]
```

## Model

An assertion states a proposition P that must hold at that point. If
P is true, control continues; if it is false, the computation stops with a
failure that is not a value and cannot be caught:
assert(P) = skip when P, and ⊥ otherwise. An
optional `panic` clause supplies the message shown on failure. Under
`faber test` each case runs in its own process, so a failed assertion
fails that case only. An assertion is ordinary code: the `main` below
uses it too, outside any test.

## Recommended Patterns

  - State one invariant per assertion and add a message when the failing
        value would not be obvious:
        `assert x ≡ 10 panic "x must be ten"`.
  - Put the checks of a behaviour in a `test` case, so
        `faber test` reports each one by name.
  - To check a failure path, capture the failure with
        `do { ... } catch` and assert on what was caught, rather than
        asserting inside the failing call.

## Common Mistakes

  - **Writing the message without `panic` (`E0097`):**
        `assert x ≡ 10 "msg"` is refused; the form is
        `assert cond panic message`.
  - **Asserting a non-boolean (`E0828`):**
        `assert x` with an `int` `x` is refused; compare
        it, as in `assert x ≻ 0`.
  - **Trying to catch a failed assertion:** it aborts instead of
        reporting an error value, so no handler sees it.

## Grammar

```ebnf
adfirma_stmt ::= 'assert' expression ('panic' expression)?
```

## Example

```fab
test "assertions validate invariants" {
    let int x ← 10
    assert x ≻ 0
    assert x ≡ 10 panic "x decem esse debet"
    let string nomen ← "Marcus"
    assert nomen ≡ "Marcus"
    assert nomen ≢ "" panic "nomen vacuum non sit"
    let bool viget ← true
    assert viget
    assert viget ≡ true panic "vigere debet"
}

main {
    let int x ← 10

    assert x ≻ 0

    assert x ≡ 10 panic "x decem esse debet"

    let string nomen ← "Marcus"
    assert nomen ≡ "Marcus"
    assert nomen ≢ "" panic "nomen vacuum non sit"

    let bool viget ← true
    assert viget
    assert viget ≡ true panic "vigere debet"
}
```

See also: [`test`](test.md), [`do`](do.md), [`catch`](catch.md).

Fetch list: https://faberlang.org/agents/index.md
