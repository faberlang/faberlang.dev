# at

One shared at [i] coordinate on a lockstep list walk.

**Term** `at` · **Kind** `keyword` · **Category** `loop`

## Syntax

```
for from <a> with <b> at [i] let <x> with <y> { }
```

## Model

A lockstep head `for from a with b let x with y` walks the sources
together: it is the zip {(a_i, b_i)}_{0 ≤ i < n} over one index set
{0, …, n-1} shared by every source. The optional `at [i]` clause
names that index. Adding a third source adds a binder, not a coordinate: the
number of coordinates follows the shape of the index set, not the number of
sources.

## Recommended Patterns

  - Use `for from xs at [i] let x` when the position matters as
        well as the value, and bind several sources with `with` instead
        of indexing a second list by hand.
  - Make the sources visibly the same length (build them together, or
        compare `length()` before the loop) so the lockstep head can be
        accepted.

## Common Mistakes

  - **One coordinate per source (`E0923`):** writing
        `at [i, j]` over two lists is rejected; a lockstep list walk
        has exactly one shared coordinate.
  - **Unequal lengths (`E0924` / `E0925`):** sources of
        different known lengths are rejected, and lengths the compiler cannot
        prove equal are rejected too; nothing is silently truncated.
  - **Binder count not matching the sources (`E0927`):**
        every source needs its own name, joined by `with`.

## Grammar

```ebnf
apud_clause ::= 'at' '[' IDENTIFIER (',' IDENTIFIER)* ']'
```

## Example

```fab
import from "norma:console"

main {
    let list<string> labels ← ["a", "b", "c"]
    let list<int> values ← [1, 2, 3]

    for from labels with values at [i] let label with value {
        console.out ⇇ "§\n"(i)
        console.out ⇇ "§\n"(label)
    }

    let list<i16> bases ← [100, 200]
    let list<i8> keys ← [1, 2]
    let list<i8> payloads ← [10, 20]

    for from bases with keys with payloads at [slot] let base with key with payload {
        let int total ← (slot ↦ i8) + base + (key + payload)
        console.out ⇇ "§\n"(total)
    }
}
```

See also: [`at`](at.md), [`for`](for.md), [`from`](from.md).

Fetch list: https://faberlang.org/agents/index.md
