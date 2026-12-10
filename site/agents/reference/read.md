# read

Reads input from the active input stream.

**Term** `read` · **Kind** `keyword` · **Category** `console`

## Syntax

```
read
```

## Model

Standard input is a finite stream of text that is consumed as it is read.
`read` (la `lege`) is an expression that drains what is left of
that stream and returns it as one string, newlines included:

```text

  `read` : Stream → `string` ∪ `none`.

```

At end of input there is nothing left to return, so the result is
`none`, the absent member of the union; a second `read` after
the first is therefore `none`. The exemplum feeds one line from its
stdin section and prints the compiled pattern and then that text; the text
keeps its own final newline, so the template's `\ n` leaves
a blank line after it.

## Recommended Patterns

  - Bind the result as `string ∪ none` and narrow it with
        `if input ⊭ none` or default it with `coalesce ""`.
  - Read line by line with `console.read_line()` when the input is
        a stream of records; use `read` only to take everything at once.
  - Compile a pattern from text with `"..." ↦ regex`; the conversion
        is failable, so inside a function it needs a `⊥` default, a
        `do`/`catch` or a `⇥` channel (`E1138`).

## Common Mistakes

  - **Storing the result as a plain string (`E0974`):**
        `let string a ← read` can be `none`; declare
        `string ∪ none` or give a `coalesce` default.
  - **Using the value without a null check (`E0539`):**
        `input.length()` on `string ∪ none` needs `?`,
        `!` or a prior `⊭ none` test.
  - **Expecting a trailing newline to be stripped:** `read`
        returns the input exactly as it is.

## Grammar

```ebnf
lege_expr ::= 'read' 'line'?
```

## Example

```fab
import from "norma:console"

main {
    let regex pattern ← "(?i)\\d+" ↦ regex
    console.out ⇇ "§\n"(pattern)
    let string ∪ none input ← read
    console.out ⇇ "§\n"(input)
}
```

See also: [`line`](line.md), [`write`](write.md).

Fetch list: https://faberlang.org/agents/index.md
