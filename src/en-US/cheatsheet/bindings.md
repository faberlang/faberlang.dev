+++
title = "Bindings"
section = "cheatsheet"
order = 32
sources = []
+++

Binding a name to a value. `←` is the runtime store glyph: the value on the
right goes into the place on the left. `=` is reserved for compile-time facts
(constants, type aliases, enum members, annotations, and compile-time-verified
field defaults).

## Fixed, writable, and deferred bindings {#sit-varia}

`sit` (`let`) binds a name once. `varia` (`mut`) binds a name you intend to
change. A `sit` binding may also be declared without an initializer and assigned
exactly once later.

```faber locale-tabs
importa ex "norma:console"

incipit {
    sit numerus limit ← 10
    varia numerus count ← 0
    sit textus status

    count ← count + 1
    si count ≺ limit {
        status ← "running"
    } secus {
        status ← "done"
    }
    console.print("§ § §"(limit, count, status))
}
```

Assigning a `sit` name a second time is a compile error (`E1502`), not a
convention. Reach for `sit` first and widen to `varia` only where the value
genuinely moves. `fixum` (`const`) is not a run-time binding: it declares a
compile-time fact with `=`, and a run-time `fixum numerus x ← 1` is refused
(`E0310`).

## Compile-time constants and `size` witnesses {#const-size}

Module and class constants use `fixum` (`const`) with `=`. Static dimensions use
`fixum magnitudo` (`const size`). To promote a run-time integer into a dimension
that can parameterize a tensor type, bind a write-once `size` witness with
`sit magnitudo N ← n` (`let size N ← n`):

```faber locale-tabs
importa ex "norma:console"

fixum numerus MAX_ITEMS = 64
fixum magnitudo WIDTH = 4

incipit {
    sit numerus runtime_n ← 3
    sit magnitudo rows ← runtime_n
    sit tf32[WIDTH] row ↤ [1.0, 2.0, 3.0, 4.0]
    console.print("§ § §"(MAX_ITEMS, rows, row[0]))
}
```

A `size` witness must be initialized immediately (`mut size`, `ref size`, and
deferred `let size` are not witnesses); a negative run-time value reports a
recoverable error.

## Convert-assign `↤`, await-assign `↢`, and copy-into `⇇` {#arrows}

Three other runtime arrows specialize assignment so you never repeat a type or
blur an in-place write:

- `↤` (**convert-assign**): converts the right-hand side into the destination's
  declared type. `via` policies and `⊥` fallbacks follow directly.
- `↢` (**await-assign**): awaits a `promise` (`promissum`) and binds its
  resolved value. It is a declaration initializer only (`sit`/`varia`), taking a
  single name or the name hole `?` (destructuring uses `← exspecta` / `← await`).
- `⇇` (**copy-into**): writes in place into existing writable tensor storage, or
  delivers one typed item to a `Sink<T>`. Inside a kernel, writing a `mut`
  tensor parameter uses `⇇` rather than `←`.

```faber locale-tabs
importa ex "norma:console"

functio computa() fiet → numerus {
    redde 21 * 2
}

incipit fiet {
    sit numerus parsed ↤ "42" ⊥ 0
    sit tensor<f32, [2, 2]> grid ↤ [1.0, 2.0, 3.0, 4.0]
    varia tensor<f32, [2, 2]> copy_grid ↤ [0.0, 0.0, 0.0, 0.0]
    copy_grid ⇇ grid
    sit numerus answer ↢ computa()
    sit numerus ? ↢ computa()
    console.print("§ § §"(parsed, copy_grid[[1, 1]], answer))
}
```

## Value kinds: `ref`, `copy`, and `own` {#value-kinds}

How unmarked `b ← a` and the access markers `de` (`ref`), `exemplum` (`copy`),
and `penes` (`own`) behave depends on three type kinds:

