+++
title = "Design notes"
section = "reference"
order = 3
sources = [
  "radix/docs/design/README.md",
]
+++

## Commandments

*Nine rules that make Faber feel like Faber.*

These are the design laws that define Faber's character. Syntax can evolve and
features can be added, but changes should preserve these principles. A program
that violates them may be valid Faber, but it does not feel like Faber.

The commandments apply at every level — from the grammar itself down to how
standard library APIs are named. They are the reason a reader can identify
Faber source at a glance, regardless of which human language the keywords are
rendered in or which target backend the code compiles to.

### I. Types before names {#i-types-before-names}

Declarations read from shape to binding. The type comes first because the
reader needs to know *what kind of thing* this is before the name
tells them *which* thing. This aligns with languages whose
grammatical order reads from category to instance — Chinese, Hindi, Arabic
— and produces declarations that scan uniformly.

```faber locale=en
# Type before name in every declaration
fn format_profile(string name, int age) → string {
    return "§ (§)"(name, age)
}

main {
    let string name ← "Aelia"
    let int age ← 30
    let string ? ← format_profile(name, age)
}
```

### II. Mechanical over magical {#ii-mechanical-over-magical}

The same construct should mean the same thing everywhere. If a reader needs
distant context to know what a symbol does, the syntax is suspect. Faber
prefers explicit, local reasoning — the declaration site carries enough
information to understand what will happen at the use site.

```faber locale=en
# The meaning of a call is determined by the function's signature,
# not by invisible trait resolution or implicit conversions.
fn double(int n) → int {
    return n * 2
}
```

### III. Glyphs carry structure {#iii-glyphs-carry-structure}

Structural and operator meaning uses glyphs, not words: `←`
for binding and runtime construction, `↤` for conversion-directed assignment,
`→` for return type, `⇥` for error exit, `∴` for valued single-expression
return bodies, `≡` for equality, `∪` for union types. Glyphs are universal —
they never localise and never change meaning across renderings. A Thai reader
and a French reader see the same glyphs, even if the keywords around them
differ.

### IV. Words carry behaviour {#iv-latin-carries-behaviour}

Words are for declarations, statements, lifecycle, and behavioural intent:
`fn`, `class`, `let`,
`mut`, `return`, `catch`.
These are bindable through reader-locale packs — they are the vocabulary,
not the grammar. Underneath the thirteen reader surfaces, the pack files are
keyed by one classical Latin spelling per word. That choice is not about Latin
superiority; it is about picking *one* consistent source key so that all
keywords belong to the same register and no keyword is privileged by being the
language the implementation was written in.

### V. Conjugation carries time and flow {#v-conjugation-carries-time-and-flow}

When the same root logic can run synchronously, asynchronously, or as a
generator, the verb form carries that execution mode. Ownership pairs — mutate
in place vs return a copy — use related forms of the same stem (`sort` vs
`sorted`, `add` vs `added`, `read_line` vs `read_line_async`). The standard
library (Norma) follows this naming convention across every module. The
compiler does not enforce or derive verb forms — it is a naming policy, not a
language feature.

### VI. One sign, one job {#vi-one-sign-one-job}

A glyph or keyword may have exact aliases, but it should not carry unrelated
meanings. Aliases must point back to one canonical concept. This is the
principle that drives Faber's split between `←` / `↤` (runtime assignment and
runtime field construction) and `=` (compile-time facts: constants, type
aliases, enum values, field defaults, annotations). Most languages collapse
both into `=`, hiding whether a line executes at runtime or states a static
definition.

```faber locale=en
const int ORIGIN = 0

class Point {
    let int x = ORIGIN
    let int y = ORIGIN
}

fn step() → int {
    # ← is always runtime flow (bindings, stores, and construction literals)
    mut int count ← 0
    count ← count + 1

    let Point p ← Point {
        x ← 10,
        y ← 20
    }
    return p.x + p.y + count
}
```

### VII. Runtime flow is explicit {#vii-runtime-flow-is-explicit}

Runtime binding, reassignment, mutation, and runtime struct construction use
`←` (or `↤` when converting into a typed destination); compile-time facts use
`=`. A reader scanning source can see every runtime data-flow operation
immediately: every arrow is a runtime event. There is no syntactic ambiguity
about whether `=` means "store into this variable" or "define this constant."

### VIII. Absence is typed {#viii-absence-is-typed}

Nullable value types are written as unions: `T ∪ none`. Optional
declaration slots use post-name markers: `optional`. These are
distinct concepts — *a value that may be absent* vs *a slot the
caller may omit* — and Faber keeps them syntactically separate rather
than collapsing both into `T?` or `Option<T>`.

```faber locale=en
fn find(string ?) → int ∪ none {
    return null
}

fn connect(string ?, int port optional) → int {
    return port coalesce 443
}
```

### IX. The compiler does not guess to hide missing information {#ix-compiler-does-not-guess}

Missing type information is an analysis problem to fix upstream, not a codegen
detail to paper over. The compiler never silently infers a type that the
programmer did not provide when the information is genuinely absent — it
reports the gap and stops. This is the rule that keeps Faber honest: if a
reader cannot determine what a symbol means from local source, the compiler
should not pretend it can.

