# string

Built-in string type: quoted literals, template application, and the text method surface.

**Term** `string` · **Kind** `type` · **Category** `literal` · **Also** `"..."`, `len`, `size`, `upper`, `uppercase`, `toUpper`, `to_upper`, `concat`, `text`, `trim`, `to_string`, `substring`, `splitn`

## Syntax

```
"<text>" | "<text>"(<argument>, …) | s.length() | s.uppercase() | s.split(sep) | s[i]
```

## Model

A `string` is a finite sequence of Unicode scalars, an element of
∑^{*}, and `+` is concatenation, the monoid operation with the
empty string as identity. A literal `"..."` writes one element.
Template application `"Salve, §!"(name)` is a function from arguments to
a string, and it is how values enter text: the language has no interpolation, so
`"hi {name}"` is just those characters. Reading is positional and
partial: `s[i]` yields the scalar at index i and traps when
out of range, and `s.slice(a, b)` yields the half-open window
[a, b) and is failable unless 0 ≤ a ≤ b ≤ |s| is proven.

## Recommended Patterns

  - Format with a template, `"n=§"(n)`, rather than joining pieces
        with `+`.
  - Ask questions with methods: `s.length()`, `s.contains(x)`,
        `s.starts_with(p)`; transform with `s.uppercase()`,
        `s.trim()`, `s.replace(a, b)`.
  - Guard a slice with the length, or give it a fallback:
        `s.slice(1, 4) ⊥ ""`.

## Common Mistakes

  - **Reaching for another language's length (`E0510`,
        `E0547`, `E0535`):** `len(s)` is an unknown name,
        `s.len()` an unknown method, and `s.length` without
        parentheses reads a method as a field. Write `s.length()`.
  - **Adding a number to a string (`E1260`):**
        `"n=" + 1`; `+` joins strings only.
  - **Using the character predicate on text (`E0547`):**
        `s.upper()` does not exist; on a `char` `upper()`
        is a boolean test, and the text transform is `s.uppercase()`.
  - **Miscounting template arguments (`E0756`):** the number
        of `§` holes must match the number of arguments.

## Grammar

```ebnf
literal ::= NUMBER | STRING | ASCII_STRING | BACKTICK_STRING | OCTETI_STRING | 'true' | 'false' | 'null' | '∞' | 'NaN' | 'π'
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

Fetch list: https://faberlang.dev/agents/index.md
