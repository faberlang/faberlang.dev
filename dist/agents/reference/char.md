# char

Built-in one-scalar char type: literals, comparisons, classification predicates and conversions.

**Term** `char` · **Section** TYPES · **Also resolves** `littera`

## Syntax

```
'<letter>' | c.upper() | c.digit() | c ↦ int | c ↦ string
```

## What this teaches

- A one-letter literal `'x'` is a `char` wherever a `char` is expected: a call argument, a return value, a `let` field and a `mut` field
- A `char` compares by value: `c ≡ 'e'` is true for the same letter
- A `char` prints as its letter
- Classification predicates return `bool`: `c.upper()`, `c.lower()`, `c.digit()`, `c.letter()`, `c.space()`, `c.control()`, `c.ascii()`
- Conversions: `c ↦ int` parses the digit, `c ↦ string` is the one-letter string, and `n ↦ char` accepts a single digit

## Common mistakes

- Writing `"x"` where a `char` is wanted: that is a `string` and does not fit a `char` slot
- Expecting a `char` to hold more than one letter: it is one Unicode scalar value
- Writing `s.upper()` for the text transform — on a char `upper()` is the boolean predicate; text uses `s.uppercase()`

## Example

```fab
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
    print echo('x')
    print dash()
    mut Cell cell ← Cell { glyph = 'q', alt = '?' }
    print cell.glyph
    print cell.alt
    cell.alt ← echo('z')
    print cell.alt
    print is_vowel('e')
    print is_vowel('z')
}
```

See also: [`char`](char.md), [`string`](string.md), [`↦`](↦.md).

Fetch list: https://faberlang.dev/agents/index.md
