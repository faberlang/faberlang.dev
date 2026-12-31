# write

Deprecated output form and its console replacement.

**Term** `write` · **Kind** `keyword` · **Category** `console`

## Syntax

```
console.out ⇇ <formatted text>
```

## Model

Writing to standard output appends text to an append-only stream.
`write x` (la `scribe`) is the old statement that does it
*without* a newline, where `print x` adds one; it is Faber 1.x
compatibility syntax and reports `W0064`. The replacement formats the
value in the file and appends it to the output sink with the into operator, and
the template decides the line ending:
``` math
\texttt{console.out ⇇ "§\textbackslash n"(x)}
  \quad\text{appends}\quad \mathrm{show}(x) \mathbin{+\!\!+} \texttt{"\textbackslash n"}.
```
The exemplum writes one line per statement: a literal, a variable, labelled
values, an arithmetic expression and two values in one template.

## Recommended Patterns

- End a line by putting `\n` in the template, and
  omit it to build a line in several writes.
- Put several values in one template,
  `"coordinata: § §"(x, y)`, instead of several statements.
- Pass an expression as an argument, `"summa: §"(x + y)`; the
  hole renders any value.

## Common Mistakes

- **Appending a bare value (`E1058`):**
  `console.out ⇇ x` is refused for a non-string; format it first.
- **Counting holes wrong (`E0756`):**
  `"§ §"(x)` has two holes and one argument.
- **Expecting a newline for free:** the sink writes exactly the
  string it receives.

## Grammar

```ebnf
nota_stmt ::= ('print' | 'debug' | 'warn' | 'write') expression (',' expression)*
```

## Example

```fab
import from "norma:console"

main {
    console.out ⇇ "§\n"("Salve, Munde!")

    let string nomen ← "Marcus"
    console.out ⇇ "§\n"(nomen)

    let signed aetas ← 30
    console.out ⇇ "§\n"("nomen: §"(nomen))
    console.out ⇇ "§\n"("aetas: §"(aetas))

    let signed x ← 10
    let signed y ← 20
    console.out ⇇ "§\n"("summa: §"(x + y))

    console.out ⇇ "§\n"("coordinata: § §"(x, y))
}
```

See also: [`debug`](debug.md), [`warn`](warn.md).

Fetch list: https://faberlang.org/agents/index.md
