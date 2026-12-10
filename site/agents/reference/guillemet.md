# guillemet

Guillemet `string` literals: quotes and apostrophes need no escape.

**Term** `guillemet` · **Kind** `type` · **Category** `literal`

## Syntax

```
«<text>»
```

## Model

A guillemet literal `«...»` is a `string` whose delimiter is the
pair `«` and `»` instead of the double quote. Choosing a delimiter
outside the text removes the need for escapes: a double quote and an apostrophe
are ordinary scalars, so `«she said "hi" and it's fine»` is the string
you read. The literal takes template holes like any string
(`«hello, §»("me")`), may span lines, and still decodes
`\ n` and `\ t`. A raw `»` ends
the literal, so the only escape that matters is the one for the closer,
`\ »`.

## Recommended Patterns

  - Reach for guillemets whenever the text contains `"` or
        `'`; keep `"..."` for plain text.
  - Write program output as `console.out ⇇ "§\ n"(x)` after
        `import from "norma:console"`. This exemplum uses the
        `print` statement, which is compatibility syntax that warns
        (`W0064`).

## Common Mistakes

  - **Escaping the quotes anyway (`E0078`):**
        `\ "` and `\ '` inside
        `«...»` are unknown escapes. In a plain `"..."` literal
        the same escape is accepted but warns (`W0055`).
  - **Nesting guillemets (`E0080`):** the first `»`
        closes the literal and the next one is an unexpected character.
  - **Leaving the literal open (`E0067`):** an unterminated
        guillemet block is a lexical error.

## Grammar

```ebnf
literal ::= NUMBER | STRING | ASCII_STRING | BACKTICK_STRING | OCTETI_STRING | 'true' | 'false' | 'null' | '∞' | 'NaN' | 'π'
```

## Example

```fab
import from "norma:console"

main {
    console.out ⇇ "§\n"( «she said "hi" and it's fine»)
    console.out ⇇ "§\n"( "hello, §"("me"))
    console.out ⇇ "§\n"( "line one\nline two")
    let string a ← «x "y" z»
    console.out ⇇ "§\n"( "tab\there")
}
```

See also: [`string`](string.md), [`block-string`](block-string.md), [`string (type)`](string-type.md).

Fetch list: https://faberlang.org/agents/index.md
