+++
title = "The glyph law"
section = "language"
order = 10
sources = [
  "radix/corpus/assignatio/",
  "radix/corpus/operatores/",
]
+++

Most languages spell two different jobs with one symbol. `=` defines a constant
or field default at compile time and also stores a value into a variable at run
time. Those jobs happen at different times, and a reader should not have to
guess which one a line is doing. Faber splits them.

- `←` is a **runtime store or construction**. It binds a value to a name,
  reassigns a mutable place, or populates a field in a runtime construction
  literal (`Point { x ← 10, y ← 20 }`). Every `←` executes at run time.
- `↤` is **conversion-directed assignment**. When the destination already fixes
  the type, `let f64 x ↤ n` or `count ↤ text ⊥ 0` converts and stores without
  repeating the type (`via` and `⊥` follow directly).
- `↢` is **await-directed declaration**. Inside an `async` body or `main async`,
  `let T x ↢ future` awaits a `promise` and binds its resolved value (`let T ? ↢ future`
  awaits and discards).
- `⇇` is **copy-into / sink**. It writes tensor values in place into existing
  writable device or host tensor storage, or pushes one typed item into a
  `Sink<T>` (`console.out ⇇ "§\n"(v)`).
- `↑` / `↓` are **postfix increment / decrement statements** (`count ↑`, `count ↓`).
- `=` is a **compile-time fact**. It defines constants (`const int LIMIT = 255`),
  `type` aliases, enum members, class field defaults, and annotation metadata.
  Nothing about `=` runs at runtime.
- `→` declares a function's return type (and function types); `⇥` declares its
  error channel.
- `≡` / `≢` test equality, `↦` converts an expression at run time, `∷` ascribes
  a type at compile time, and `⊥` supplies a fallback on a failable call or
  conversion.

The rule behind the split is *one sign, one job*. A reader can scan any Faber
function and spot every runtime data-flow event immediately: every arrow is
live, and every `=` is settled before the program starts.

## What it looks like {#shape}

```faber locale=en
import from "norma:console"

const int STEP = 1

class Point {
    let int x = 0
    let int y = 0
}

main {
    let Point p ← Point { x ← 10, y ← 20 }
    mut int count ← 0
    count ← count + STEP
    count ↑
    let f64 total ↤ p.x + count
    console.out ⇇ "§ § §\n"(p.x, count, total)
}
```

```text
$ faber run
10 2 12.0
```

`const int STEP = 1` and the field defaults `= 0` are compile-time facts. Inside
`main`, `←`, `↑`, `↤`, and `⇇` are runtime events in sequence. Nothing here is
a matter of style; the glyph decides.

## One canonical spelling, many sugars {#canonical}

The same separation runs one level up, between *what a construct means* and
*how it is spelled*. Faber defines one canonical spelling for each construct
and accepts sugar spellings that parse to the same node. `faber convert --to la`
re-emits a file on the Latin surface, and `faber format` re-emits through the
same HIR at the file's own locale.

- **Bracketed capacities and tensor sugar:** `list<T, [N]>`, `string[N]`,
  `ascii[N]`, `queue<T, [N]>`, `stack<T, [N]>`, and `vector<f32, [4]>` share
  one capacity syntax (`tf32[4]` and `tensor<f32, [4]>` are the same type;
  `vf32[4]` and `vector<f32, [4]>` are the same type; `lb8` is `list<b8>`).
- **Wide and parameterized numeric types:** `i8`..`i512` are shorthands for
  `signed[W]` (`W ∈ 2..=65535`), `u8`..`u512` for `unsigned[W]` (`1..=65535`),
  `b8`..`b512` for `bits[W]` (`1..=65535`), `f16`/`bf16`/`f32`/`f64` for
  `float[S, E, M]`, and `d64` for `decimal[64, 8]`.
- **Annotations and reader locales:** `@ option verbose …` and its braced
  record parse to the same annotation node, and all thirteen reader-locale
  packs parse to the same AST and HIR.

## Why it matters {#why}

Two properties fall out of the split:

- **Local reasoning.** Nothing about a line depends on distant context. A
  reader sees compile-time facts and runtime steps separately, without knowing
  a library's internals.
- **Lossless round-trips.** Because the canonical form is defined and every
  sugar or locale pack maps to it, a program can be formatted, converted, or
  re-emitted without changing its meaning. The glyphs and the type-first order
  survive every rendering; only the words change.

The full glyph inventory, including math prefix words, tensor algebra, and
inclusion operators, is in [Glyphs and Latin](/language/glyphs.html). The
design laws that keep these choices stable are in
[Design notes](/reference/design.html).
