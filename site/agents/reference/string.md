# string

Built-in string type: quoted literals, template application, and the text method surface.

**Term** `string` · **Kind** `type` · **Category** `literal` · **Also** `"..."`, `len`, `size`, `upper`, `uppercase`, `toUpper`, `to_upper`, `concat`, `text`, `trim`, `to_string`, `substring`, `splitn`

## Syntax

```
"<text>" | "<text>"(<argument>, …) | s.length() | s.uppercase() | s.split(sep) | s[i]
```

## Usage

Double quotes form a string. Use `s.length()` for the number of Unicode scalars and `s.bytes()` for the UTF-8 bytes. A scalar read from a string has type `string[1]`. Use `s.uppercase()` to transform text. On a single scalar, `upper()` tests a property and returns a Boolean.

## Grammar

```ebnf
literal ::= NUMBER | STRING | ASCII_STRING | BACKTICK_STRING | OCTETI_STRING | 'true' | 'false' | 'null' | 'pass' | '∞' | 'NaN' | 'π'
```

## Example

```fab
import from "norma:console"

main {
    let string greeting ← "Salve"
    console.out ⇇ "§\n"(greeting)
    let string nomen ← "Mundus"
    let string message ← "Salve, §!"(nomen)
    console.out ⇇ "§\n"(message)
}
```

See also: [`block-string`](block-string.md), [`§`](text-hole.md), [`string (type)`](string-type.md), [`char`](char.md), [`list`](list.md), [`set`](set.md).

Fetch list: https://faberlang.org/agents/index.md
