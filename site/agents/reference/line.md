# line

Reads one line of input.

**Term** `line` · **Kind** `keyword` · **Category** `console`

## Syntax

```
console.read_line()
```

## Model

Standard input read line by line is a sequence of strings; each read takes the
head and leaves the tail. The expression `read line` (la
`lege lineam`) and its replacement `console.read_line()` both
have the type `string ∪ none`: the line without its terminator, or
`none` once the stream is exhausted, and `none` stays the answer
on every later read. The `read line` spelling is Faber 1.x
compatibility syntax and reports `W0064`; the function is the current
form.

This exemplum does not read: its body prints one fixed line, because the
harness gives it no input. Reading is shown by the stdin exemplum beside it.

## Recommended Patterns

  - Import the console and call `console.read_line()`.
  - Default the optional at the call site:
        `console.read_line() coalesce ""`.
  - Loop until the read is `none` to consume a whole stream.

## Common Mistakes

  - **Storing the line as a plain string (`E0974`):** the read
        can be `none`; the binding must be `string ∪ none` or
        defaulted.
  - **Treating the line as including its terminator:** it does not;
        add `\ n` yourself when you write it back.
  - **Confusing a read with a write:** reading is `lineam`;
        printing to standard output is `print`, and both statements are
        replaced by `console.out` and `console.err`.

## Grammar

```ebnf
lege_expr ::= 'read' 'line'?
```

## Example

```fab
import from "norma:console"

main {
    console.out ⇇ "§\n"("lineam exemplum — stdin read deferred in harness")
}
```

See also: [`read`](read.md).

Fetch list: https://faberlang.dev/agents/index.md