### Purpose {#purpose}

The commandments exist to answer a question that comes up in every language
design discussion: "Is this change still Faber?" They are the invariant
check — not against a feature list, but against a character. A change that
violates a commandment may still be a good idea, but it should be recognised
as a departure from Faber's design character rather than a routine addition.

In practice, the commandments most often serve as review criteria for new
syntax proposals. A proposal that weakens "types before names" by adding a
name-first alternative, or blurs "one sign one job" by overloading a glyph,
must justify why Faber should bend its character for that feature.

## Core design pillars {#design-pillars}

Beyond the nine commandments, several architectural laws govern the compiler,
type system, and standard library:

- **Exact numeric semantics with store-site policy:** Integer arithmetic is
  exact across arbitrary static widths (`signed[W]` / `unsigned[W]` up to
  65535 bits) and checks overflow only when writing into a destination cell
  (`trapping`, `wrapping`, or `saturating`). Host floats widen to `f64` and
  round once at the store; device kernels round at each operation's declared
  width.
- **Sealed reader locales:** One grammar and AST back thirteen locale surfaces.
  Each file commits to one locale pack (default `en`); foreign keywords, types,
  and translated members are refused rather than silently mixed.
- **Explicit error channels (`⇥`) and defaults (`⊥`):** Recoverable errors live
  on the typed `⇥` channel and must be handled, converted, or defaulted with
  `⊥`. Fatal bugs (`trap`, `panic`, out-of-bounds `[i]`) abort cleanly instead
  of masquerading as recoverable errors.
- **Three-kind value and ownership model:** Scalars and register-class vectors
  or matrices copy by value; bounded buffers require explicit `copy`, `own`, or
  borrowed `ref` acquisition from named places; aliasing containers and classes
  alias on bind with deep read-only enforcement.
- **Device-neutral shaped compute:** `kernel` declarations and shaped tensors
  lower through a shared kernel IR (`radix-kir`) to CPU workers, Metal, CUDA,
  AMD (HIP), and WGSL without silent CPU fallbacks.

## Standard library (`norma:*`) {#stdlib-design-docs}

Norma ships embedded inside the `faber` binary under English module names
across every reader locale. Run `faber doc norma` to list all modules or
`faber doc norma:<module>` to inspect exact signatures.

| Module | Role |
|---|---|
| `norma:console` | Standard streams (`console.print`, `console.out`, `console.err`, `read_line`, TTY control) |
| `norma:fs`, `norma:fs/path` | File-system I/O and pure pathname operations |
| `norma:text` | Unicode text helpers and cursor utilities |
| `norma:math` | Mathematical constants and host helpers |
| `norma:time` | Wall-clock and monotonic timestamps, durations |
| `norma:process` | `argv`, environment variables, exit, subprocesses |
| `norma:json`, `norma:toml`, `norma:csv`, `norma:sexp` | Structured wire formats (parsers, cursors, serializers) |
| `norma:http`, `norma:net`, `norma:websocket` | TCP sockets, HTTP client/server/SSE, WebSockets |
| `norma:db` | Owned SQLite database resources |
| `norma:crypto`, `norma:encoding`, `norma:random` | Hashing/cryptography, base64/hex codecs, entropy |
| `norma:fault`, `norma:sink`, `norma:order`, `norma:value` | Shared I/O fault union, `Sink<T>`, ordering contracts, dynamic values |
| `norma:tensor`, `norma:vector`, `norma:kernel`, `norma:machine` | Tensor recipes, vector intrinsics, kernel and host introspection |

## History

### Origins {#origins}

The first commit to the compiler was made on **December 20, 2025** as a
TypeScript prototype with a single `docs/decisions.md` file. The second commit
codified five Architecture Decision Records that still shape the language
today.

**ADR-003**, titled "Case endings carry semantic meaning," established at
the very beginning that Latin morphology would be more than a
keyword-skin — the compiler would understand declension and conjugation
to infer program intent. The original case mappings were:

```text
Nominative  (subject)       →  return value, caller
Accusative  (direct object)  →  primary argument
Dative      (indirect obj.)  →  recipient, callback, destination
Genitive    (possession)     →  property access, "of" relationships
Ablative    (instrument)     →  dependencies, context, "using X"
```

The same document noted: *"Verb conjugation is a natural follow-on
question (future tense → async?)."* This seed grew into the **morphologia**
naming convention, where standard-library methods distinguish sync vs async
and mutate-in-place vs copy-out by verb form without requiring the compiler
to parse human morphology.

The project began in TypeScript, was rewritten in Rust, and remains
experimental throughout the 1.x line (edition `balbus`, with breaking changes
allowed across minor releases ahead of edition `hyginus` in 2.0). The original
five ADRs (`.fab` source extension, rich error hints, morphological naming,
recursive-descent parser, custom AST) still trace directly to the live
compiler.

### Releases {#releases}

Prebuilt CLI archives — current Faber release at the top, then every published
tag and binary from [faberlang/releases](https://github.com/faberlang/releases):

- [Releases](/releases/) — download links and historical inventory
- [Start](/start/) — hand your model one link to install Faber
