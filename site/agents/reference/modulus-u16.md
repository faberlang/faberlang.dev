# modulus<u16>

Unsigned 16-bit modular-word arithmetic and bit-pattern edges.

**Term** `modulus<u16>` · **Kind** `operator` · **Category** `arithmetic`

## Syntax

```
wrapping<u16>
```

## Model

`wrapping<u16>` (the Latin-era term is `modulus<u16>`) is
the ring $`\mathbb{Z} / 2^{16}\mathbb{Z}`$: its values are the residues
$`0, \dots, 65535`$. Arithmetic on the right of a store is exact; the policy
applies once, when the value lands in a `wrapping` destination, and it
reduces modulo $`2^{16}`$:
``` math
\mathrm{wrap}(v) \;=\; v \bmod 2^{16},
  \qquad
  \texttt{max + 1} \mapsto 0,\quad
  \texttt{0 - 1} \mapsto 65535,\quad
  \texttt{-1} \mapsto 65535,\quad
  \texttt{∼ 0} \mapsto 65535,\quad
  \texttt{1 ⇐ 16} \mapsto 0.
```
Division and remainder by zero fail rather than wrap. The postfix
`↑` / `↓` statements and the methods
`.added(x)` / `.shifted_left(n)` (copying) and
`.add(x)` / `.shift_left(n)` (in place) follow the same
residue arithmetic.

## Recommended Patterns

- Use `wrapping<u16>` where wrap-around is the contract, such
  as hashes, checksums and sequence counters, and write the whole
  expression before storing so the reduction happens once.
- Leave the ring deliberately with `let u16 x ↤ w`, which
  converts the residue into the bare, trapping type.
- Compare and sort residues as numbers; `max ≻ zero` orders by
  the represented value.

## Common Mistakes

- **Expecting a trap on overflow:** a bare `u16` traps at
  the store (`65536` does not fit in `u16`); only the
  `wrapping` policy reduces.
- **Expecting each operation to wrap:** `(a + b) / 2` is
  computed exactly, and the range of the destination applies once at the
  store.
- **Dividing by a zero residue:** division and remainder by zero
  fail at run time.
- **Writing `modulus<u16>` in an English file
  (`E0438`):** the English spelling is `wrapping<u16>`;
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
    mut wrapping<u16> max ← 65535
    let wrapping<u16> one ← 1
    mut wrapping<u16> zero ← 0
    let u16 converted ↤ one
    let wrapping<u16> ring1 ← max + one
    console.out ⇇ "§\n"(ring1)
    let wrapping<u16> ring2 ← zero - one
    console.out ⇇ "§\n"(ring2)
    let wrapping<u16> ring3 ← max * 2
    console.out ⇇ "§\n"(ring3)
    let wrapping<u16> ring4 ← -one
    console.out ⇇ "§\n"(ring4)
    let wrapping<u16> ring5 ← ∼ zero
    console.out ⇇ "§\n"(ring5)
    let wrapping<u16> ring6 ← one ⇐ 16
    console.out ⇇ "§\n"(ring6)
    console.out ⇇ "§\n"(max ⇒ 16)
    console.out ⇇ "§\n"(max ≻ zero)
    max ↑
    zero ↓
    console.out ⇇ "§\n"(max)
    console.out ⇇ "§\n"(zero)
    let wrapping<u16> methodSum ← max.added(one)
    let wrapping<u16> methodShift ← max.shifted_left(16)
    mut wrapping<u16> methodAcc ← 0
    methodAcc.add(one)
    methodAcc.shift_left(16)
    console.out ⇇ "§\n"(converted)
    console.out ⇇ "§\n"(methodSum)
    console.out ⇇ "§\n"(methodShift)
    console.out ⇇ "§\n"(methodAcc)
    let list<wrapping<u16>> words ← [one, max]
    console.out ⇇ "§\n"(words.get(1) coalesce 0)
}
```

See also: [`numerus`](numerus.md), [`∼`](bitwise-not.md), [`⇐`](bitwise-shl.md), [`⇒`](bitwise-shr.md).

Fetch list: https://faberlang.org/agents/index.md
