# char

Built-in one-scalar char type: literals, comparisons, classification predicates and conversions.

**Term** `char` · **Kind** `type` · **Category** `literal` · **Also** `littera`

## Syntax

```
'<letter>' | c.upper() | c.digit() | c ↦ int | c ↦ string
```

## Model

A `char` is one Unicode scalar value, an element of
[0, 10FFFF] without the surrogates, never a string of length one. It
is ordered by scalar value, so `c ≡ 'e'` and `a ≺ 'b'` compare
code points. A single-quoted literal of one ASCII letter adopts the type
`char` wherever a `char` is expected: a call argument, a return
value, a `let` field and a `mut` field. Seven predicates classify
a `char` and return `bool`: `upper()`, `lower()`,
`digit()`, `letter()`, `space()`, `control()` and
`ascii()`. Conversions are explicit: `c ↦ int` reads a digit,
`c ↦ string` gives the one-letter string, `n ↦ char` accepts a
single digit, and `via code` moves between a `char` and its
code point.

## Recommended Patterns

  - Write letters as `'x'` where a `char` is wanted and
        compare with `≡`.
  - Classify with the predicates, `c.digit()`, `c.letter()`,
        instead of comparing ranges.
  - Build a non-ASCII character from its code point:
        `233 ↦ char via code`.

## Common Mistakes

  - **Using a string where a `char` is wanted
        (`E0900`):** `let char a ← "x"` and `'ab'` are
        strings, not characters.
  - **Writing a non-ASCII quoted literal (`E1098`):**
        `'é'` is refused as an ASCII literal; use
        `233 ↦ char via code`.
  - **Guessing method names (`E0547`):** the predicate is
        `c.upper()`; `c.uppercase()` and `c.is_upper()`
        do not exist, and text uses `s.uppercase()`.

## Grammar

```ebnf
literal ::= NUMBER | STRING | ASCII_STRING | BACKTICK_STRING | OCTETI_STRING | 'true' | 'false' | 'null' | '∞' | 'NaN' | 'π'
```

## Example

```fab
import from "norma:console"

class Cell {
    let char glyph
    mut char alt
}

fn echo(char c) → char {
    return c
}

fn dash() → char {
    return '-'
}

fn is_vowel(char c) → bool {
    return c ≡ 'a' or c ≡ 'e' or c ≡ 'i' or c ≡ 'o' or c ≡ 'u'
}

main {
    console.out ⇇ "§\n"(echo('x'))
    console.out ⇇ "§\n"(dash())
    mut Cell cell ← Cell { glyph = 'q', alt = '?' }
    console.out ⇇ "§\n"(cell.glyph)
    console.out ⇇ "§\n"(cell.alt)
    cell.alt ← echo('z')
    console.out ⇇ "§\n"(cell.alt)
    console.out ⇇ "§\n"(is_vowel('e'))
    console.out ⇇ "§\n"(is_vowel('z'))
}
```

See also: [`char`](char.md), [`string`](string.md), [`↦`](conversion.md).

Fetch list: https://faberlang.dev/agents/index.md
