# string

Built-in string type: quoted literals, template application, and the text method surface.

**Term** `string` · **Section** TYPES · **Also resolves** `"..."`, `len`, `size`, `upper`, `uppercase`, `toUpper`, `to_upper`, `concat`, `text`, `trim`, `to_string`, `substring`, `splitn`

## Syntax

```
"<text>" | "<text>"(<argument>, …) | s.length() | s.uppercase() | s.split(sep) | s[i]
```

## What this teaches

- double-quoted string literals `"..."` — the standard string syntax
- template application with `§` placeholders — `"Salve, §!"(name)`
- query methods — `s.length()`, `s.is_empty()`, `s.contains(x)`, `s.starts_with(p)`, `s.ends_with(p)`, `s.slice(from, to)` (substring, or unchecked `s[from ‥ to]`)
- transform methods — `s.uppercase()`, `s.lowercase()`, `s.trim()`, `s.replace(from, to)`; they return an unbounded string
- split and join — `s.split(sep)` returns a list of strings; `xs.join(sep)` joins a `list<string>`
- indexing and conversion — `s[i]` reads one scalar position and `↦ int` parses digits; `↦ string` converts a number or char
- concatenation and formatting — `a + b` joins two strings, and `"<§>"(x)` applies a template
- a char is one scalar — `c.upper()` on a char is the boolean predicate; `s.uppercase()` is the text transform

## Common mistakes

- Applying template § to ascii or list<b8> literals — template application works only on string ("...") string literals.
- Writing len(x), x.len(), or x.size() — runtime element counts use the method `s.length()` on string, list, map, and set (`size` is the compile-time generic/shape parameter keyword, as in `fn f<size N>`)
- Writing `upper()` for the text transform — that glyph is the char predicate; text uses `s.uppercase()`

## Grammar

```
stringLit :← '"' ... '"'
templateApp :← stringLit '(' expr (',' expr)* ')'
```

## Expected output

```
Salve, Salve, Mundus!
```

## Example

```fab
main {
    let string greeting ← "Salve"
    print greeting
    let string name ← "Mundus"
    let string message ← "Salve, §!"(name)
    print message
}
```

See also: [`block-string`](block-string.md), [`§`](§.md), [`string (type)`](string (type).md), [`char`](char.md), [`list`](list.md), [`set`](set.md).

Fetch list: https://faberlang.dev/agents/index.md
