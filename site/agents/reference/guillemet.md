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
(`«hello, §»("me")`) and may span lines. Inside `«...»` a
backslash is literal text: `\n` and `\"` are two characters, and no escape
applies. Guillemets nest by balanced depth, so `«she said «he said»↵»` is
`she said «he said»` plus a newline; the glyph `↵` (U+21B5) expands to a line
feed in `"..."` and `«...»` alike. A `«` directly followed by a line break
starts a dedented block: the closing line's indent is stripped from every
interior line.

## Recommended Patterns

  - Reach for guillemets whenever the text contains `"` or
        `'`; keep `"..."` for plain text.
  - Write program output as `console.out ⇇ "§\n"(x)` after
        `import from "norma:console"`. This exemplum uses the
        `print` statement, which is compatibility syntax that warns
        (`W0064`).

## Common Mistakes

  - **Expecting escapes inside the block:**
        `\"` inside `«...»` is a literal backslash followed by a quote, not an
        escaped quote. In a plain `"..."` literal a gratuitous `\"` is accepted
        but warns (`W0055`).
  - **Unbalanced guillemets (`E0067`):** nesting must balance;
        an unmatched inner `«` is reported at that `«`. Write an unbalanced `«`
        or `»` in `"..."` or through a `§` hole.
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
