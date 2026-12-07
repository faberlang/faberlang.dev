+++
title = "Types and values"
section = "language"
order = 2
sources = [
  "radix/corpus/typi/",
  "radix/corpus/tensor/",
  "radix/corpus/lista/",
  "radix/corpus/fixum/",
  "radix/corpus/sit/",
  "radix/corpus/tabula/",
  "radix/corpus/sparsa/",
  "radix/corpus/literalia/",
  "radix/corpus/nihil/",
  "radix/corpus/sponte/",
]
+++

## Data types

Faber has a static, type-first type system. Every declaration puts the type
before the name — `string name`, never `name: string`. The type system covers
primitives, arbitrary-width integers and raw bits, parameterized floats and
decimals, complex numbers, bounded and unbounded collections, tensors, records,
and GPU-facing register types.

### Primitive types {#primitive-types}

| Type | Role | Example literal |
|---|---|---|
| `string` | Unicode string | `"Hello, world"` |
| `char` | Single Unicode scalar value (with `.digit()`, `.letter()`, `.space()`, `.upper()`, `.lower()`, `.control()`, `.ascii()`) | `'a'` (via conversion / text indexing) |
| `ascii` | Fixed ASCII machine token (`ascii[N]` for bounded) | `'solum:lege'` |
| `int` | Default signed host integer (`i64`) | `42` |
| `f64` | Default IEEE binary64 float | `3.14`, `∞`, `NaN` |
| `bool` | Boolean | `true`, `false` |
| `void` | Unit / no value | — |
| `none` | Absence type (the absent value is `null`) | `null` |
| `instant` | Timestamp / duration | — |
| `json` | Compile-time JSON document | `{ "key": "value" }` |
| `list<b8>` (`lb8`) | Raw byte buffer (no separate `bytes`/`byte` type) | `\|00ff\|` |

### Sized and parameterized numeric types {#sized-numeric-types}

Write the width marker or parameterized family directly in type position (see
also [Numeric widths](/language/behavior/numeric-widths.html)):

| Family | Types and ranges |
|---|---|
| Signed integers | `signed[W]` (`W ∈ 2..=65535`), shorthands `i8` `i16` `i32` `i64` `i128` `i256` `i512`, bare `int`/`signed` (`i64`) |
| Unsigned integers | `unsigned[W]` (`W ∈ 1..=65535`), shorthands `u8` `u16` `u32` `u64` `u128` `u256` `u512`, bare `unsigned` (`u64`) |
| Unbounded integer | `inf` (opt-in arbitrary precision; never inferred from a literal) |
| Binary floats | `float[S, E, M]` / `float[E, M]` (`S ∈ {0,1}`, `E ∈ 1..=11`, `M ∈ 0..=52`, `S+E+M ≤ 64`), shorthands `f16` `bf16` `f32` `f64`, OCP exponent-only `float[0, 8, 0]` (`UE8M0`) |
| Fixed-point decimals | `decimal[W, S]` / `decimal[S]` (`W ∈ 2..=64`, `10^S ≤ 2^(W-1)-1`), shorthand `d64` (`decimal[64, 8]`) |
| Complex numbers | `complex<T>`, shorthands `cf32` (`complex<f32>`), `cf64` (`complex<f64>`), imaginary unit `ⅈ` |
| Overflow / ranged policies | `trapping<W[, lo ‥ hi]>`, `saturating<W[, lo ‥ hi]>`, `wrapping<W[, lo ‥ hi]>` |

Supported native wide integer expressions and locals retain exact intermediates;
checked stores validate destination bounds before narrowing. Unsupported
inferred-wide expression trees are refused rather than silently lowered to heap
integers. Individual targets still impose width limits.

```faber locale-tabs
incipit {
    sit i32 narrow ← 7 ∷ i32
    sit u64 wide ← 255 ∷ u64
    sit f32 single ← 1.5 ∷ f32
    sit u128 big ← 1000000
    sit _ ? ← narrow
    sit _ ? ← wide
    sit _ ? ← single
    sit _ ? ← big
}
```

#### Float classification and activations {#float-methods}

