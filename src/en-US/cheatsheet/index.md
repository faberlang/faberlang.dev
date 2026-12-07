+++
title = "Cheat sheet"
section = "cheatsheet"
order = 3
sources = []
+++

Short examples of how Faber is actually written. Every snippet on these pages
compiles against Faber 1.32.0 — they are checked against the compiler on each
build, not typed from memory.

This is not the [corpus](/corpus/). The corpus is the exhaustive reference: one
page per keyword, every construct registered and measured. The cheat sheet is
the opposite shape — a handful of pages, each showing the two or three ways
people really write something.

## The feel of the language {#feel}

Three signals do most of the work. Types come before names, behaviour words
render in thirteen reader locales (English default, Latin canonical), and
structure is carried by glyphs rather than punctuation soup.

```faber locale-tabs
functio divide(numerus a, numerus b) → numerus ∪ nihil {
    si b ≡ 0 ∴ nulla
    redde a / b
}
```

`numerus a` — type first, then the name. `→` introduces the return type. `∪`
joins types into a union, so this returns an integer *or* nothing. `≡` is
equality. `∴` is the valued-return joint (`si b ≡ 0 ∴ nulla` returns `nulla`
when `b` is zero). `redde` returns.

A whole program, doing real work:

```faber locale-tabs
importa ex "norma:console"

incipit {
    sit lista<f32> valores ← [1.0, 2.0, 3.0, 4.0, 5.0, 6.0]
    sit tensor<f32, [2, 3]> matrix ↤ valores
    sit f32 medium ← (reducta via summa ex matrix apud [i, j]) ÷ 6.0
    console.print("§"(medium))
}
```

`importa ex "norma:console"` brings the standard console module into scope.
`incipit` (English `main`) is the entry point. `sit` (`let`) binds a fixed name.
`←` stores a value right-to-left into the name, and `↤` converts into the
destination's declared type without repeating it. `console.print("§"(medium))`
formats and writes one line to stdout.

## By topic {#topics}

| Page | What it covers |
|---|---|
| [Entry points](/cheatsheet/entry-points.html) | `incipit`, `incipit fiet` (`main async`), `nucleum` (`kernel`), `#!` shebangs, CLI arguments and annotations |
| [Bindings](/cheatsheet/bindings.html) | `sit` / `varia` / `de` / `fixum`, `←` / `↤` / `↢` / `⇇`, type holes `_` and name holes `?`, destructuring |
| [Types and widths](/cheatsheet/types.html) | Arbitrary numeric widths, policies, ranges, bounded collections, tensors, vectors, complex numbers, sets |
| [Generics](/cheatsheet/generics.html) | Type, `size`, and `via` policy parameters, constrained parameters, `implet`, `genus`, and `implendum` |
| [Loops](/cheatsheet/loops.html) | `itera` over values, keys, ranges, `ante`/`usque`, `dum`/`donec` guards, reductions, scans, and `filum` lanes |
| [Control flow](/cheatsheet/control-flow.html) | `si` / `sin` / `secus`, `∴`, `when` / `✓ ✗`, `elige`, `discerne`, `custodi`, closures, and `exspecta` |
| [Errors and catching](/cheatsheet/errors.html) | The `⇥` error channel, `iace`, `mori`, `⊥` fallbacks, `cape`, `promissum<T ⇥ E>`, and `fac` regions |
| [Conversions](/cheatsheet/conversions.html) | `↤` and `↦`, `via` policies, `⊥` recovery, bitcasts, `ratio ↔ genus`, and `∷` compile-time ascription |
| [Imports](/cheatsheet/imports.html) | `norma:*`, local files, `sit` / `sit { … }` selective imports, `publica` re-exports, and target-bound imports |
| [Reader locales](/localization.html) | The same program in thirteen human languages, side by side |
| [Testing](/cheatsheet/testing.html) | `probandum`, `proba`, `praepara`/`postpara`, modifiers, `adfirma`, co-located `+++ faber test` sections |
| [Commands](/cheatsheet/commands.html) | The daily `faber` CLI loop, `fsh`, device execution, and diagnostics |

## Keywords you will meet first {#keywords}

The core words that carry most Faber source, shown in canonical Latin and
English (`la` / `en`). Each links to the page that shows it in use.