| Type kind | Types | Unmarked `b ← a` | `ref` / `copy` / `own` |
|---|---|---|---|
| **Scalars & register aggregates** | integers, floats, decimals, `bool`, `char`, `bits[W]`, `complex`, `vector`, `matrix` | Copies the whole value | Refused (`E0739`) |
| **Bounded buffers** | `list<T, [N]>`, `list<T, [lo … hi]>`, `string[N]`, `ascii[N]`, `queue<T, [N]>`, `stack<T, [N]>` | Refused from a named place (`E1666`); never aliases | `copy` deep-copies; `own` moves; `ref` borrows a read-only view that freezes the source until last use (`E1535` on write, `E1537` on move) |
| **Aliasing containers & classes** | unbounded `list`, `map`, `ledger`, `set`, `queue`, `stack`, `tensor`, `sparse`, `pages[N]`, `class` (`genus`) | Aliases the same backing storage | `copy` deep-copies; `own` moves; `ref` creates a re-pointable read-only name |

```faber locale-tabs
importa ex "norma:console"

incipit {
    sit lista<numerus, [4]> buf ← [1, 2, 3]
    sit lista<numerus, [4]> dup ← exemplum buf
    de lista<numerus, [4]> view ← buf
    console.print("§ §"(dup.longitudo(), view[0]))
    varia lista<numerus, [4]> moved ← penes buf
    moved.appende(4)
    console.print("§"(moved.longitudo()))
}
```

## Type holes `_`, name holes `?`, and shape/policy holes {#holes}

`_` and `?` occupy different slots and never substitute for each other:

- `_` is the **type inference hole**. Every binding writes its type slot — there
  is no short form, and `sit nomen ← "Marcus"` is `E0288`. Write `sit _ nomen ← "Marcus"` to infer one concrete type.
- `?` is the **name hole**. It occupies a positional name slot and binds nothing
  (no unused-variable warning, may repeat). Writing `_` in a name slot is
  `E0259` or `E0323`.
- `[_]` is the **capacity or shape hole** (`lista<numerus, [_]>`, `tf32[_]`,
  `textus[_]`).
- `via _` is the **policy inference hole** in generic policy slots (see
  [Generics](/cheatsheet/generics.html#via-policy)).

```faber locale-tabs
importa ex "norma:console"

incipit {
    sit _ nomen ← "Marcus"
    sit _ numeri ← [1, 2, 3]
    sit numerus ? ← 99
    sit tf32[_] vec ↤ [1.0, 2.0, 3.0]
    console.print("§ § §"(nomen, numeri.longitudo(), vec[2]))
}
```

The hole infers a static type; it does not make the binding dynamic. `nomen` is
`textus` (`string`) from this point on.

## Union types and optional values {#union-holes}

An inline `A ∪ B` in type position names its union members explicitly. A
standalone `∪` is a *union* hole: the compiler infers a finite set of member
types rather than one. `T ∪ nihil` (`T ∪ none`) is the optional shape — Faber
has no `T?` suffix.

```faber locale-tabs
importa ex "norma:console"

functio primum(lista<numerus> res) → numerus ∪ nihil {
    si res.longitudo() ≡ 0 ∴ nulla
    redde res[0]
}

incipit {
    sit numerus ∪ textus mixed ← 7
    sit lista<numerus ∪ textus> both ← [1, "two", 3]
    sit numerus ∪ nihil head ← primum([1, 2, 3])
    console.print("§ § §"(mixed, both.longitudo(), head vel 0))
}
```

Read a union out with [`discerne`](/cheatsheet/control-flow.html#discerne),
which forces every arm to be handled.

## Construction and destructuring {#destructuring}

Class values are built with named fields in braces, not positional arguments.
Use `←` (or `↤`) for runtime stores that apply the field's store policy; `=` in
a construction literal asserts a compile-time fact that must already fit the
field's width and range.

Fields and elements can be destructured three ways: brace `{ x, y }` object
destructuring, array `[a, ?]` destructuring (using `?` to discard slots), or
`ex p sit x, y` extraction:

```faber locale-tabs
importa ex "norma:console"

genus Punctum {
    sit numerus x
    sit numerus y
}

incipit {
    sit _ p ← Punctum { x ← 1, y ← 2 }
    sit { x, y } ← p
    sit [primus, ?] ← [10, 20]
    ex p sit x ut px
    console.print("§ § § §"(x, y, primus, px))
}
```

Related: [Types and widths](/cheatsheet/types.html) ·
[Control flow](/cheatsheet/control-flow.html)
