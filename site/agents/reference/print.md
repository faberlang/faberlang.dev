# print

Deprecated output forms and their console replacements.

**Term** `print` · **Kind** `keyword` · **Category** `console`

## Syntax

```
console.out ⇇ <formatted text>
```

## Model

The four console statements, `print` (la `nota`),
`write` (`scribe`), `debug` (`vide`) and
`warn` (`mone`), are one grammar rule that appends text to one
of two streams. They are Faber 1.x compatibility syntax and each reports
`W0064`. Their replacement is explicit: format the value with a
template, then append it to a sink with the into operator `⇇`.
\begin{center}
\begin{tabular}{ll}
  `print x`  & `console.out ⇇ "§\ n"(x)` ; 
  `write x`  & `console.out ⇇ "§"(x)` ; 
  `debug x`  & `console.err ⇇ "§\ n"(x)` ; 
  `warn x`   & `console.err ⇇ "§\ n"(x)` ; 
\end{tabular}
\end{center}
Standard output carries results and standard error carries diagnostics; the
statement forms differ only in the stream and in whether they add a newline.
With several operands a statement writes them separated by one space.

## Recommended Patterns

  - Import `norma:console` once, send results to
        `console.out` and diagnostics to `console.err`.
  - Format in the template, with the newline spelled out:
        `console.out ⇇ "condicio: §\ n"(condicio)`.
  - Write one `⇇` per value rather than relying on a statement to
        join several.

## Common Mistakes

  - **Appending a bare value (`E1058`):**
        `console.out ⇇ 42` is refused because a console sink takes a
        `string`; format it, `console.out ⇇ "§"(42)`.
  - **Calling a statement as a function (`E0508`):**
        `print(x)` is an unknown name unless a `print` function
        is in scope.
  - **Forgetting the newline:** a sink writes exactly the string it
        is given, so a template without `\ n` leaves the
        line open.

## Grammar

```ebnf
nota_stmt ::= ('print' | 'debug' | 'warn' | 'write') expression (',' expression)*
```

## Example

```fab
import from "norma:console"

main {
    let string condicio ← "currit"
    let int quantitas ← 42

    console.out ⇇ "§\n"("opus initum")
    console.out ⇇ "§\n"("condicio: §"(condicio))

    console.err ⇇ "§\n"("vide: ansa incipit")
    console.err ⇇ "§ §\n"("vide: numerus ←", quantitas)

    console.err ⇇ "§\n"("mone: forma vetus usa")
    console.err ⇇ "§ §\n"("mone: numerus limen superat:", quantitas)
}
```

See also: [`print`](print.md), [`debug`](debug.md), [`warn`](warn.md), [`write`](write.md).

Fetch list: https://faberlang.dev/agents/index.md
