# whole-width range

The existing store-policy spellings are the whole-width range: saturating<u8> is saturating<u8, 0 … 255>, u8 is trapping<u8, 0 … 255>.

**Term** `whole-width range` · **Kind** `operator` · **Category** `arithmetic`

## Syntax

```
saturating<u8, 0 … 255>
```

## Model

The existing store-policy spellings are the whole-width range.
`saturating<u8>` is `saturating<u8, 0 … 255>`,
`wrapping<u8>` is `wrapping<u8, 0 … 255>`, and a bare
`u8` is `trapping<u8, 0 … 255>`, just as the unbounded integer
`inf` is `trapping<inf, -∞ … ∞>`. Each pair names one type, so a
value moves between the two spellings with no conversion and no check.
The glyphs differ only in their upper end: `‥` is half open and
`…` is closed, so for a `u8` the ranges `0 ‥ 256` and
`0 … 255` are the same interval.
``` math
[L, U] = \begin{cases}
    [\mathrm{lo},\ \mathrm{hi}] & \texttt{lo … hi} \\
    [\mathrm{lo},\ \mathrm{hi} - 1] & \texttt{lo ‥ hi}
  \end{cases}
```

## Recommended Patterns

- Write the short form, `saturating<u8>`, whenever the whole
  width is meant, and add a range only to narrow it.
- Pick `…` when the top value is named (`0 … 255`) and
  `‥` when the bound is a count (`0 ‥ n`).
- Pass a cell between the two spellings freely; no conversion is
  written.

## Common Mistakes

- **Expecting two different types:** the short and the whole-width
  spellings are one type.
- **Omitting the policy word (`E0730`):**
  `u8<0 ‥ 8>` is rejected; a range needs
  `saturating`, `trapping` or `wrapping`.
- **Writing one end only (`E0433`):**
  `saturating<u8, 0 …>` is refused; spell an open end with
  `∞` or `-∞`.

## Grammar

```ebnf
range_glyph ::= '‥' | '…'
range_argument ::= range_bound range_glyph range_bound
range_bound ::= '-'? NATURAL | '-'? NUMBER | '-'? '∞' | 'size'? IDENTIFIER (('+' | '-') NATURAL)?
width_type_sugar ::= WIDTH_MARKER | COMPLEX_WIDTH_SUGAR | LISTA_WIDTH_SUGAR | (TENSOR_WIDTH_SUGAR | SPARSA_WIDTH_SUGAR | VECTOR_WIDTH_SUGAR) shape_suffix? | MATRIX_WIDTH_SUGAR shape_suffix
```

## Example

```fab
import from "norma:console"

fn through(saturating<u8, 0 ‥ 256> a) → saturating<u8> {
    return a
}

main {
    let saturating<u8> s ← 300
    let saturating<u8, 0 … 255> sr ← s
    console.out ⇇ "§\n"(through(sr))
    let trapping<u8, 0 … 255> t ← 200
    let u8 plain ← t
    let trapping<u8> named ← plain
    console.out ⇇ "§\n"(named)
    let wrapping<u8> w ← 300 ↦ wrapping<u8>
    let wrapping<u8, 0 … 255> wr ← w
    console.out ⇇ "§\n"(wr)
}
```

See also: [`‥`](range-operator.md), [`…`](ellipsis.md), [`saturating<W, lo ‥ hi>`](saturating-w-lo-range-hi.md), [`trapping<W, lo ‥ hi>`](trapping-w-lo-range-hi.md), [`wrapping<W, lo ‥ hi>`](wrapping-w-lo-range-hi.md).

Fetch list: https://faberlang.org/agents/index.md