Every float scalar (`f16`, `bf16`, `f32`, `f64`, `float[S, E, M]`, policy/ranged
floats) exposes zero-argument classification methods `.finite()`, `.infinite()`,
and `.nan()` (working on host and inside kernels; `is finite` is retired), plus
activations `.gelu()`, `.silu()`, and `.sigmoid()` alongside `.fma(b, c)`,
`.lerp(b, t)`, `.ldexp(k)`, and `.rsqrt()`:

```faber locale=en
import from "norma:console"

main {
    let f64 x ← 1.5
    let f64 n ← NaN
    let cf64 z ← 3.0 + 4.0 ⅈ
    console.out ⇇ "§ § § §\n"(x.finite(), n.nan(), x.silu(), z.abs())
}
```

### Raw bits {#raw-bits}

`bits[W]` (`W ∈ 1..=65535`, with power-of-two shorthands `b8`, `b16`, `b32`,
`b64`, `b128`, `b256`, `b512`) represents raw bits, not numbers. Every bitwise
operation (`∧ ∨ ⊻ ¬ ⇐ ⇒`) operates strictly at width `W`: shifting by `W` or
more produces zero, a negative shift count is `E1057`, and arithmetic on raw
bits is refused (`E1107`). Exact-width scalar bitcasts (`↦`) pair `bits[W]`
with `signed[W]`, `unsigned[W]`, `float[S, E, M]`, and `decimal[W, S]`; a
mismatched width is `E1347`:

```faber locale=en
import from "norma:console"

main {
    let u32 n ← 7
    let b32 raw ↤ n
    let u32 back ↤ raw

    let b8 flags ← 0xf0
    let b8 low ← flags ⇒ 4
    let u8 value ↤ (flags ∨ low)

    let f16 h ↤ 0.1
    console.out ⇇ "§ § § §\n"(raw, back, value, h ↦ f64)
}
```

### Nullable types and type aliases {#nullable-types}

Nullable values use the explicit union `T ∪ none` (no `T?`, `E0428`):

```faber locale=en
type UserId = int

fn find(string ?) → UserId ∪ none {
    return null
}
```

### Generics and interfaces {#interfaces}

Functions, `class`, `interface`, and `type` accept `<T>` parameters (plus
`size N`, `via P`, and numeric constraints `<float F>`, `<signed I>`,
`<unsigned U>`, `<bits B>`, `<decimal D>`). An `interface` may declare both
methods and associated `const size N` constants. A `class` declaring
`implements` must satisfy every method (`E0895` missing, `E0893` signature
mismatch) and every associated size (`E0894`):

```faber locale=en
import from "norma:console"

interface Shape {
    const size DIM
    fn area() → f64
}

class Square implements Shape {
    const size DIM = 2
    const f64 UNIT = 1.0
    let f64 side

    fn area() → f64 {
        return self.side * self.side * Square.UNIT
    }
}

main {
    let Square sq ← Square { side ← 3.0 }
    console.out ⇇ "§ §\n"(Square.DIM, sq.area())
}
```

### Collections overview {#collections}

| Type | Role | Sugar / Bounded form |
|---|---|---|
| `list<T>` | Dynamic sequence | `lf32`, `lu32`, `lb8`; bounded `list<T, [N]>`, `list<T, [lo … hi]>` |
| `map<K, V>` | Hash map (`ledger` for ordered) | — |
| `set<T>` | Unordered set | `⊂ ⊆ ⊃ ⊇` inclusion glyphs |
| `queue<T>` / `stack<T>` | FIFO queue / LIFO stack | `queue<T, [N]>`, `stack<T, [N]>` |
| `tensor<T, Shape>` | Dense shaped buffer | `tf32[4]`, `ti64[2, 3]` |
| `sparse<T, Shape>` | Sparse shaped buffer | `sf32[4]`, `si64[2, 3]` |
| `vector<T, [N]>` / `matrix<T, [R, C]>` | Register-class value vector / matrix | `vf32[4]`, `mf32[4, 4]` |
| `words[N]` / `pages[N]` | Fixed word / page storage buffers | — |
| `range<T[, step]>` | First-class range value | `0 ‥ 5`, `0 … 5`, `0 … 10 step 2` |
| `record<label: T, …>` | Structural labeled value | `{ label ← value }` |
| `cursor<T>` | Lazy stream | produced by `generator` / `async generator` |
| `promise<T[ ⇥ E]>` | Async finite result | produced by `async` functions |

