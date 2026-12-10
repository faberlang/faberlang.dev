# warn

Writes a warning message.

**Term** `warn` · **Kind** `keyword` · **Category** `console`

## Syntax

```
warn <expression>
```

## Model

A process has two output channels, standard output for results and standard
error for everything else, and each is an append-only sequence of text. A
warning belongs on the second so that it never mixes into data a caller reads
from the first. `warn x` (la `mone`) is the old statement for it:
it writes `x` and a newline to standard error. It is Faber 1.x
compatibility syntax and reports `W0064`. The current form appends one
string to the error sink with the into operator:
`console.err ⇇ "§\ n"(x)`. The exemplum uses that form, and
its `stdout` section is empty because the line goes to standard error.

## Recommended Patterns

  - Import `norma:console` and write a warning with
        `console.err ⇇ "warning: §\ n"(reason)`.
  - Put the newline in the template; the sink adds nothing.
  - Use `console.out` for results and `console.err` for
        diagnostics, so a pipe sees only the results.

## Common Mistakes

  - **Expecting `warn` to differ from `debug`:** both
        write a line to standard error; the name states intent, not a
        different channel. `print` is the one that writes to standard
        output.
  - **Sending a non-string to the sink (`E1058`):**
        `console.err ⇇ n` is refused; format it first,
        `console.err ⇇ "§\ n"(n)`.
  - **Calling it like a function (`E0508`):**
        `print(x)` without a `print` in scope is an unknown name;
        the statement takes no parentheses.
  - **Forgetting the import (`E0510`):** without
        `import from "norma:console"` the name `console` is
        unknown.

## Grammar

```ebnf
nota_stmt ::= ('print' | 'debug' | 'warn' | 'write') expression (',' expression)*
```

## Example

```fab
import from "norma:console"

main {
    console.err ⇇ "§\n"("cave")
}
```

See also: [`write`](write.md), [`debug`](debug.md).

Fetch list: https://faberlang.dev/agents/index.md
