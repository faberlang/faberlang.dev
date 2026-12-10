# saturating<W, 0 ‥ ROWS>

A module-scope static size ends a ranged policy's range; an affine size term writes an interior, and a size witness may end it at run time.

**Term** `saturating<W, 0 ‥ ROWS>` · **Kind** `operator` · **Category** `arithmetic`

## Syntax

```
trapping<i32, 0 ‥ ROWS>
```

## Model

A module-scope `const size ROWS = 8` is a static size: a compile-time
natural number. Naming it as a range end binds the range to that value, so
`trapping<i32, 0 ‥ ROWS>` is `trapping<i32, 0 ‥ 8>`, and an
affine term writes an interior: `1 ‥ ROWS - 1` is `1 ‥ 7`.
Every policy takes the form, and its ordinary store rule applies to the
resolved interval [L, U]: trapping checks, wrapping reduces modulo the span
offset by L, saturating clamps.

```text

  wrap_{[L,U]}(v) = L + ((v - L) mod (U - L + 1)),
    
  sat_{[L,U]}(v) = \min(\max(v, L), U).

```

A size *witness* ends the range at run time instead of snapshotting a
constant: a `size` parameter or a write-once `let size N ← n`.
The type checks, and a store applies the policy to the run-time ends.

## Recommended Patterns

  - Share one `const size` between a buffer extent and the cells
        that index it, so the two cannot drift apart.
  - Write an interior with an affine end such as `1 ‥ ROWS - 1`.
  - Take a run-time bound through a witness,
        `let size N ← n`, never through a plain value name.

## Common Mistakes

  - **Naming an ordinary value as an end (`E0724`):**
        `trapping<i32, 0 ‥ n>` with a plain `int n` is refused;
        use a `const size` or a `size` witness.
  - **An end outside the width (`E0727`) or an empty range
        (`E0726`):** every included value must lie in the width and
        L ≤ U.
  - **Omitting the policy word (`E0730`):**
        `u32<0 ‥ ROWS>` needs `trapping`, `wrapping` or
        `saturating`.

## Grammar

```ebnf
range_argument ::= range_bound range_glyph range_bound
range_glyph ::= '‥' | '…'
range_bound ::= '-'? NATURAL | '-'? NUMBER | '-'? '∞' | 'size'? IDENTIFIER (('+' | '-') NATURAL)?
```

## Example

```fab
import from "norma:console"

const size ROWS = 8

main {
    let trapping<i32, 0 ‥ ROWS> row ← 3
    let trapping<i32, 1 ‥ ROWS - 1> interior ← 4
    console.out ⇇ "§\n"(row)
    console.out ⇇ "§\n"(interior)
    let wrapping<u32, 0 ‥ ROWS> ring ← 11
    let wrapping<u32, 1 ‥ ROWS - 1> band ← 11
    console.out ⇇ "§\n"(ring)
    console.out ⇇ "§\n"(band)
    let saturating<u32, 0 ‥ ROWS> capped ← 20
    let saturating<u32, 1 ‥ ROWS - 1> clamped ← 20
    console.out ⇇ "§\n"(capped)
    console.out ⇇ "§\n"(clamped)
}
```

See also: [`trapping<W, lo ‥ hi>`](trapping-w-lo-range-hi.md), [`wrapping<W, lo ‥ hi>`](wrapping-w-lo-range-hi.md), [`saturating<W, lo ‥ hi>`](saturating-w-lo-range-hi.md), [`comptime`](comptime.md).

Fetch list: https://faberlang.dev/agents/index.md
