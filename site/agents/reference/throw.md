# throw

Throws a recoverable error.

**Term** `throw` · **Kind** `keyword` · **Category** `error`

## Syntax

```
throw <expression>
```

## Model

A failable function has two disjoint exit channels, a normal return
(→ R) and a checked error exit (`⇥ T`). `throw e` takes the
second one: it abandons the current computation and delivers e ∈ T to the
nearest handler, either an enclosing `do` / `catch` or the
caller through the function's `⇥ T`. It is a recoverable exit and
distinct from `panic`, which is fatal.

## Recommended Patterns

  - Declare the channel in the signature, `fn f(...) → R ⇥ E`,
        and use a `union` of variants for `E` when callers must
        tell failures apart.
  - Throw a typed variant (`throw variant Invalid { ... }`)
        rather than a bare string on public operations.
  - Use `require` / `reject` for parameter checks; keep
        `throw` for failures found mid-way.

## Common Mistakes

  - **Throwing without a channel (`E0889`):** `throw`
        needs an enclosing `do` / `catch` or a function with a
        `⇥` type.
  - **Throwing the wrong type (`E0890`):** the thrown value
        must match the declared `⇥ T`.
  - **Calling a failable function unhandled (`E1137`):**
        the caller must catch, use `⊥ default`, or declare its own
        `⇥ E`.

## Grammar

```ebnf
iace_stmt ::= iace_expr | iace_guarded_expr
iace_expr ::= ('throw' | 'panic') expression
```

## Example

```fab
import from "norma:console"

main {
    do {
        throw "Something went wrong"
    }
    catch err {
        console.out ⇇ "§ §\n"("Caught:", err)
    }

    let int code ← 404

    do {
        throw "Error code: §"(code)
    }
    catch err {
        console.out ⇇ "§ §\n"("Caught:", err)
    }

    let int value ← -5

    do {
        if value ≺ 0 {
            throw "Value must be non-negative"
        }

        console.out ⇇ "§\n"("Value is valid")
    }
    catch err {
        console.out ⇇ "§ §\n"("Validation failed:", err)
    }
}
```

See also: [`⇥`](exit-arrow.md), [`catch`](catch.md), [`panic`](panic.md), [`return`](return.md).

Fetch list: https://faberlang.dev/agents/index.md
