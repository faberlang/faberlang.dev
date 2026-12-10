# require

Require a condition or throw a recoverable error.

**Term** `require` · **Kind** `keyword` · **Category** `error`

## Syntax

```
require <expression> throw <expression>
```

## Model

`require c throw e` states a precondition as a recoverable check: if
the condition c holds the function continues, and if it fails the function
leaves by its checked error exit with e ∈ T. It is the recoverable twin of
`assert`: a failed `assert` is fatal, a failed `require`
is an error value a caller can handle. It needs the error channel
`⇥ E`.

## Recommended Patterns

  - Open a failable function with its `require` lines, then do the
        work under those conditions.
  - Throw a typed variant, `throw variant Invalid { causa ← ... }`,
        over a `union` error type so callers can match it.
  - Use `reject` when the failing case is easier to say than its
        negation.

## Common Mistakes

  - **Using it without `⇥` (`E0889`):** like
        `throw`, it needs an enclosing function with an error channel.
  - **Omitting `throw` (`E0237`):**
        `require c` alone is not a statement; the thrown value follows
        `throw`.
  - **A non-Boolean condition (`E1112`):**
        `require x throw ...` over an `int` needs a comparison.
  - **Using it where a fatal check is meant:** use `assert`
        for conditions that no caller should handle.

## Grammar

```ebnf
requirit_stmt ::= 'require' expression 'throw' expression
```

## Example

```fab
union GuardError {
    Invalid {
        string causa
    }
}

fn guarded(int value) → int ⇥ GuardError {
    require value ≻ 0 throw variant Invalid { causa ← "value must be positive" }

    return value
}

test "false path is recoverable" {
    do {
        let int dropped ← guarded(0)
        assert false panic "false path must throw"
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

See also: [`assert`](assert.md), [`throw`](throw.md), [`catch`](catch.md), [`⇥`](exit-arrow.md).

Fetch list: https://faberlang.org/agents/index.md
