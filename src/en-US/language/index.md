+++
title = "The Faber language"
section = "language"
order = 0
sources = []
+++

Everything you need to read Faber is on this page. The pages beneath it go
deeper on each part, but nothing here is a placeholder — if you read this far
and stop, you can read a Faber program.

## A whole program {#whole-program}

```faber locale-tabs
importa ex "norma:console"

functio saturate(numerus x) → numerus {
    si x ≺ 0 ergo redde 0
    si x ≻ 255 ergo redde 255
    redde x
}

incipit {
    sit numerus v ← saturate(300)
    console.print("§"(v))
}
```

That is a complete, compilable entry point. Reading it left to right:

| Piece | What it is |
|---|---|
| `import from "norma:console"` | imports the standard-library console module |
| `fn` | declares a function |
| `int x` | **the type comes before the name** — always, everywhere |
| `→ int` | the return type |
| `if … then` | a compact single-branch conditional |
| `return` | return a value |
| `main` | the program entry point |
| `let` | a fixed write-once binding (`mut` is writable) |
| `←` | bind or store a value at runtime |
| `console.print("§"(v))` | format with `§` and write a line to stdout |

## Type before name, always {#type-first}

This is the single rule that makes the rest of the grammar small:

```faber locale-tabs
importa ex "norma:console"

incipit {
    # a declaration
    sit numerus count ← 0
    # another
    sit textus name ← "Marcus"
    # a generic
    sit lista<numerus> scores ← [1, 2, 3]
    # a nullable
    sit numerus ∪ nihil maybe ← nulla
    console.out ⇇ "§ § § §\n"(count, name, scores, maybe)
}
```

There is no `name: type` form to learn. A declaration is a type followed by a
name, whether it is a parameter, a local, or a field. Four binding words say
how a name is bound:

- `let` — a fixed, write-once binding
- `mut` — a writable binding
- `ref` — a read-only reference or view: a re-pointable read-only name over an aliasing container or `class` place, or a borrowed read-only view over a bounded buffer (freezing the source until last use); refused with `E0739` on scalars and register-class vectors/matrices
- `const` — a compile-time fact set with `=`

Every binding writes its type slot; `_` asks the compiler to infer the type,
and `?` is the name hole that discards a positional binding without inventing a
dummy identifier (`let int ? ← compute()`). See [Types and values](/language/types.html).

## Core glyphs, and what they mean {#glyphs}

Faber uses a small fixed set of symbols for structure. They never localize —
they are the same in every reader locale, which is what keeps a program
recognizable across languages.

| Glyph | Meaning |
|---|---|
| `←` | runtime bind, store, or struct-field construction |
| `↤` | conversion-directed assignment into a typed destination |
| `↢` | await-directed declaration initializer (`let T x ↢ fut`) |
| `⇇` | copy-into tensor storage or push into a `Sink<T>` (`console.out ⇇ "…\n"`) |
| `→` | function return type or function type |
| `⇥` | alternate exit — the typed error channel |
| `∪` | union type, most often `T ∪ none` for nullable |
| `∴` | valued single-expression return body or closure joint |
| `≡` / `≢` | equality / inequality (`≺ ≼ ≻ ≽` for ordering) |
| `?` | name hole — discards a positional binding without reading it |

Two more appear when converting or asserting types in expressions: `∷` for a
compile-time ascription and `↦` for an explicit runtime conversion (`⊥` supplies
a fallback on failable calls or conversions). Full table in
[Glyphs and Latin](/language/glyphs.html).

## The words you write, and the compiler's Latin {#latin}

The words in the English view above — `fn`, `if`, `return`, `let`, `int` — are
the spellings an English reader writes (and `en` is the compiler's default
surface for untagged files). Latin is one reader locale like the rest; the pack
files are keyed by Latin spellings, so the grammar document prints its Latin
identity rendering beside the others. `faber convert --to la` prints any
program in Latin, and [reader locales](/language/reader-locales.html) render
the same program in thirteen language surfaces (`en`, `la`, `ar`, `de`, `es`,
`fr`, `hi`, `pt-BR`, `ru`, `th-TH`, `vi`, `zh-Hans`, `zh-Hant`). The glyphs and
the type-first shape survive every rendering untouched — and identifiers like
`saturate` are never translated.

## Behavior guides {#behavior}

Short design deep-dives on why Faber behaves the way it does:

| Guide | What it explains |
|---|---|
| [Type-first declarations](/language/behavior/type-first.html) | `T name`, `_` type hole, `?` name hole, `↤`, and the three-kind ownership model |
| [The glyph law](/language/behavior/glyph-law.html) | arrows for runtime effects vs `=` for compile-time facts |
| [Numeric widths](/language/behavior/numeric-widths.html) | exact integer widening, store-site policies, ranged floats, host vs kernel rounding |
| [Sealed locales](/language/behavior/sealed-locales.html) | why each file commits to one of the thirteen locale packs |
| [Packages and modules](/language/behavior/packages.html) | `faber.toml`, imports, single files, and `fsh` scripts |
| [Errors and testing](/language/behavior/errors-and-tests.html) | `⇥` error channels, `⊥` defaults, fatal traps, and `faber test` on `clif-jit` |

## Where the rest lives {#deeper}

| Page | What it covers |
|---|---|
| [Overview](/language/overview.html) | one real program, core guarantees, and where Faber compiles |
| [Types and values](/language/types.html) | primitives, arbitrary widths, collections, strings, nullability, conversion, bindings |
| [Functions and control flow](/language/functions.html) | parameters, returns, branching, loops, closures, async, generics |
| [Errors and testing](/language/errors.html) | the `⇥` error channel, `⊥` defaults, `@ conversion`, `+++ faber test`, and `faber test` |
| [Glyphs and Latin](/language/glyphs.html) | the full glyph table, math prefix words, vocabulary rationale, canonical vs sugar |
| [Reader locales](/language/reader-locales.html) | how one program renders in thirteen surfaces |
| [Capabilities and frames](/language/capabilities.html) | `call` dispatch, capability leaves, and the host I/O boundary |
| [Tensor computation](/language/tensor-compute.html) | reductions, carried folds, grouping, scans, edge policies, `kernel`, `do batch`/`device`/`eligible` |
