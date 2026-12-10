# debug

Deprecated debug form and its console replacement.

**Term** `debug` · **Kind** `keyword` · **Category** `console`

## Syntax

```
console.err ⇇ <formatted text>
```

## Model

Debug output is a trace for the author, not a result for the caller, so it
belongs on standard error. `debug x` (la `vide`) is the old
statement: it writes `x` and a newline to standard error, and reports
`W0064` as Faber 1.x compatibility syntax. The replacement formats the
value in the file and appends it to the error sink,
`console.err ⇇ "§\ n"(x)`, which is what this exemplum
does. Its `stdout` section is empty because nothing reaches standard
output.

## Recommended Patterns

  - Trace with
        `console.err ⇇ "debug: §\ n"(value)` after
        importing `norma:console`.
  - Include the newline in the template; the sink writes exactly what it
        is given.
  - Remove trace lines once the investigation ends, or keep them behind a
        flag, so error output stays meaningful.

## Common Mistakes

  - **Expecting debug output on standard output:** `debug`,
        `warn` and `console.err` all write to standard error; a
        test that reads `stdout` will not see them.
  - **Writing a bare value to the sink (`E1058`):**
        `console.err ⇇ 42` is refused; write
        `console.err ⇇ "§\ n"(42)`.
  - **Calling it as a function (`E0508`):** the statement form
        takes no parentheses, and `debug(x)` is an unknown name.

## Grammar

```ebnf
nota_stmt ::= ('print' | 'debug' | 'warn' | 'write') expression (',' expression)*
```

## Example

```fab
import from "norma:console"

main {
    console.err ⇇ "§\n"("inspecta")
}
```

See also: [`write`](write.md), [`warn`](warn.md).

Fetch list: https://faberlang.dev/agents/index.md
