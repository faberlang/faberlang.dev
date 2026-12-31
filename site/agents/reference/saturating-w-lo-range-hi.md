# saturating<W, lo ‥ hi>

A range as the second argument of saturating: a store clamps into the range, not only into the width.

**Term** `saturating<W, lo ‥ hi>` · **Kind** `operator` · **Category** `arithmetic`

## Syntax

```
saturating<u32, 0 ‥ 8>
```

## Model

A ranged `saturating` cell refines a fixed integer width $`W`$ with a
destination interval $`[L, U] \subseteq \mathrm{dom}(W)`$: closed bounds
`lo … hi` set $`[L, U] = [\mathrm{lo}, \mathrm{hi}]`$, half-open bounds
`lo ‥ hi` set $`[L, U] = [\mathrm{lo}, \mathrm{hi} - 1]`$, and
$`-\infty`$ / $`\infty`$ inherit the corresponding width endpoint. Bare
`saturating<u8>` is the same type as `saturating<u8, 0 … 255>`.

Integer expressions evaluate to an exact mathematical integer
$`v \in \mathbb{Z}`$ with no per-operation clamping. The store policy applies
once when $`v`$ lands in a `saturating` destination (declaration,
assignment, `↑`/`↓`, or `↦` conversion):
``` math
\mathrm{sat}_{[L, U]}(v) \;=\; \min(\max(v, L), U).
```
Reading a `saturating` cell strips its policy and yields an exact
value in $`[L, U]`$.

## Recommended Patterns

- Keep compound arithmetic in one expression before storing so
  intermediates stay exact and clamp once at the destination boundary
  (e.g., `let saturating<u32, 0 ‥ 8> c ← a + b`).
- Use `lo ‥ hi` for zero-based half-open bounds ($`[0, N-1]`$) and
  `-∞ ‥ hi` / `lo … ∞` when only one side is constrained.
- Narrow from a wider range by direct store into the narrower
  destination cell, or enter from `signed` with explicit
  `n ↦ saturating<W, lo ‥ hi>` (total; needs no `⊥`).

## Common Mistakes

- **Omitting the policy word (`E0730`):** writing
  `u8<0 ‥ 8>` is rejected; a range always requires an explicit
  store policy (`saturating`, `trapping`, or
  `wrapping`).
- **Omitting one endpoint (`E0433`):** writing `0 …`
  is rejected; spell open ends explicitly with `-∞` or `∞`.
- **Empty or out-of-width bounds (`E0726` / `E0727`):**
  every included value must lie inside $`\mathrm{dom}(W)`$ with $`L \le U`$.
- **Assuming per-operation clamping or mixing families without
  `↦` (`E0877`):** splitting an intermediate into a
  policy-typed temporary introduces an extra store boundary, and
  converting from `signed` requires explicit `↦`.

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
    let saturating<u32, 0 ‥ 8> a ← 20
    let saturating<u32, 0 ‥ 8> b ← 3
    console.out ⇇ "§\n"(a)
    console.out ⇇ "§\n"(b)
    console.out ⇇ "§\n"(a + b)
    let saturating<u32, 0 ‥ 8> c ← a + b
    console.out ⇇ "§\n"(c)
    mut saturating<u32, 0 ‥ 8> level ← 6
    level ↑
    level ↑
    console.out ⇇ "§\n"(level)
    level ↓
    level ↓
    level ↓
    level ↓
    level ↓
    level ↓
    level ↓
    level ↓
    console.out ⇇ "§\n"(level)
    let saturating<i16, -5 … 5> tilt ← -9
    console.out ⇇ "§\n"(tilt)
    let saturating<i32, -∞ ‥ 8> ceiling ← 99
    let saturating<u32, 4 ‥ ∞> floor ← 1
    console.out ⇇ "§\n"(ceiling)
    console.out ⇇ "§\n"(floor)
    let signed n ← 100
    let saturating<u32, 0 ‥ 8> fromInt ← n ↦ saturating<u32, 0 ‥ 8>
    console.out ⇇ "§\n"(fromInt)
    let saturating<u32, 0 ‥ 20> wide ← 15
    let saturating<u32, 0 ‥ 10> narrow ← wide
    console.out ⇇ "§\n"(narrow)
    let saturating<u8> plain ← 300
    let saturating<u8, 0 … 255> same ← plain
    console.out ⇇ "§\n"(same)
}
```

See also: [`trapping<W, lo ‥ hi>`](trapping-w-lo-range-hi.md), [`wrapping<W, lo ‥ hi>`](wrapping-w-lo-range-hi.md), [`‥`](range-operator.md), [`…`](ellipsis.md).

Fetch list: https://faberlang.org/agents/index.md
