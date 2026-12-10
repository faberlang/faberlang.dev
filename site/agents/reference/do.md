# do

Starts a scoped breakable block, optionally with an error handler.

**Term** `do` · **Kind** `keyword` · **Category** `error`

## Syntax

```
do <block> [catch <name> <block>]
```

## Model

`do { B }` is a scoped, breakable block: it runs B once and
completes. A `break` in B leaves the block early. Adding
`catch e { H }` closes the block's error channel: a throw out of B
ends B and runs H with the thrown value. A trailing `while c`
turns the block into a body-first loop that runs B, then tests c.

## Recommended Patterns

  - Use `do { ... } catch e { ... }` for statement-level
        recovery when a failable call must be handled locally.
  - Put the block inside a loop for per-iteration recovery, so one
        failing item does not stop the others.
  - Use `do { ... } while c` when the body must run before the
        first test.

## Common Mistakes

  - **Expecting `do` to repeat:** without a trailing
        `while`, it runs once.
  - **Putting `catch` after `while`
        (`E0362`):** the handler belongs to the block and comes before
        the loop condition.
  - **Using `continue` in a plain `do` block
        (`E1510`):** `continue` needs a loop; `break`
        alone may leave the block.
  - **Leaving a failable call outside any handler
        (`E1137`):** wrap it in `do` / `catch`, give it
        `⊥ default`, or declare `⇥ E`.

## Grammar

```ebnf
fac_stmt ::= 'do' fac_modifier* block_stmt cape_clause? ('while' expression)?
cape_clause ::= 'catch' IDENTIFIER block_stmt
```

## Example

```fab
import from "norma:console"

main {
    do {
        console.out ⇇ "§\n"("Block executed successfully")
    }
    catch err {
        console.out ⇇ "§\n"("Caught error: §"(err.nuntius))
    }

    mut int attempts ← 0

    do {
        attempts ← attempts + 1
        console.out ⇇ "§\n"("Attempt §"(attempts))

        if attempts ≡ 2 {
            throw "Simulated failure"
        }
    }
    catch err {
        console.out ⇇ "§\n"("Failed on attempt §: §"(attempts, err.nuntius))
    }
}
```

See also: [`for`](for.md), [`catch`](catch.md), [`lambda`](lambda.md), [`continue`](continue.md).

Fetch list: https://faberlang.dev/agents/index.md
