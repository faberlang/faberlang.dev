# trapping<W, lo ‥ hi>

A range as the second argument of trapping: a store inside the range keeps its value, a store outside it traps.

**Term** `trapping<W, lo ‥ hi>` · **Kind** `operator` · **Category** `arithmetic`

## Syntax

```
trapping<i32, -2 ‥ 3>
```

## Model

A ranged `trapping` cell is a refinement type over a fixed integer
width $`W`$: $`\{\, x \in \mathrm{dom}(W) \mid L \le x \le U \,\}`$. Closed bounds
`lo … hi` give $`[L, U] = [\mathrm{lo}, \mathrm{hi}]`$, and half-open
bounds `lo ‥ hi` give $`[\mathrm{lo}, \mathrm{hi} - 1]`$, so
`trapping<i32, -2 ‥ 3>` holds $`-2`$ through $`2`$. A bare integer type is
the whole-width case, `u8` being `trapping<u8, 0 … 255>`.
Arithmetic is exact. The policy applies once, when a value is stored into the
cell: a value inside $`[L, U]`$ is kept as it is and a value outside it traps.
``` math
\mathrm{trap}_{[L, U]}(v) = \begin{cases}
    v & L \le v \le U \\ \bot & \text{otherwise.}
  \end{cases}
```
A ranged cell reads as its width, and widening into a wider range needs no
check.

## Recommended Patterns

- Use a ranged cell for a step, an offset or an index that must stay in
  bounds; a `trapping<u8, 0 ‥ 4>` index can only name a slot
  inside its range.
- Let intermediates run exact and store once, as in
  `let trapping<i32, -2 ‥ 3> r ← a + b`.
- Widen by direct store into a wider range, and enter from a plain
  integer with a store that checks.

## Common Mistakes

- **Expecting a trap inside an expression:** `dy + dy` may
  leave the range and prints exactly; only the store into a ranged cell
  checks.
- **Omitting the policy word (`E0730`):**
  `u8<0 ‥ 8>` is rejected.
- **Empty or out-of-width bounds (`E0726`,
  `E0727`):** every included value must lie in $`\mathrm{dom}(W)`$
  and $`L \le U`$.
- **Putting a range on `wrapping` over a float
  (`E0666`):** floats take only the `trapping` and
  `saturating` policies.

## Grammar

```ebnf
range_argument ::= range_bound range_glyph range_bound
range_glyph ::= '‥' | '…'
range_bound ::= '-'? NATURAL | '-'? NUMBER | '-'? '∞' | 'size'? IDENTIFIER (('+' | '-') NATURAL)?
```

## Example

```fab
import from "norma:console"

fn offset(trapping<i32, -2 ‥ 3> dy) → signed {
    return dy
}

fn grow(trapping<u8, 0 ‥ 10> small) → trapping<u8, 0 ‥ 20> {
    return small
}

main {
    let i32 d ← 2
    let trapping<i32, -2 ‥ 3> dy ← d
    let i32 e ← -2
    let trapping<i32, -2 ‥ 3> dz ← e
    console.out ⇇ "§\n"(dy)
    console.out ⇇ "§\n"(dz)
    console.out ⇇ "§\n"(dy + dy)
    let i32 back ← dy
    console.out ⇇ "§\n"(back)
    console.out ⇇ "§\n"(offset(-2))
    let trapping<u8, 1 … 5> top ← 5
    console.out ⇇ "§\n"(top)
    let trapping<u8, 0 ‥ 20> larger ← grow(7)
    console.out ⇇ "§\n"(larger)
    let list<signed> xs ← [10, 20, 30, 40]
    let trapping<u8, 0 ‥ 4> ix ← 2
    console.out ⇇ "§\n"(xs[ix])
    let trapping<u8, 0 … 255> same ← 200
    let u8 plain ← same
    console.out ⇇ "§\n"(plain)
}
```

See also: [`saturating<W, lo ‥ hi>`](saturating-w-lo-range-hi.md), [`wrapping<W, lo ‥ hi>`](wrapping-w-lo-range-hi.md), [`‥`](range-operator.md), [`…`](ellipsis.md).

Fetch list: https://faberlang.org/agents/index.md
