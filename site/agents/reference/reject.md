# reject

Reject a condition or throw a recoverable error.

**Term** `reject` · **Kind** `keyword` · **Category** `error`

## Syntax

```
reject <expression> throw <expression>
```

## Model

`reject c throw e` is the negative form of a precondition: if the
condition c holds, the function leaves by its checked error exit with
e ∈ T, and otherwise it continues. It is the contrapositive of
`require`: `reject c throw e` is
`require ¬c throw e`, which lowers to `if c { throw e }`. Both
need the error channel `⇥ E` of the function.

## Recommended Patterns

  - Name the failing condition directly,
        `reject value ≺ 0 throw ...`, instead of negating a
        `require`.
  - Throw a typed variant of the function's error union,
        `throw variant Invalid { causa ← "..." }`, so callers can
        match on it.
  - Use it at the top of a function, as a precondition ladder.

## Common Mistakes

  - **Using it without `⇥` (`E0889`):** like
        `throw`, it needs an enclosing function with an error channel.
  - **Reading it as `require`:** `reject` fails when
        the condition holds.
  - **Leaving out the `throw` part (`E0235`):**
        `reject c` must be followed by `throw` and a value.
  - **A payload of the wrong type (`E0890`):** the thrown
        value must match the declared `⇥ E`.

## Grammar

```ebnf
reice_stmt ::= 'reject' expression 'throw' expression
```

## Example

```fab
union GuardError {
    Invalid {
        string causa
    }
}

fn guarded(int value) → int ⇥ GuardError {
    reject value ≺ 0 throw variant Invalid { causa ← "value must not be negative" }

    return value
}

test "true path is recoverable" {
    do {
        let int dropped ← guarded(-1)
        assert false panic "true path must throw"
    }
    catch err {
    }
}

main {
    do {
        let int ok ← guarded(1)
        assert ok ≡ 1
    }
    catch err {
        assert false panic "success path must not throw"
    }
}
```

See also: [`require`](require.md), [`assert`](assert.md), [`throw`](throw.md), [`catch`](catch.md), [`⇥`](exit-arrow.md).

Fetch list: https://faberlang.dev/agents/index.md