### GPU and register core types {#gpu-core-types}

```faber locale=en
fn half(f16 x) → f16 { return x }

fn add_mat(matrix<f32, [2, 2]> a, matrix<f32, [2, 2]> b) → matrix<f32, [2, 2]> {
    return a.added(b)
}

fn swap(mut atomic<i32> cell, i32 value) → i32 {
    return cell.exchange(value)
}
```

### Three-kind ownership and borrow markers {#borrow-markers}

Access markers (`ref`, `mut`, `own`, `copy`) follow three distinct type kinds:

1. **Scalars and register-class `vector` / `matrix`** copy on every bind and
   store, and refuse `ref`, `copy`, and `own` with `E0739`.
2. **Bounded buffers** (`list<T, [N]>`, upper-bounded `list<T, [lo … hi]>`,
   `string[N]`, `ascii[N]`, `queue<T, [N]>`, `stack<T, [N]>`) never silently
   alias. Reading one from a named place without `copy`, `own`, or `ref` is
   `E1666` (`ref` freezes the source until last use, `E1535`/`E1537`).
3. **Aliasing containers** (unbounded `list`, `map`, `set`, `tensor`, `sparse`,
   `queue`, `stack`, `pages[N]`) **and `class` instances** alias on unmarked
   binds, enforce deep read-only (`E1662` when sharing a `let`/`ref` value into
   `mut`), and accept `ref`, `copy`, or `own`.

Bounded reference results retain their storage through Rust and Swift callable
values. Contextual closure returns are checked against borrow origins; copying a
bounded list view traps through the runtime when its bounds cannot be met.
Swift bounded strings use immutable shared storage, and bounded byte views keep
construction and append capacity checks. Rust can lend fixed lists to read-only
private generics; BASIC bounded-list aliases index the original array.

At call sites, `mut` and `own` must be repeated (`E1550` if omitted):

```faber locale=en
import from "norma:console"

fn peek_len(ref list<int> xs) → int {
    return xs.length()
}

fn inc(mut int value) → void {
    value ↑
}

fn take_buf(own list<int> buf) → int {
    return buf.length()
}

main {
    mut int n ← 1
    let list<int> xs ← [10, 20]
    let int a ← peek_len(xs)
    inc(mut n)
    let int b ← take_buf(own xs)
    console.out ⇇ "§ § §\n"(a, n, b)
}
```

#### What `copy` will not duplicate {#copy-resources}

Values with unique resource identity — `channel` handles and classes
implementing `Closable` — cannot be duplicated with `copy` (`E1663`), even when
nested inside a class field or collection:

```faber locale=en outcome=rejects
class Envelope {
    mut channel payload
}

main {
    let channel source ← call 'runtime:echo' ("hello")
    let Envelope packet ← Envelope { payload ← source }
    mut Envelope duplicate ← copy packet
    let channel ? ← duplicate.payload
}
```

### Comparison and inclusion policy {#comparison-policy}

| Operator | Family | Behaviour |
|---|---|---|
| `≡`, `≢` | Exact equality | Identical types required (structural on comparable classes/unions) |
| `≅`, `≇` | Promoted exact equality | Widens compatible numeric widths, then exact compare |
| `≈`, `≉` | Fuzzy equality | Tolerance match on floats and shaped `tensor`/`vector`/`matrix` (refused on `list`, `E1263`) |
| `≺`, `≼`, `≻`, `≽` | Ordering | Numeric, instant, text/char; ASCII `<` `>` are generic delimiters only |
| `∈`, `∉` | Containment / membership | Value in range or collection |
| `⊂`, `⊆`, `⊃`, `⊇` | Inclusion | Set and unit-step range subset/superset (`.subset`/`.subseteq`/`.supset`/`.supseteq`) |
| `⊏`, `⊑`, `⊐`, `⊒` | Shaped all-element compare | Fused scalar `bool` across `tensor`/`vector`/`matrix` (`.below`/`.beloweq`/`.above`/`.aboveeq`) |

