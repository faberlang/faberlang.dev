# trapped

The result of a capture boundary: trap { ... } reifies the error channel into a value read by match.

**Term** `trapped` · **Kind** `type` · **Category** `error` · **Also** `fault`, `error`, `result`

## Syntax

```
trapped<R, T>
```

## Model

A failable computation has two disjoint exit channels: normal return
(→ R) and the checked error channel (`⇥ T`). Unchecked failure
(`panic` / `assert`) sits outside this model and is never
captured by `trap`.

The capture boundary `trap { ... }` evaluates its block and reifies
the dual-channel exit into a single tagged sum (coproduct) value, where the
block's trailing expression supplies R:

```text

  (→ R  |  `⇥`\ T)  ⇝ 
  trapped⟨ R, T ⟩
   =  returned(R)  ⊔  thrown(T).

```

Because the sum is tagged rather than an untagged type union, R = T is
legal (for example, `trapped<string, string>`): discrimination is
carried by the variant tags `returned` and `thrown`, read with
`match`.

## Recommended Patterns

  - Declare failable functions with `→ R ⇥ T` instead of returning a
        wrapper type; standard-library fault types (such as `IoFault`)
        live in `norma:fault` (`faber doc norma:fault`).
  - Choose the lightest handler for the call site: `call() ⊥ default`
        for an inline fallback, `do { ... } catch err { ... }` for
        statement-level recovery, or `trap { ... }` when the two exits
        must be stored, returned, or inspected as a value.
  - Destructure `trapped<R, T>` exhaustively with
        `match` over `case returned let v` and
        `case thrown let e`.

## Common Mistakes

  - **Matching payload types instead of variant tags (`E0870`):**
        writing `case int` / `case string` fails because
        `trapped<R, T>` is a tagged sum; arm heads must name
        `returned` and `thrown`.
  - **Expecting `trap` to catch `panic` or `assert`:**
        `trap` intercepts only the checked `⇥` channel; panics
        remain fatal.
  - **Leaving a failable call unhandled outside `trap` (`E1137`):**
        every `⇥` call outside a `trap` / `do`/`catch`
        boundary requires `⊥ default` or an enclosing `⇥ E` channel.

## Grammar

```ebnf
capta_expr ::= 'trap' block_stmt
```

## Example

```fab
import from "norma:console"

fn half(int n) → int ⇥ string {
    if n % 2 ≢ 0 {
        throw "odd"
    }

    return n / 2
}

fn twin() → string ⇥ string {
    return "value"
}

main {
    let _ missed ← trap {
        half(7)
    }

    match missed {
        case returned let value {
            console.out ⇇ "§\n"("returned §"(value))
        }
        case thrown let err {
            console.out ⇇ "§\n"("thrown §"(err))
        }
    }

    let _ made ← trap {
        half(8)
    }

    match made {
        case returned let value {
            console.out ⇇ "§\n"("returned §"(value))
        }
        case thrown let err {
            console.out ⇇ "§\n"("thrown §"(err))
        }
    }

    let _ twinned ← trap {
        twin()
    }

    match twinned {
        case returned let value {
            console.out ⇇ "§\n"("twin returned §"(value))
        }
        case thrown let error {
            console.out ⇇ "§\n"("twin thrown §"(error))
        }
    }
}
```

See also: [`match`](match.md), [`throw`](throw.md), [`catch`](catch.md).

Fetch list: https://faberlang.org/agents/index.md
