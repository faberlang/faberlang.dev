# modulus<u64>

Unsigned 64-bit modular-word arithmetic and bit-pattern edges.

**Term** `modulus<u64>` · **Kind** `operator` · **Category** `arithmetic`

## Syntax

```
wrapping<u64>
```

## Model

`wrapping<u64>` (the Latin-era term is `modulus<u64>`) is
the ring $`\mathbb{Z} / 2^{64}\mathbb{Z}`$: its values are the residues
$`0, \dots, 18446744073709551615`$. Arithmetic on the right of a store is exact; the policy
applies once, when the value lands in a `wrapping` destination, and it
reduces modulo $`2^{64}`$:
``` math
\mathrm{wrap}(v) \;=\; v \bmod 2^{64},
  \qquad
  \texttt{max + 1} \mapsto 0,\quad
  \texttt{0 - 1} \mapsto 18446744073709551615,\quad
  \texttt{-1} \mapsto 18446744073709551615,\quad
  \texttt{∼ 0} \mapsto 18446744073709551615,\quad
  \texttt{1 ⇐ 64} \mapsto 0.
```
Division and remainder by zero fail rather than wrap. The postfix
`↑` / `↓` statements and the methods
`.added(x)` / `.shifted_left(n)` (copying) and
`.add(x)` / `.shift_left(n)` (in place) follow the same
residue arithmetic.
Values compare by their represented number across carriers: a residue built
by conversion (`let wrapping<u64> uno ↤ 1`) or by arithmetic
(`one + 0`) is `≡` to `one`, and a list of residues sorts
numerically.

## Recommended Patterns

- Use `wrapping<u64>` where wrap-around is the contract, such
  as hashes, checksums and sequence counters, and write the whole
  expression before storing so the reduction happens once.
- Leave the ring deliberately with `let u64 x ↤ w`, which
  converts the residue into the bare, trapping type.
- Compare and sort residues as numbers; `max ≻ zero` orders by
  the represented value.
- Sort a list of residues with `sorted.sort()`; the order is
  numeric, so the largest word comes last.

## Common Mistakes

- **Expecting a trap on overflow:** a bare `u64` traps at
  the store (`18446744073709551616` does not fit in `u64`); only the
  `wrapping` policy reduces.
- **Expecting each operation to wrap:** `(a + b) / 2` is
  computed exactly, and the range of the destination applies once at the
  store.
- **Dividing by a zero residue:** division and remainder by zero
  fail at run time.
- **Writing `modulus<u64>` in an English file
  (`E0438`):** the English spelling is `wrapping<u64>`;
  a float width is `E0666`.

## Grammar

```ebnf
type_head ::= IDENTIFIER | 'wrapping' | 'async' | 'generator'
type_arguments ::= '<' type_argument (',' type_argument)* '>'
```

## Example

```fab
import from "norma:console"

main {
    mut wrapping<u64> max ← 18446744073709551615
    let wrapping<u64> one ← 1
    mut wrapping<u64> zero ← 0
    let u64 converted ↤ one
    let wrapping<u64> ring1 ← max + one
    console.out ⇇ "§\n"(ring1)
    let wrapping<u64> ring2 ← zero - one
    console.out ⇇ "§\n"(ring2)
    let wrapping<u64> ring3 ← max * 2
    console.out ⇇ "§\n"(ring3)
    let wrapping<u64> ring4 ← -one
    console.out ⇇ "§\n"(ring4)
    let wrapping<u64> ring5 ← ∼ zero
    console.out ⇇ "§\n"(ring5)
    let wrapping<u64> ring6 ← one ⇐ 64
    console.out ⇇ "§\n"(ring6)
    console.out ⇇ "§\n"(max ⇒ 64)
    console.out ⇇ "§\n"(max ≻ zero)

    let wrapping<u64> uno ↤ 1
    console.out ⇇ "§\n"(one ≡ uno)
    console.out ⇇ "§\n"(one ≡ one + 0)
    max ↑
    zero ↓
    console.out ⇇ "§\n"(max)
    console.out ⇇ "§\n"(zero)
    let wrapping<u64> methodSum ← max.added(one)
    let wrapping<u64> methodShift ← max.shifted_left(64)
    mut wrapping<u64> methodAcc ← 0
    methodAcc.add(one)
    methodAcc.shift_left(64)
    console.out ⇇ "§\n"(converted)
    console.out ⇇ "§\n"(methodSum)
    console.out ⇇ "§\n"(methodShift)
    console.out ⇇ "§\n"(methodAcc)
    let list<wrapping<u64>> words ← [one, max]
    console.out ⇇ "§\n"(words.get(1) coalesce 0)
    mut list<wrapping<u64>> sorted ← [18446744073709551615, 3, 10, 2]
    sorted.sort()
    console.out ⇇ "§\n"(sorted)
}
```

See also: [`numerus`](numerus.md), [`∼`](bitwise-not.md), [`⇐`](bitwise-shl.md), [`⇒`](bitwise-shr.md).

Fetch list: https://faberlang.org/agents/index.md
