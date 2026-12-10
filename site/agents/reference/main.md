# main

Declares the synchronous program entry point.

**Term** `main` · **Kind** `keyword` · **Category** `function` · **Also** `entry`

## Syntax

```
main <block>
```

## Model

A program is a set of declarations together with one distinguished entry.
`main { ... }` is that entry: the runner starts it once, after the
module's declarations are in scope. It is a block run by the runner rather than a
function that other code calls, and it takes no ordinary parameters.
Variants add to it in a fixed order: `main args name` for parsed
arguments, `main async` for an asynchronous entry, and
`exit e` for the status.

## Recommended Patterns

  - Put declarations at the top level and the work in the entry:
        `main { helper() }`.
  - Keep the entry short and let named functions do the computing.
  - Use `main args args` when the program reads its command line,
        and `main async` when it awaits.

## Common Mistakes

  - **Executable statements beside the entry (`E0764`):** a
        top-level statement such as a print is never run; a module holds
        declarations only, and `let` at module level is
        `E1642`.
  - **Declaring `fn main()` instead:** it checks as an
        ordinary function, but `faber run` then reports that the program
        has no entry.
  - **Writing parentheses or a result (`E0113` /
        `E1513`):** `main() { }` is not the entry form, and
        `return 5` needs a declared result type; use `exit`.
  - **A generator entry (`E0361`):** an entry is plain or
        `async`, never `generator`.

## Grammar

```ebnf
incipit_stmt ::= 'main' entry_header block_stmt
entry_header ::= ('args' IDENTIFIER)? 'async'? ('exit' expression)?
```

## Example

```fab
import from "norma:console"

test "do nothing deliberately" {
    pass
}

main {
    console.out ⇇ "§\n"("ingressus")
}
```

See also: [`fn`](fn.md), [`import`](import.md).

Fetch list: https://faberlang.dev/agents/index.md