| Latin | English | Means | Shown on |
|---|---|---|---|
| `incipit` | `main` | Program entry point | [Entry points](/cheatsheet/entry-points.html) |
| `incipit fiet` | `main async` | Async program entry point | [Entry points](/cheatsheet/entry-points.html) |
| `nucleum` | `kernel` | Device-dispatchable compute kernel | [Entry points](/cheatsheet/entry-points.html) |
| `functio` | `fn` | Declare a function | [Generics](/cheatsheet/generics.html) |
| `redde` | `return` | Return a value | [Control flow](/cheatsheet/control-flow.html) |
| `sit` | `let` | Bind a write-once name | [Bindings](/cheatsheet/bindings.html) |
| `varia` | `mut` | Bind a writable name | [Bindings](/cheatsheet/bindings.html) |
| `de` | `ref` | Bind a read-only view or alias | [Bindings](/cheatsheet/bindings.html) |
| `fixum` | `const` | Declare a compile-time constant or static size | [Bindings](/cheatsheet/bindings.html) |
| `genus` | `class` | Declare a named class type | [Generics](/cheatsheet/generics.html) |
| `typus` | `type` | Name an alias for a type | [Types and widths](/cheatsheet/types.html) |
| `si` / `sin` / `secus` | `if` / `elif` / `else` | Conditional branching | [Control flow](/cheatsheet/control-flow.html) |
| `elige` | `switch` | Select over open values | [Control flow](/cheatsheet/control-flow.html) |
| `discerne` | `match` | Exhaustive match over closed sets (unions, enums, policies) | [Control flow](/cheatsheet/control-flow.html) |
| `casu` | `case` | A case arm | [Control flow](/cheatsheet/control-flow.html) |
| `itera` | `for` | Iterate over collections or ranges | [Loops](/cheatsheet/loops.html) |
| `dum` | `while` | Loop or guard while a condition holds | [Loops](/cheatsheet/loops.html) |
| `donec` | `until` | Stop guard when a condition holds | [Loops](/cheatsheet/loops.html) |
| `reducta` | `reduce` | Fold or carried-state reduction | [Loops](/cheatsheet/loops.html) |
| `fac` | `do` | Structured block, `do … while`, or execution region | [Errors and catching](/cheatsheet/errors.html) |
| `iace` | `throw` | Send a value down the error channel | [Errors and catching](/cheatsheet/errors.html) |
| `cape` | `catch` | Catch from the error channel | [Errors and catching](/cheatsheet/errors.html) |
| `mori` | `panic` | Abort on an unrecoverable fault | [Errors and catching](/cheatsheet/errors.html) |
| `exspecta` | `await` | Await a promise (`await`, `return await`, `yield await`) | [Control flow](/cheatsheet/control-flow.html) |
| `importa` | `import` | Import a module or item | [Imports](/cheatsheet/imports.html) |
| `proba` | `test` | Declare a test case | [Testing](/cheatsheet/testing.html) |

## Glyphs {#glyphs}

| Glyph | Reads as |
|---|---|
| `←` | bind / runtime store — put the value on the right into the place on the left |
| `↤` | convert-assign — convert into the destination's declared type |
| `↢` | await-assign — await a promise and bind its resolved value |
| `⇇` | copy-into — write in place into tensor storage or deliver to a `Sink<T>` |
| `→` | returns this type (functions and function types) |
| `⇥` | …and may fail with this error type (error channel) |
| `↦` | convert to this type |
| `⊥` | inline fallback value when a conversion or failable call fails |
| `≡` / `≢` | equals / not equals |
| `≺` / `≼` / `≻` / `≽` | less, less-or-equal, greater, greater-or-equal |
| `✓` / `✗` | value conditional: `cond ✓ when_true ✗ when_false`, also `when cond then when_true else when_false` |
| `∪` / `∩` | union of types / intersection of interface bounds |
| `∈` | domain membership for a `via` policy parameter (`via P ∈ [a, b]`) |
| `∴` | valued-return joint (`if c ∴ expr`, `fn f(int x) → int ∴ x + 1`, closures) |
| `‥` / `…` | half-open range (`0 ‥ 10`) / inclusive range (`0 … 10`) |

Full discussion: [Glyphs and Latin](/language/glyphs.html).
