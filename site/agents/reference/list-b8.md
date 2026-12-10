# list<b8>

A byte buffer is a list<b8>; hex literals like |de ad be ef| write one.

**Term** `list<b8>` · **Kind** `keyword` · **Category** `bits`

## Syntax

```
list<b8>
```

## Model

A byte buffer is a finite sequence over {0,1}^{8}, which is
`list<b8>`: a list of raw 8-bit patterns, not numbers. The hex literal
`|de ad be ef|` writes one. Digits pair up into bytes, whitespace is
ignored, case does not matter, and `||` is the empty buffer. Because the
elements are bit words and not integers, an element is not a `u8`
without a conversion. Wider values are read from a window of bytes with an
explicit order, for example `raw[0 ‥ 2] ↦ u16 via le`.

## Recommended Patterns

  - Write fixed signatures and test vectors as hex literals:
        `let list<b8> sig ← |de ad be ef|`.
  - Name a recurring buffer shape with an alias:
        `type Fascis = list<b8>`.
  - Decode a multi-byte field with a window and an order,
        `via le` or `via be`.

## Common Mistakes

  - **An odd number of hex digits (`E1216`):** `|dea|`
        cannot form whole bytes. Since whitespace is ignored, `|d ea d|`
        is the two bytes `de ad`.
  - **A character that is not a hex digit (`E1215`):**
        `|zz 00|`, or a `0x` prefix as in `|0xde ad|`.
  - **Inventing a type name (`E0528`):** `bytes` is an
        unknown type; write `list<b8>` (short form `lb8`).
  - **Treating an element as a number (`E0900`):**
        `let u8 x ← a[0]` is refused. A number that does not fit a byte
        in a list literal is `E0843`.

## Grammar

```ebnf
literal ::= NUMBER | STRING | ASCII_STRING | BACKTICK_STRING | OCTETI_STRING | 'true' | 'false' | 'null' | '∞' | 'NaN' | 'π'
width_type_sugar ::= WIDTH_MARKER | COMPLEX_WIDTH_SUGAR | LISTA_WIDTH_SUGAR | (TENSOR_WIDTH_SUGAR | SPARSA_WIDTH_SUGAR | VECTOR_WIDTH_SUGAR) shape_suffix? | MATRIX_WIDTH_SUGAR shape_suffix
```

## Example

```fab
import from "norma:console"

type Fascis = list<b8>

main {
    let list<b8> sig ← |de ad be ef|
    let list<b8> hello ← |48 65 6c 6c 6f|
    let list<b8> empty ← ||
    console.out ⇇ "§\n"("octeti typus notus")
}
```

See also: [`string (type)`](string-type.md), [`list`](list.md).

Fetch list: https://faberlang.org/agents/index.md
