+++
title = "Control flow"
section = "cheatsheet"
order = 34
sources = []
+++

## Branching {#branching}

`si` / `sin` / `secus` (`if` / `elif` / `else`). Conditions take no parentheses.

```faber locale-tabs
importa ex "norma:console"

incipit {
    sit numerus n ← 2

    si n ≡ 1 {
        console.print("one")
    } sin n ≡ 2 {
        console.print("two")
    } secus {
        console.print("many")
    }
}
```

## Single-statement `ergo` and valued-return `∴` {#ergo}

`ergo` (`then`) takes a single statement instead of a block. `∴` is the
valued-return joint: `si c ∴ expr` means *if `c`, return `expr`*, and a named
function or closure can end directly in `∴ expr`.

```faber locale-tabs
importa ex "norma:console"

functio absolute(numerus n) → numerus {
    si n ≺ 0 ∴ 0 - n
    redde n
}

functio duplica(numerus n) → numerus ∴ n * 2

incipit {
    console.print("§ §"(absolute(-5), duplica(21)))
}
```

## Value conditional `when` / `✓ ✗` {#conditional}

`when cond then when_true else when_false` and `cond ✓ when_true ✗ when_false`
are value conditionals (ASCII `?:` is not valid). `when` is contextual: it
remains available as a name or call when it does not form a conditional.

```faber locale-tabs
importa ex "norma:console"

incipit {
    sit numerus n ← -4
    sit textus signum ← n ≺ 0 ✓ "negative" ✗ "non-negative"
    console.print(signum)
}
```

## Guard blocks {#custodi}

`custodi` (`guard`) groups early-exit precondition checks before a function's
main body.

```faber locale-tabs
importa ex "norma:console"

functio gradus(numerus score) → textus {
    custodi {
        si score ≺ 0 ∴ "invalid"
        si score ≻ 100 ∴ "invalid"
    }
    redde score ≽ 60 ✓ "pass" ✗ "fail"
}

incipit {
    console.print("§ §"(gradus(-1), gradus(85)))
}
```

## Selecting over open values {#elige}

`elige` (`switch`) picks an arm by value for open types such as integers or
strings. A single `casu` arm can match several comma-separated values; `ceterum`
(`default`) is the fallback.

```faber locale-tabs
importa ex "norma:console"

incipit {
    sit numerus n ← 2

    elige n {
        casu 1, 2 { console.print("small") }
        casu 3 { console.print("three") }
        ceterum { console.print("many") }
    }
}
```

## Exhaustive matching {#discerne}

`discerne` (`match`) matches closed sets only: inline unions, `ordo` (`enum`)
types, tagged `discretio` (`union`) payloads, and compile-time `via` policy
parameters. It supports OR arms (`aut` / `or`), multi-subject matching with
`cum` (`with`), `casu _` (`case _`), `casu ratio ut r` (`case record as r`) for
record union members, and `ceterum` (`default`).

```faber locale-tabs
importa ex "norma:console"

ordo Color { Ruber, Viridis, Caeruleus }

discretio Forma {
    Circulus {
        f64 radius
    },
    Rectangulum {
        f64 latus
        f64 altum
    }
}

functio area(Forma f) → f64 {
    discerne f {
        casu Circulus sit radius { redde π * radius * radius }
        casu Rectangulum sit latus, altum { redde latus * altum }
    }
}

functio mixtura(Color a, Color b) → textus {
    discerne a cum b {
        casu Ruber cum Ruber { redde "warm" }
        casu Viridis aut Caeruleus cum _ { redde "cool" }
        ceterum { redde "mixed" }
    }
}

functio lege(ratio<x: numerus> ∪ textus v) → textus {
    discerne v {
        casu ratio ut r { redde "§"(r.x) }
        casu _ { redde "text" }
    }
}

incipit {
    sit ratio<x: numerus> rec ← { x ← 7 }
    console.print("§"(area(finge Circulus { radius ← 2.0 })))
    console.print(mixtura(Color.Viridis, Color.Ruber))
    console.print(lege(rec))
}
```

The difference from `elige` is intent: `elige` chooses among values of an open
type; `discerne` checks every member of a closed set exhaustively.

## Closures: capture-free by default, `captura`, and `generis` {#closures}

Closures and function types are **capture-free by default**: a plain
`(numerus) → numerus` cannot capture outer bindings. Mark a capturing closure or
function type with `captura` (`capture`), and mark an allocation-free function
or closure with `generis` (`static`).

```faber locale-tabs
importa ex "norma:console"

functio applica((numerus) captura → numerus f, numerus v) → numerus {
    redde f(v)
}

functio inc(numerus x) generis → numerus ∴ x + 1

incipit {
    sit numerus offset ← 10
    sit (numerus) → numerus pure_add ← (numerus x) → numerus ∴ x + 2
    sit (numerus) captura → numerus add_offset ← (numerus x) captura → numerus ∴ x + offset
    console.print("§ § §"(inc(1), pure_add(3), applica(add_offset, 5)))
}
```

## Returning and awaiting {#redde}

`redde` (`return`) exits a function with a value; a function with no `→` (or
`→ vacuum` / `→ void`) needs no `redde`. Inside `fiet` (`async`) functions and
`fiet fiunt` (`async generator`) bodies, `redde exspecta` (`return await`)
awaits a promise and returns its resolved value, and `cede exspecta` (`yield
await`) awaits and yields it.

```faber locale-tabs
importa ex "norma:console"

functio base() fiet → numerus {
    redde 21
}

functio forwarded() fiet → numerus {
    redde exspecta base()
}

functio stream_one() fiet fiunt → numerus {
    cede exspecta base()
}

incipit fiet {
    sit numerus v ↢ forwarded()
    sit _ ? ← stream_one()
    console.print("§"(v))
}
```

To exit by the *error* channel instead, see
[Errors and catching](/cheatsheet/errors.html).

Related: [Loops](/cheatsheet/loops.html) ·
[Functions and flow](/language/functions.html)
