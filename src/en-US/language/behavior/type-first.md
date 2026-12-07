+++
title = "Types before names"
section = "language"
order = 11
sources = [
  "radix/corpus/conversio/",
]
+++

Faber puts the type before the name in every declaration — parameters, locals,
and fields alike. A variable is `f64 low`, never `low: f64`. A function is
`fn center() → f64`, with the return type after the arrow.

The choice is about what a reader learns first. The type tells you *what kind
of thing* this is; the name tells you *which one*. Reading shape before
binding also matches languages whose grammar runs from category to instance,
so a declaration scans the same way whether the keywords are English, Chinese,
or Arabic.

There is one form to learn. A declaration is a type followed by a name, and it
is the same shape whether it is a parameter, a local, a field, or a return.

## Bindings and the three-kind ownership model {#bindings}

Four binding words say how a name is bound:

| Word | Meaning |
|---|---|
| `let` | a fixed, write-once runtime binding (`←` or `↤`) |
| `mut` | a writable runtime binding (`←` or `↤`) |
| `ref` | a read-only reference or borrowed view (kind-dependent; see below) |
| `const` | a compile-time fact, set with `=` |

Every runtime binding writes its type slot: an explicit type, or `_` to infer
the type from the initializer. To discard a positional value without inventing
a dummy identifier, write the **name hole `?`** in the name slot (`let int ? ← compute()`,
`fn ignore(string ?) → void`, `for from xs let ? { … }`). The two holes never
substitute for each other: `_` infers a type or shape, while `?` discards a
name and binds nothing.

How unmarked assignment (`b ← a`) and `ref` / `copy` / `own` behave follows
Faber's three type kinds:

1. **Scalars and register-class `vector` / `matrix`** copy the whole value on
   every bind and store, and refuse `ref`, `copy`, and `own` with `E0739`.
2. **Bounded buffers** (`list<T, [N]>`, upper-bounded `list<T, [lo … hi]>`,
   `string[N]`, `ascii[N]`, `queue<T, [N]>`, `stack<T, [N]>`) do not silently
   alias. Acquiring one from a named place without a marker is `E1666`: spell
   `copy` (deep duplicate), `own` (move), or `ref` (borrowed read-only view
   that freezes the source until last use, enforcing `E1535`/`E1537`).
3. **Aliasing containers** (unbounded `list`, `queue`, `stack`, `map`, `ledger`,
   `set`, `tensor`, `sparse`, `pages[N]`) **and `class` instances** alias on
   unmarked `b ← a`, take value-side `copy` or `own`, and accept `ref T x ← place`
   as a re-pointable read-only name. Read-only is deep: storing a `let` or `ref`
   aliasing value into a `mut` cell without `copy` or `own` is `E1662`.

## Absence and omission are different {#absence}

Faber keeps two ideas separate that many languages collapse into `T?` or
`Option<T>`:

- **Absence in a value** is a union: `int ∪ none`. The value domain includes
  the absence (`null`), and a function can return it.
- **Omission at a call site** is a post-name marker: `optional` (or a default
  `coalesce expr`). The slot may be left out; the type itself is unchanged.

Keeping them syntactic means a reader can tell *a value that may be missing*
from *an argument you need not pass* without reading the signature twice.

## Values do not convert by accident {#conversion}

A value has a type, and moving between numeric families or distinct types is
explicit. `∷` is a compile-time ascription; `↦` converts an expression at run
time (`x ↦ f64`); and `↤` is conversion-directed assignment when the destination
already names the target type (`let f64 f ↤ n`, `let int parsed ↤ text ⊥ 0`),
avoiding writing the type twice.

Cross-policy integer stores need no explicit `↦`: the destination cell's policy
applies to the exact integer value directly (`let saturating<u8> clamped ← n`).
Crossing between integer, decimal, and float still requires `↦` or `↤`, and a
float or decimal converts to an integer only with a rounding word
(`x ↦ int via floor`, `ceil`, `half_even`, or `trunc`).

```faber locale=en
import from "norma:console"

fn saturate(int x) → int {
    if x ≺ 0 then return 0
    if x ≻ 255 then return 255
    return x
}

main {
    let int v ← saturate(300)
    let f64 scaled ↤ v
    let int ∪ none maybe ← null
    let int ? ← saturate(-5)
    console.out ⇇ "§ § §\n"(v, scaled, maybe)
}
```

```text
$ faber run
255 255.0 none
```

`saturate` declares its parameter and return types up front, `scaled` converts
`v` into `f64` with `↤` without repeating `f64`, `maybe` is a union that
includes `none`, and `let int ?` discards an unused result cleanly. When type
information is genuinely absent, the compiler reports the gap and stops rather
than guessing.

[Types and values](/language/types.html) has the full inventory, including
arbitrary widths, collections, strings, and numeric conversions.