## Variables and binding

| English | Latin | Meaning |
|---|---|---|
| `let T x ← e` | `sit` | Fixed write-once runtime binding (may be deferred and assigned once; second write is `E1502`) |
| `mut T x ← e` | `varia` | Writable runtime binding (`var` is retired, `E0324`) |
| `ref T x ← place` | `de` | Read-only reference (aliasing types) or borrowed view (bounded buffers); refused on scalars (`E0739`) |
| `const T X = e` | `fixum` | Compile-time fact with `=` (module constants and `class` type-level constants; runtime `const T x ← e` is `E0310`) |

Every binding writes its type slot (missing it is `E0288`): write an explicit
type or `_` to infer it. To discard a positional value without binding a name,
write the **name hole `?`** (`let int ? ← compute()`; `_` in a name slot is
`E0323`). Shadowing a value literal (`true`, `false`, `null`) warns `W0038`.

```faber locale=en
import from "norma:console"

const int LIMIT = 3

fn first(list<int> xs) → int {
    ref list<int> view ← xs
    return view[0]
}

main {
    let int n ← 4
    mut int total ← 0
    total ← total + n
    let int ? ← first([1, 2])
    console.out ⇇ "§ § §\n"(first([5, 6]), LIMIT, total)
}
```

### Runtime construction (`←` / `↤`) vs compile-time facts (`=`) {#runtime-binding-vs-structural-definition}

