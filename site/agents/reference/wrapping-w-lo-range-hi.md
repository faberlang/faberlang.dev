# wrapping<W, lo ‥ hi>

A range as the second argument of wrapping: a store wraps around the range, offset by its low end.

**Term** `wrapping<W, lo ‥ hi>` · **Kind** `operator` · **Category** `arithmetic`

## Syntax

```
wrapping<u32, 0 ‥ 5>
```

## Model

A ranged `wrapping` cell is a ring of $`n = U - L + 1`$ slots laid over
the interval $`[L, U]`$ inside the width: closed bounds `lo … hi` set
$`[L, U] = [\mathrm{lo}, \mathrm{hi}]`$ and half-open bounds `lo ‥ hi` set
$`[\mathrm{lo}, \mathrm{hi} - 1]`$. Arithmetic is exact, and the policy applies
once, at the store, reducing modulo the span and offsetting by the low end:
``` math
\mathrm{wrap}_{[L, U]}(v) \;=\; L + \bigl((v - L) \bmod n\bigr),
```
with the modulus taking the sign of the divisor, so a value below $`L`$ wraps up
from $`U`$. A ring of five slots is `wrapping<u32, 0 ‥ 5>` (5 lands on 0,
12 on 2), and `wrapping<u8, 3 ‥ 9>` holds 3 to 8, so 12 lands on 6
and 2 lands on 8.

## Recommended Patterns

- Model a ring counter with the range itself:
  `k ← k + 1` or `ring ↑` on a
  `wrapping<u32, 0 ‥ 5>`.
- Compute a whole expression and store once, so the reduction happens a
  single time: `let wrapping<u32, 0 ‥ 7> s ← m * 3 - 1`.
- Enter from a plain integer with `n ↦ wrapping<u32, 0 ‥ 5>`; the
  conversion is total and needs no `⊥`.

## Common Mistakes

- **Expecting `wrapping<u8, 3 ‥ 9>` to wrap at 256:** it
  wraps at its own range.
- **Expecting each operation to wrap:** `m * 3 - 1` prints
  `17` and only the store reduces it to `3`.
- **Omitting the policy word (`E0730`) or one end
  (`E0433`):** `u8<0 ‥ 5>` and `wrapping<u8, 0 …>`
  are both refused.
- **Wrapping a float (`E0666`):** `wrapping` is
  defined only over integer widths.

## Grammar

```ebnf
range_argument ::= range_bound range_glyph range_bound
range_glyph ::= '‥' | '…'
range_bound ::= '-'? NATURAL | '-'? NUMBER | '-'? '∞' | 'size'? IDENTIFIER (('+' | '-') NATURAL)?
```

## Example

```fab
import from "norma:console"

main {
    let wrapping<u32, 0 ‥ 5> w ← 12
    console.out ⇇ "§\n"(w)
    mut wrapping<u32, 0 ‥ 5> k ← 0
    k ← k + 1
    k ← k + 1
    k ← k + 1
    k ← k + 1
    k ← k + 1
    k ← k + 1
    console.out ⇇ "§\n"(k)
    let wrapping<u8, 3 ‥ 9> hi ← 12
    let wrapping<u8, 3 ‥ 9> lo ← 2
    console.out ⇇ "§\n"(hi)
    console.out ⇇ "§\n"(lo)
    mut wrapping<u32, 0 ‥ 3> ring ← 2
    ring ↑
    ring ↑
    console.out ⇇ "§\n"(ring)
    ring ↓
    ring ↓
    ring ↓
    console.out ⇇ "§\n"(ring)
    let wrapping<i32, -2 ‥ 3> wi ← 100
    console.out ⇇ "§\n"(wi)
    let wrapping<u32, 0 ‥ 7> m ← 6
    console.out ⇇ "§\n"(m * 3 - 1)
    let wrapping<u32, 0 ‥ 7> stored ← m * 3 - 1
    console.out ⇇ "§\n"(stored)
    let signed n ← 100
    let wrapping<u32, 0 ‥ 5> fromInt ← n ↦ wrapping<u32, 0 ‥ 5>
    console.out ⇇ "§\n"(fromInt)
}
```

See also: [`saturating<W, lo ‥ hi>`](saturating-w-lo-range-hi.md), [`trapping<W, lo ‥ hi>`](trapping-w-lo-range-hi.md), [`‥`](range-operator.md), [`…`](ellipsis.md).

Fetch list: https://faberlang.org/agents/index.md
