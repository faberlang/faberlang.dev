# batch

do batch defers recoverable kernel errors to its owning catch.

**Term** `batch` · **Kind** `keyword` · **Category** `error`

## Syntax

```
do batch <block> catch <name> <block>
```

## Model

`batch` is a runtime modifier of a `do` block. A kernel launched
in the block may fail after the launch call has returned, so its recoverable
error can arrive late. In `do batch { B } catch e { H }` such an
error is deferred to the owning handler H at the block's exit; a host read
that synchronizes device data may surface it earlier. Control flow of ordinary
host code in the block is unchanged, as the exemplum shows: a `throw`
still reaches `catch`, and fatal device faults are not made catchable.

## Recommended Patterns

  - Wrap a group of kernel launches in one `do batch` with one
        `catch`, and recover or report once at the block's end.
  - Keep the modifier right after `do`:
        `do batch { ... } catch e { ... }`.

## Common Mistakes

  - **Stacking runtime modifiers (`E0363`):** a `do`
        block takes at most one of `batch`, `all`,
        `device` and `eligible`; `do batch device` and
        `do batch batch` are rejected.
  - **Expecting `batch` to catch fatal faults or panics:** it
        changes when recoverable kernel errors arrive, not what is
        recoverable.
  - **Expecting the block to repeat:** like `do`, it runs
        once; a trailing `while` is what loops.

## Grammar

```ebnf
fac_stmt ::= 'do' fac_modifier* block_stmt cape_clause? ('while' expression)?
fac_modifier ::= 'all' | 'batch' | 'device' | 'eligible' | 'pure' | 'readonly' | 'static'
```

## Example

```fab
import from "norma:console"

fn attempt(bool fail) → int {
    do batch {
        if fail {
            throw "casu"
        }

        return 1
    }
    catch err {
        return 0
    }
}

main {
    console.out ⇇ "§\n"(attempt(false))
    console.out ⇇ "§\n"(attempt(true))

    do batch {
        console.out ⇇ "§\n"("planum")
    }
    catch err {
        console.out ⇇ "§\n"("interceptum")
    }
}
```

Fetch list: https://faberlang.org/agents/index.md