Runtime bindings, stores, and construction literals use `←` (or `↤` when
converting into the field's declared type); `=` states compile-time facts such
as constants, type aliases, enum members, and field defaults:

```faber locale=en
class Point {
    let int x = 0
    let int y = 0
}

fn make_point() → Point {
    mut int count ← 0
    count ↑
    return Point { x ← 10 + count, y ← 20 }
}
```

### Field extraction (`from`) {#ex-field-extraction}

```faber locale=en
import from "norma:console"

class Person {
    let string name
    let int age
}

main {
    let Person p ← Person { name ← "Marcus", age ← 30 }
    from p let name, age
    console.out ⇇ "§ (§)\n"(name, age)
}
```

### Postfix increment and decrement (`↑` / `↓`) {#postfix-increment-and-decrement}

Mutable numeric bindings support the postfix statements `i ↑` (increment by 1)
and `i ↓` (decrement by 1) alongside explicit `i ← i + 1`:

```faber locale=en
import from "norma:console"

main {
    mut int i ← 0
    i ↑
    i ↑
    i ↓
    console.print("§"(i))
}
```

## Collections

### `list<T>` — ordered sequence {#lista}

Create empty lists with `empty` and an explicit type (`E1339` on `let _ xs ← empty`),
or spread existing lists with `spread`:

```faber locale=en
import from "norma:console"

fn head(list<int> xs, int n) → list<int> {
    return xs.take(n) ⊥ xs
}

main {
    let list<int> a ← [1, 2, 3]
    let list<int> b ← [4, 5]
    mut list<int> combined ← [spread a, spread b]
    combined.insert(0, 0)
    combined.swap(0, 1)

    let int idx ← combined.bisect(3)
    let int ∪ none pos ← combined.position((int x) → bool ∴ x ≡ 4)
    let list<int> order ← combined.argsort<via desc>()
    let _ top ← combined.topk(2)
    let list<string> words ← ["alpha", "beta", "gamma"]
    let string joined ← words.join(", ")

    console.out ⇇ "§ § § § § §\n"(head(combined, 2), idx, pos, order, top, joined)
}
```

Key `list<T>` operations:
- **Three reads:** `xs[i]` traps fatally out of range, `xs.get(i)` returns
  `T ∪ none`, `xs.at(i)` reports on `⇥` (discharged automatically when proven
  in bounds by guards or loop bounds).
- **Checked windows:** `xs.take(n)`, `xs.take_last(n)`, `xs.drop(n)`, and
  `xs.slice(a, b)` report out-of-range bounds on `⇥` (`E1137` if unhandled
  outside `main`); `xs[a ‥ b]` is the unchecked fatal window.
- **Search & selection:** `xs.find(pred)`, `xs.position(pred)`, `xs.bisect(v)`
  / `xs.bisect<via upper>(v)`, `xs.argsort()` / `xs.argsort<via desc>()`, and
  `xs.topk(k)` / `xs.topk<via asc>(k)`.
- **Mutation & joining:** `xs.append(v)`, `xs.extend(ys)`, `xs.insert(i, v)`,
  `xs.swap(i, j)`, `xs.sort()` / `xs.sorted()`, and `list<string>.join(sep)`
  (linear `O(total_len)` string join).

### Bounded lists and containers — `[N]` {#bounded-lists}

All bounded containers write their capacity in **brackets** (`list<T, [N]>`,
`list<T, [lo … hi]>`, `string[N]`, `ascii[N]`, `queue<T, [N]>`, `stack<T, [N]>`,
`vector<T, [N]>`, `words[N]`, `pages[N]`; bare angle counts are `E0594` /
`E0657` / `E0783`). Capacity inference uses `[_]`.

- `list<int, [4]>` holds `0 … 4` elements.
- `list<int, [2 ‥ 5]>` holds 2 to 4 elements; `list<int, [1 … ∞]>` is never
  empty, so `.first()` and `.last()` return plain `int`.
- Growing past the maximum or removing below the minimum reports on `⇥`.

```faber locale=en
import from "norma:console"

fn test_bounds() → string {
    mut list<int, [2 ‥ 5]> ys ← [10, 20]
    do {
        ys.append(30)
        ys.append(40)
        ys.append(50)
        return "unreachable"
    }
    catch err {
        return "full: §"(err)
    }
}

main {
    mut list<int, [1 … ∞]> xs ← [1, 2, 3]
    xs.append(4)
    let list<int, [0 … 3]> pair ← [1, 2]
    console.out ⇇ "§ § § §\n"(xs.first(), xs.last(), test_bounds(), pair)
}
```

### `map<K, V>` — key-value map {#tabula}

```faber locale=en
import from "norma:console"

main {
    let map<string, int> fixed ← { "alice": 10, "bob": 20 }
    mut map<string, int> built ← empty
    built["alpha"] ← 1
    built["beta"] ← 2
    console.out ⇇ "§ §\n"(fixed.length(), built.length())
}
```

### Records — labeled values & `record ↔ class` conversion {#record}

A `record<x: f64, y: int>` (Latin `ratio`) is an immutable structural value
compared by label and value regardless of field order (writing a record field is
`E1500`). A bare `{ x ← 1.5, y ← 2 }` without an expected type infers a record.

Field maps specialize generic maps for concrete record shapes, including
recursive and imported maps. Within the documented Cranelift subset, field maps
support lockstep sources and uniform result conversion. Class field maps visit
reachable fields and refuse inaccessible ones.

A `record` and a `class` with the **exact same field labels and types** convert
bidirectionally field by field with `↦` or `↤` (regardless of label order;
mismatched field sets report `E1404`):

```faber locale=en
import from "norma:console"

class Coord {
    let f64 x
    let int y
}

main {
    let record<x: f64, y: int> rec ← { x ← 1.5, y ← 2 }
    let Coord c ↤ rec
    let record<y: int, x: f64> back ↤ c
    let {x, rest others} ← rec
    console.out ⇇ "§ § § §\n"(c.x, back, x, others)
}
```

### `tensor`, `vector`, and `matrix` {#tensor}

Tensors (`tensor<T, […]>`, sugar `tf32[4]`) are dense fixed-shape buffers;
`vector<T, [N]>` (`vf32[4]`) and `matrix<T, [R, C]>` (`mf32[2, 2]`) are
register-class value types that copy on `←` and refuse `ref`/`copy`/`own`
(`E0739`). Provably out-of-bounds literal indices report `E1167`:

```faber locale=en
import from "norma:console"

main {
    let tf32[6] v ↤ [1.0, 2.0, 3.0, 4.0, 5.0, 6.0]
    let tf32[3] mid ← v[1 ‥ 4]

    let vf32[3] a ↤ [1.0, 2.0, 3.0]
    mut vf32[3] b ← a
    b[0] ← 9.0

    mut matrix<f32, [2, 2]> m ↤ [[1.0, 2.0], [3.0, 4.0]]
    let int row ← 1
    m[[row, 0]] ← 7.5
    let f32 cell ← m.get([row, 1]) coalesce 0.0
    let f32 checked ← m.at([row, 1]) ⊥ 0.0

    console.out ⇇ "§ § § § § §\n"(mid, a[0], b[0], cell, checked, m)
}
```

This prints `[2.0, 3.0, 4.0] 1.0 9.0 4.0 4.0 [[1.0, 2.0], [7.5, 4.0]]`.

### `sparse<T, Shape>` — sparse fixed-shape buffer {#sparsa}

The English type word is `sparse` (writing `sparsa` in an English file is
`E0438`):

```faber locale=en
import from "norma:console"

main {
    mut sparse<f32, [2, 3]> sp ← empty
    sp.set([0, 1], 4.0)
    sp.set([1, 2], 9.0)
    let tf32[2, 2] dense ↤ [[1.0, 0.0], [0.0, 2.0]]
    let sf32[2, 2] as_sparse ↤ dense
    let tf32[2, 2] roundtrip ↤ as_sparse
    console.out ⇇ "§ § §\n"(sp.get([0, 1]), sp.count_nonzero(), roundtrip)
}
```

### Cursors — lazy streams {#cursors}

`cursor<T>` is a lazy stream yielded by `generator` (synchronous) and
`async generator` (asynchronous) functions and consumed with `for from`. See
[Functions — async and streams](/language/functions.html#async-and-streams).

### Sinks — `⇇` {#sinks}

`Sink<T>` (imported from `"norma:sink"`) is the contract for accepting one
strictly typed item. `s ⇇ x` is the statement form of `s.sink(x)`. Built-in
console streams (`console.out`, `console.err`), mutable lists, and mutable sets
support `⇇` directly across all targets:

```faber locale=en
import from "norma:console"
import from "norma:fault"
import from "norma:sink" let { Sink }

class Tally implements Sink<int> {
    mut int total = 0

    fn sink(int item) → void ⇥ fault.IoFault {
        self.total ← self.total + item
    }

    fn flush() → void ⇥ fault.IoFault {
    }
}

main {
    mut Tally tally ← Tally { total ← 0 }
    tally.sink(3)
    tally ⇇ 4

    mut list<string> log ← empty
    log.append("begin")
    log ⇇ "step"
    console.out ⇇ "§ §\n"(tally.total, log)
}
```

This prints `7 ["begin", "step"]`.

### `range<T>` — ranges {#intervallum}

`‥` is half-open (exclusive) and `…` is closed (inclusive); two-bound ranges
are bidirectional (`5 ‥ 0` counts down). Stored ranges carry an optional
compile-time step (`range<int, 2>`), and unit-step ranges support `⊂ ⊆ ⊃ ⊇`
inclusion (`E0907` on stepped ranges):

```faber locale=en
import from "norma:console"

main {
    let range<int> r ← 2 ‥ 5
    let range<int, 2> evens ← 0 … 10 step 2
    console.out ⇇ "§ § § §\n"(r, evens.length(), evens.contains(4), (2 ‥ 4) ⊂ r)
}
```

## String, char, and template literals

| Form | Type | Role |
|---|---|---|
| `'…'` | `ascii` | Fixed ASCII machine tokens (`ascii[N]` when bounded) |
| `"…"` | `string` | Unicode line strings (`string[N]` when bounded); `§` template holes |
| `«…»` | `string` | Multiline / quote-free Unicode strings (no escaping `"` or `'`; `W0055` nudges `\"` to `«…»`) |
| `` `…` `` | `forma` | Captured parameterized template (SQL / URL safe) |
| `{ "k": v }` | `json` | Compile-time JSON document |
| `\|00ff\|` | `list<b8>` | Compile-time hex byte buffer |
| `regex /…/` | `regex` | Inline regex literal (`_ /…/` where expected type is known) |

### Text indexing, `char`, and checked windows {#text-slice}

Across `string`, `string[N]`, `ascii`, and `ascii[N]`, scalar indexing yields
`char` (`s[i]` → `char`, `s.get(i)` → `char ∪ none`, `s.at(i)` → `char ⇥ E`).
`s.slice(a, b)` is checked on `⇥` (`E1137` unhandled outside `main`) and
automatically discharged when `0 ≼ a ≼ b ≼ s.length()` is proven.

```faber locale=en
import from "norma:console"

fn window(string s, int lo, int hi) → string {
    return s.slice(lo, hi) ⊥ "reported"
}

main {
    let string[8] bounded ← "hello"
    let ascii[8] a ← 'ab'
    let ascii[8] b ← 'cd'
    let string s ← "héllo"
    let char first ← bounded[0]
    console.out ⇇ "§ § § § §\n"(a + b, a ≺ b, first.letter(), s.slice(1, 3), window(s, 2, 99))
}
```

### String-template application and escapes {#string-template-application}

Format strings with `§` (positional) or `§0`, `§1`, … (numbered; gaps are
`E0757`, mixing plain and numbered warns `W0056`). String literals escape only
their own delimiter, `\`, `n`, `t`, `r`, and `u{…}` (any other escape is
`E0078`):

```faber locale=en
import from "norma:console"

main {
    let int page ← 3
    let int total ← 10
    let string msg ← "Page § of §"(page, total)
    let string numbered ← "§1 of §0, §1"(page, total)
    let string quoted ← «She said "hi"»
    console.out ⇇ "§ | § | §\n"(msg, numbered, quoted)
}
```

## Nullability and optionality

- **Nullable values (`T ∪ none`):** check with `if x ≢ null`, coalesce with
  `x coalesce fallback`, chain with `?.` / `?[` / `?(`, or assert non-null with
  `!.` / `![` / `!(`.
- **Optional slots (`optional` / `coalesce`):** mark omittable parameters or
  fields (`int port optional`, `int retries coalesce 3`).
- **`unknown`:** top-level escape type (`W0022`/`W0023` when written
  explicitly), distinct from nullability.

```faber locale=en
import from "norma:console"

class Box {
    let int ∪ none val
}

main {
    let Box ∪ none maybe_box ← Box { val ← 7 }
    let int ∪ none inner ← maybe_box!.val
    let string ∪ none provided ← null
    let string label ← provided coalesce "default"
    console.out ⇇ "§ §\n"(inner, label)
}
```

## Conversions (`↦`, `↤`, `via`) and static ascription (`∷`)

- **`↦` (runtime conversion)** converts across types in expression position;
  **`↤` (conversion-directed assignment)** converts directly into a typed
  destination without repeating the target type (`let int n ↤ raw ⊥ 0`).
- **`via` conversion hints** make lossy or representation-dependent conversions
  explicit:
  - Float/decimal → integer rounding: `via floor`, `via ceil`, `via half_even`,
    `via trunc` (omitting rounding is `E1367`).
  - Integer radix formatting/parsing: `via hex`, `via bin`, `via oct`.
  - Byte-order serialization (`list<b8>` ↔ numbers/tensors/complex): `via le`,
    `via be` (`E1349` / `E1352` / `E1379` when omitted).
  - Unicode scalar code points: `char ↦ u32 via code` and `int ↦ char via code`.
- **`∷` (static ascription)** states a compile-time type fact for literals and
  provable types (`7 ∷ i32`); narrowing or cross-family `∷` is refused with
  `E1392`.
- Text → `bool` accepts only the active locale's exact boolean words (`"true"` /
  `"false"` in `en`), and `string ↦ list<…>` is refused (`E1429`).

```faber locale=en
import from "norma:console"

main {
    let int parsed ↤ "42" ⊥ 0
    let int rounded ↤ 3.7 via floor
    let bool ok ↤ "true" ⊥ false
    let bool nope ↤ "yes" ⊥ false
    let i32 narrow ← 7 ∷ i32
    let u32 codepoint ↤ "A"[0] via code
    console.out ⇇ "§ § § § § §\n"(parsed, rounded, ok, nope, narrow, codepoint)
}
```
