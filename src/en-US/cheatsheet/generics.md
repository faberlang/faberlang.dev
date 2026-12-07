+++
title = "Generics"
section = "cheatsheet"
order = 39
sources = []
+++

## Generic functions and parameter order {#functions}

Generic parameters follow the declaration name in `<>`, always ordered as:
**type parameters**, then **`magnitudo` (`size`) parameters**, then **`via`
policy parameters** (`<T, size N, via P>`). Call sites infer type and size
parameters from value arguments whenever unambiguous.

```faber locale-tabs
importa ex "norma:console"

functio identitas<T>(T datum) → T {
    redde datum
}

functio primum<T>(lista<T> res) → T ∪ nihil {
    si res.longitudo() ≡ 0 ∴ nulla
    redde res[0]
}

incipit {
    console.print("§ § §"(identitas("Marcus"), identitas(42), primum([1, 2, 3]) vel 0))
}
```

`T` is fixed per call site, not erased to a dynamic value.

## Size parameters and associated `const size` {#size-params}

`<magnitudo N>` (`<size N>`) parameterizes shapes and capacities statically. An
`implendum` (`interface`) can require an associated `fixum magnitudo N` (`const
size N`), which a `genus` (`class`) satisfies with an integer literal or one of
its own `size` parameters.

```faber locale-tabs
importa ex "norma:console"

implendum Mensurabilis {
    fixum magnitudo N
    functio capax() → numerus
}

genus Capsa<T, magnitudo K> implet Mensurabilis {
    fixum magnitudo N = K
    sit T datum

    functio capax() → numerus {
        redde ego.N
    }
}

incipit {
    sit _ c ← Capsa<numerus, magnitudo 4> { datum ← 10 }
    console.print("§ §"(c.datum, c.capax()))
}
```

## Policy parameters (`via P ∈ …`) and `via _` {#via-policy}

A `<via P ∈ …>` parameter accepts a compile-time policy word from an inline list
(`[ascendens, descendens]`) or a named `ordo` (`enum`), with an optional bare
default (`= ascendens`). Inside the generic body, `discerne P` (`match P`) and
`P ≡ a` fold at specialization time with zero runtime branching.

At call sites or in type annotations, pass `<via word>` explicitly or write the
policy inference hole `via _` to infer from context:

```faber locale-tabs
importa ex "norma:console"

functio elige_extrema<via P ∈ [ascendens, descendens] = ascendens>(numerus a, numerus b) → numerus {
    discerne P {
        casu ascendens { redde a ⊓ b }
        casu descendens { redde a ⊔ b }
    }
}

incipit {
    console.print("§ §"(elige_extrema(3, 9), elige_extrema<via descendens>(3, 9)))
}
```

## Constrained numeric and hardware parameters {#constrained}

Put a family marker before the parameter name to constrain it to concrete widths
of that family (with optional trailing defaults):

| Latin | English | Admitted witnesses |
|---|---|---|
| `<fractus F>` | `<float F>` | `f16`, `bf16`, `f32`, `f64`, parameterized `float[S, E, M]` |
| `<signatus I>` | `<signed I>` | `i8`..`i512`, `signed[2..=65535]` |
| `<insignatus U>` | `<unsigned U>` | `u8`..`u512`, `unsigned[1..=65535]` |
| `<bits B>` | `<bits B>` | `b8`..`b64`, `bits[1..=64]` |
| `<decimalis D>` | `<decimal D>` | `d64`, `decimal[W, S]` |
| `<verbum W>` | `<word W>` | word-aligned `words[N]` (`verba[N]`) |
| `<pagina P>` | `<page P>` | page-aligned `pages[N]` (`paginae[N]`) |

```faber locale-tabs
importa ex "norma:console"

functio serva_f<fractus F = f32>(F x) → F ∴ x
functio serva_i<signatus I>(I x) → I ∴ x
functio serva_u<insignatus U>(U x) → U ∴ x
functio serva_b<bits B>(B x) → B ∴ x
functio serva_d<decimalis D>(D x) → D ∴ x

incipit {
    sit b16 raw ← 0x0004
    console.print("§ § § § §"(serva_f(1.5 ↦ f32), serva_i(-3 ↦ i16), serva_u(7 ↦ u16), serva_b(raw), serva_d(1.25 ↦ d64)))
}
```

## Interfaces and `implet` / `∩` bounds {#interfaces}

`implendum` (`interface`) declares required methods and associated `fixum
magnitudo` (`const size`) rows. Bound a generic type parameter with `implet`
(`implements`), joining multiple interfaces with `∩`:

```faber locale-tabs
importa ex "norma:console"

implendum Nominabilis {
    functio titulus() → textus
}

implendum Mensura {
    functio pondus() → numerus
}

genus Res implet Nominabilis, Mensura {
    sit textus nomen
    sit numerus massa

    functio titulus() → textus ∴ ego.nomen
    functio pondus() → numerus ∴ ego.massa
}

functio describe<T implet Nominabilis ∩ Mensura>(T item) → textus {
    redde "§ (§)"(item.titulus(), item.pondus())
}

incipit {
    sit _ r ← Res { nomen ← "lapis", massa ← 5 }
    console.print(describe(r))
}
```

## Classes, methods, and `fixum` (`const`) fields {#genus}

`genus` (`class`) declares a class with type-first fields. Every field must name
its mode: `sit` (`let`, set once in construction), `varia` (`mut`, writable), or
`fixum` (`const`, type-level compile-time constant read as `ClassName.FIELD`).
A field missing its modifier is `E0295`, and a `de` (`ref`) field is `E0305`.

```faber locale-tabs
importa ex "norma:console"

genus Punctum {
    fixum numerus DIMENSIO = 2
    sit numerus x
    varia numerus y

    functio summa() → numerus {
        redde ego.x + ego.y
    }
}

incipit {
    varia _ p ← Punctum { x ← 1, y ← 2 }
    p.y ← 5
    console.print("§ §"(Punctum.DIMENSIO, p.summa()))
}
```

`ego` (`self`) is the method receiver.

Related: [Types and widths](/cheatsheet/types.html) ·
[Functions and flow](/language/functions.html)
