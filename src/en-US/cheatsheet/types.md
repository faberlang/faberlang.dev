+++
title = "Types and widths"
section = "cheatsheet"
order = 36
sources = []
+++

Types come before names: `textus nomen` (`string name`), never `nomen: textus`.

## Everyday types {#everyday}

```faber locale-tabs
importa ex "norma:console"

functio nihil_agit() → vacuum {
    sit _ ? ← 0
}

incipit {
    sit textus nomen ← "Marcus"
    sit littera initialis ← 'M'
    sit i32 aetas ← 30
    sit bivalens ready ← verum
    sit lista<numerus> vacua_lista ← vacua
    sit numerus ∪ nihil missing ← nulla
    nihil_agit()
    console.print("§ § § § § §"(nomen, initialis, aetas, ready, vacua_lista.longitudo(), missing vel 0))
}
```

| Latin | English | Is |
|---|---|---|
| `textus` / `ascii` | `string` / `ascii` | UTF-8 text / exact ASCII text (also bounded `string[N]`, `ascii[N]`) |
| `littera` | `char` | Single Unicode scalar (`.digit()`, `.letter()`, `.space()`, `.upper()`, `.lower()`, `.control()`, `.ascii()`) |
| `numerus` / `magnitudo` | `int` / `size` | Default signed host integer (`i64`) / exact non-negative size witness |
| `bivalens` | `bool` | `verum` / `falsum` (`true` / `false`) |
| `vacuum` | `void` | Return type of a function yielding no value |
| `nihil` | `none` | Absence — the other half of an optional `T ∪ nihil` (`nulla` / `null`) |
| `ignotum` | `unknown` | Escape / dynamically typed boundary value |
| `json` | `json` | Inline JSON document (`{ "key": value }`) |

Do not confuse `vacuum` (`void`, a type) with `vacua` (`empty`, the empty
collection literal).

## Numeric widths, parameterized types, and `complex` {#widths}

| Family | Concrete and parameterized spellings (`en` / `la`) |
|---|---|
| Signed | `i8` `i16` `i32` `i64` `i128` `i256` `i512`, `signed[W]` (`signatus[W]`, `W ∈ 2..=65535`), bare `signed` / `int` (`i64` on host) |
| Unsigned | `u8` `u16` `u32` `u64` `u128` `u256` `u512`, `unsigned[W]` (`insignatus[W]`, `W ∈ 1..=65535`), bare `unsigned` (`u64` on host) |
| Unbounded integer | `inf` (opt-in arbitrary precision; never inferred by default) |
| Binary float | `f16` `bf16` `f32` `f64`, `float[E, M]` / `float[S, E, M]` (`fractus[…]`, including OCP exponent-only `M = 0` such as `float[0, 8, 0]`), bare `float` (`f64` on host); `NaN` is spelled `NaN` in every locale |
| Decimal | `d64`, `decimal[S]` (`decimal[64, S]`), `decimal[W, S]` (`decimalis[W, S]`, `W ∈ 2..=64`), bare `decimal` (`d64` on host) |
| Complex | `complex<T>` (`complexus<T>`), shorthands `cf32` / `cf64`, imaginary unit `ⅈ` (`3.0 + 4.0 ⅈ`) |
| Raw bits | `b8` `b16` `b32` `b64` `b128` `b256` `b512`, `bits[W]` (`W ∈ 1..=65535`); byte list shorthand `lb8` (`list<b8>`) |

Raw bits are not numbers: they perform bit operations at their exact width `W`
with no arithmetic, and convert to or from equal-width numbers only with
explicit `↤` / `↦`.

```faber locale-tabs
importa ex "norma:console"

incipit {
    sit i128 wide_i ← 100
    sit u128 wide_u ← 100
    sit b128 wide_b ↤ wide_u
    sit signatus[24] s24 ← -5
    sit insignatus[12] u12 ← 4095
    sit bits[12] b12 ↤ u12
    sit fractus[0, 8, 0] ocp ↤ 2.0
    sit decimalis[2] price ← 19.95
    sit cf64 z ← 3.0 + 4.0 ⅈ
    sit f64 nan_val ← NaN
    console.print("§ § § § § § § §"(wide_i, wide_b, s24, b12, ocp, price, z.abs(), nan_val.nan()))
}
```

## Overflow policies and ranged numbers {#policies}

Arithmetic on host integers is exact; width and range policies apply at the
store (`←` / `↤`):

- `exactus<W>` (`trapping<W>`): traps out-of-range (and `NaN` on floats).
- `modulus<W>` (`wrapping<W>`): reduces modulo the width or range (integers only).
- `saturatus<W>` (`saturating<W>`): clamps into the width or range (traps on
  `NaN` for floats).

Both integer and float policies accept explicit bounds with `‥` (half-open) or
`…` (inclusive), including `∞` / `-∞`:

```faber locale-tabs
importa ex "norma:console"

incipit {
    sit modulus<u8> wrapped ← 250
    sit saturatus<u8, 0 ‥ 100> pct ← 95
    sit exactus<f32, 0.0 … 1.0> prob ← 0.5
    console.print("§ § §"(wrapped, pct, prob))
}
```

## Collections, bounded buffers, and hardware storage {#collections}

