# char

Represents one ASCII character or one Unicode scalar as fixed-length text.

**Term** `char` · **Kind** `type` · **Category** `literal` · **Also** `littera`

## Syntax

```
ascii[1] | string[1]
```

## Usage

Use `ascii[1]` for a single ASCII character and `string[1]` for one Unicode scalar. Single quotes form an ASCII literal, such as `'x'`. Double quotes form a string. A scalar read from either kind of text preserves that distinction. Classification methods such as `digit()` return a Boolean.

## Grammar

```ebnf
literal ::= NUMBER | STRING | ASCII_STRING | BACKTICK_STRING | OCTETI_STRING | 'true' | 'false' | 'null' | 'pass' | '∞' | 'NaN' | 'π'
```

## Example

```fab
import from "norma:console"

class Cell {
    let ascii[1] glyph
    mut ascii[1] alt
}

fn echo(ascii[1] c) → ascii[1] {
    return c
}

fn dash() → ascii[1] {
    return '-'
}

fn is_vowel(ascii[1] c) → bool {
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

See also: [`string`](string.md), [`↦`](conversion.md).

Fetch list: https://faberlang.org/agents/index.md
