# block-string

Block `string` literals with embedded quotes and newlines.

**Term** `block-string` · **Kind** `type` · **Category** `literal` · **Also** `«...»`

## Syntax

```
«<text>»
```

## Model

A string literal denotes a finite sequence of Unicode scalars, an element of
∑^{*}, and its delimiters are only quoting. The quoting problem is that
the delimiter cannot occur unescaped inside the text. The block form
`«...»` moves the delimiter to a pair that almost never appears in
prose, so a double quote or an apostrophe is ordinary text and a literal may
span several lines. It is the same `string` type as `"..."`:
newlines in the source are newlines in the value. Inside `«...»` a backslash
is literal text and no escape applies, so embedded code keeps its `\n` and `\t`
spellings; the glyph `↵` (U+21B5) writes a real line feed. Guillemets nest by
balanced depth: the literal closes where the depth returns to zero. A `«`
directly followed by a line break starts a dedented block whose interior lines
lose the closing line's indent.

## Recommended Patterns

  - Write quoted prose and embedded code as
        `«he said "salve"»` instead of escaping.
  - Use a multi-line block for text that is naturally several lines, and
        remember the continuation lines keep their own indentation, unless the
        `«` is directly followed by a line break, which starts a dedented block
        instead.
  - Apply a template to the block like any string:
        `«hello, §»("me")`.

## Common Mistakes

  - **Using triple quotes:** `"""..."""` is three plain
        literals in a row, an empty string, the text and an empty string. The
        binding gets the empty string and the other two are discarded
        expressions (`W0066`).
  - **Using other quote glyphs (`E0080`):** `❝...❞` is
        not a delimiter, so the lexer reports an unexpected character.
  - **Unbalanced guillemets (`E0067`):** nesting must balance;
        an unmatched inner `«` is reported at that `«`, and an unclosed block
        is `E0067`. Write an unbalanced `«` or `»` in `"..."` or through a `§`
        hole.
  - **Expecting escapes inside the block:**
        `\"` inside `«...»` is a literal backslash followed by a quote; neither
        quote needs escaping there, and a backslash never starts an escape.

## Grammar

```ebnf
literal ::= NUMBER | STRING | ASCII_STRING | BACKTICK_STRING | OCTETI_STRING | 'true' | 'false' | 'null' | '∞' | 'NaN' | 'π'
```

## Example

```fab
import from "norma:console"

main {
    let string quote ← «he said "salve"»
    console.out ⇇ "§\n"(quote)
    let string multiline ← «line one
still line one»
    console.out ⇇ "§\n"(multiline.slice(0, 8))
}
```

See also: [`string`](string.md), [`string (type)`](string-type.md).

Fetch list: https://faberlang.org/agents/index.md