| Latin | English | Purpose |
|---|---|---|
| `lista<T>` / `lista<T, [N]>` / `lista<T, [lo … hi]>` | `list<T>` / `list<T, [N]>` / `list<T, [lo … hi]>` | Unbounded, max-bounded, or length-ranged list (`lb8` = `list<b8>`) |
| `tabula<K, V>` / `tabulae<K, V>` | `map<K, V>` / `ledger<K, V>` | Hash map / insertion-ordered map (`ledger`) |
| `copia<T>` | `set<T>` | Unordered set with `⊂ ⊆ ⊃ ⊇` inclusion glyphs |
| `queue<T>` / `stack<T>` | `queue<T>` / `stack<T>` | FIFO queue / LIFO stack (unbounded or `[N]` bounded) |
| `textus[N]` / `ascii[N]` | `string[N]` / `ascii[N]` | Max-length bounded UTF-8 or ASCII buffers |
| `verba[N]` / `paginae[N]` | `words[N]` / `pages[N]` | Word-aligned and page-aligned hardware buffers |
| `intervallum<T>` | `range<T>` | First-class range value (also supports `⊂ ⊆ ⊃ ⊇`) |
| `iuncta<…>` / `ratio<…>` | `tuple<…>` / `record<…>` | Positional tuple / structural read-only record |
| `ordo` / `discretio` / `genus` | `enum` / `union` / `class` | Nominal closed enums, tagged unions, and classes |
| `promissum<T>` / `promissum<T ⇥ E>` | `promise<T>` / `promise<T ⇥ E>` | Async result handle |

### List search, selection, and checked mutation {#list-ops}

Lists provide `biseca` (`bisect` / `bisect<via upper>`), `positio` (`position`),
`argsort` (`argsort<via desc>`), `topk` (`topk<via asc>`), checked `insere`
(`insert`) and `commuta` (`swap`), and linear `conglutina` (`join` on
`list<string>`):

```faber locale-tabs
importa ex "norma:console"

incipit {
    sit textus[8] tag ← "hello"
    sit ascii plain ↤ "abc"
    sit ascii[8] code ↤ plain
    sit lista<numerus, [1 … 4]> bounded ← [10, 20]
    sit lb8 raw ← [0x01, 0x02]

    varia lista<numerus> xs ← [3, 1, 2]
    xs.insere(1, 9)
    xs.commuta(0, 1)
    sit numerus idx ← xs.biseca(2)
    sit numerus ∪ nihil pos ← xs.positio((numerus v) → bivalens ∴ v ≡ 9)
    sit lista<textus> parts ← ["a", "b", "c"]
    sit textus joined ← parts.conglutina("-")

    sit copia<numerus> s1 ↤ [1, 2]
    sit copia<numerus> s2 ↤ [1, 2, 3]
    sit bivalens is_sub ← s1 ⊂ s2

    console.print("§ § § § § § § §"(tag, code, bounded.primus(), raw.longitudo(), idx, pos vel -1, joined, is_sub))
}
```

Selection helpers `argsort` and `topk` return index permutations and top-`k`
value/index pairs:

```faber locale=en
import from "norma:console"

main {
    let list<int> scores ← [40, 10, 30, 20]
    let list<int> perm ← scores.argsort()
    let [top_vals, top_idxs] ← scores.topk(2)
    console.print("§ § §"(perm[0], top_vals[0], top_idxs[0]))
}
```

## Tensors, vectors, matrices, and sparse storage {#tensors}

- **Tensors:** `tensor<T, [D0, D1, …]>` with shorthand `tf32[2, 3]`.
- **Vectors:** `vector<T, [N]>` (brackets, not `size N`) with shorthand
  `vf32[4]`.
- **Matrices:** `matrix<T, [R, C]>` (fixed-shape register-class matrices).
- **Sparse tensors:** `sparsa<T, [R, C]>` (`sparse<T, [R, C]>`).

Use `↤` to convert a literal or flat list into a shaped aggregate without
repeating the type. Shaped numeric aggregates support all-element lattice
comparisons `⊏` (`below`), `⊑` (`beloweq`), `⊐` (`above`), and `⊒` (`aboveeq`),
returning a single scalar `bool` (distinct from elementwise mask comparisons):

```faber locale-tabs
importa ex "norma:console"

functio medium(tf32[2, 3] m) → f32 {
    redde (reducta via summa ex m apud [i, j]) ÷ 6.0
}

incipit {
    sit lista<f32> flat ← [1.0, 2.0, 3.0, 4.0, 5.0, 6.0]
    sit tf32[2, 3] m ↤ flat
    sit vf32[4] v ↤ [1.0, 2.0, 3.0, 4.0]
    sit tf32[2] a ↤ [1.0, 2.0]
    sit tf32[2] b ↤ [3.0, 4.0]
    sit bivalens all_below ← a ⊏ b
    console.print("§ § §"(medium(m), v.norm(), all_below))
}
```

## Type aliases (`typus`) and classes (`genus`) {#typus}

`typus` (`type`) names an alias with `=`. `genus` (`class`) declares a nominal
class with `sit` (`let`), `varia` (`mut`), and `fixum` (`const`) fields; build
instances with `←` (or `↤`). For an anonymous read-only labeled value, use a
`ratio` (`record`): `{ x ← 1.5, y ← 2 }`.

```faber locale-tabs
importa ex "norma:console"

typus Nomen = textus
typus Puncta = lista<numerus>

genus Persona {
    sit Nomen nomen
    sit numerus aetas
}

incipit {
    sit Puncta p ← [1, 2, 3]
    sit _ person ← Persona { nomen ← "Marcus", aetas ← 30 }
    console.print("§ § §"(person.nomen, person.aetas, p.longitudo()))
}
```

Related: [Bindings](/cheatsheet/bindings.html) ·
[Conversions](/cheatsheet/conversions.html) ·
[Types and values](/language/types.html)
