+++
title = "Loops"
section = "cheatsheet"
order = 35
sources = []
+++

`itera` (`for`) iterates. The word after it names the traversal mode so every
loop states explicitly what it walks:

| Latin | English | Walks |
|---|---|---|
| `ex` | `from` | Values of a collection, tensor, or record/class fields |
| `de` | `ref` | Keys of a map, or indices of a list |
| `ab` | `range` | An explicit range (`0 ‥ 3`, `5 … 0`, `0 ‥ ∞`) |
| `ante` | `exclusive` | Ascending zero-start half-open count (`0` up to `n - 1`) |
| `usque` | `inclusive` | Ascending zero-start inclusive count (`0` through `n`) |
| `∞` | `∞` | Host unbounded counter (`0, 1, 2, …`; banned in kernels) |

Written binders open with `sit` (`let`) or `varia` (`mut`), may discard a slot
with the name hole `?` (`sit ?`), or may be omitted entirely (`itera ex xs { … }`)
to discard all values.

## Over values and keys {#values}

```faber locale-tabs
importa ex "norma:console"

incipit {
    sit lista<numerus> numeri ← [10, 20, 30]
    itera ex numeri sit n {
        console.print("§"(n))
    }

    sit tabula<textus, textus> persona ← { "nomen": "Marcus", "urbs": "Roma" }
    itera de persona sit clavis {
        console.print("§: §"(clavis, persona[clavis]))
    }

    itera ex numeri {
        console.print("tick")
    }
}
```

## Ranges, `ante`/`usque`, `∞`, and binder conversions {#ranges}

Two-bound ranges use single Unicode glyphs with spaces on both sides: `‥`
(half-open, excludes end) and `…` (inclusive, includes end). Explicit two-bound
ranges are bidirectional (`5 ‥ 0` yields `5, 4, 3, 2, 1`; `5 … 0` yields
`5, 4, 3, 2, 1, 0`). Zero-start `ante n` (`exclusive n`) and `usque n`
(`inclusive n`) ascend from `0` and run zero times for negative bounds. `per`
(`step`) sets a positive stride.

A loop binder can also carry a conversion tail (`sit j ↦ f32`): iteration still
steps in integers and converts each bound element:

```faber locale-tabs
importa ex "norma:console"

incipit {
    itera ab 0 ‥ 3 sit i {
        console.print("§"(i))
    }
    itera ab 5 … 3 sit down {
        console.print("§"(down))
    }
    itera ante 4 sit j ↦ f32 {
        console.print("§"(j))
    }
    itera usque 2 sit k {
        console.print("§"(k))
    }
    itera ∞ sit n {
        si n ≽ 3 ergo rumpe
        console.print("§"(n))
    }
    sit intervallum<numerus, 2> evens ← 0 … 10 per 2
    itera ab evens sit even {
        console.print("§"(even))
    }
}
```

A stored range can also fix its step in the type: `sit intervallum<numerus, 2>
evens ← 0 … 10 per 2` (`let range<int, 2> evens ← 0 … 10 step 2`), where
`evens.length()` is `6`.

## Lockstep (`cum` / `with`) and nested comma clauses {#lockstep}

Join lockstep sources — lists, ranges, or tensors — with `cum` (`with`) and
their binders the same way. `apud` (`at`) binds the shared coordinate. Mismatched
known lengths fail at check time (`E0924`); lockstep never silently truncates.

A comma opens the next nested loop inward, with its own mode word (`E0176` for a
bare comma without a mode). Nested comma clauses lower and run directly on
`clif-jit`:

```faber locale-tabs
importa ex "norma:console"

incipit {
    sit lista<textus> nomina ← ["Alia", "Brunus"]
    sit lista<numerus> aetates ← [34, 27]

    itera ex nomina cum aetates apud [i] sit nomen cum aetas {
        console.print("§: § (§)"(i, nomen, aetas))
    }

    itera ante 2, ante 2 sit row, col {
        console.print("§,§"(row, col))
    }
}
```

## Guards in `itera` heads (`dum`, `donec`, `si`) {#guards}

A single-clause or lockstep `itera` head accepts an optional termination guard
after its binder — `dum <cond>` (`while`, continues while true) or `donec
<cond>` (`until`, stops when true) — followed by an optional `si <cond>` (`if`,
skips non-matching elements like `perge` / `continue`):

```faber locale-tabs
importa ex "norma:console"

incipit {
    sit lista<numerus> xs ← [1, 2, 3, 4, 5, 6]

    itera ex xs sit n dum n ≺ 5 si n % 2 ≡ 1 {
        console.print("§"(n))
    }

    itera ex xs sit n donec n ≡ 4 {
        console.print("§"(n))
    }
}
```

## `dum`, `fac { } dum`, `rumpe`, and `perge` {#dum}

`dum` (`while`) checks before each turn; `fac { … } dum <cond>` (`do { … } while
<cond>`) runs the body at least once. `rumpe` (`break`) exits the loop; `perge`
(`continue`) skips to the next turn.

```faber locale-tabs
importa ex "norma:console"

incipit {
    varia numerus i ← 0
    dum i ≺ 3 {
        i ← i + 1
    }

    varia numerus j ← 0
    fac {
        j ← j + 1
    } dum j ≺ 2

    itera ex [1, 2, 3, 4, 5] sit n {
        si n ≡ 2 ergo perge
        si n ≻ 3 ergo rumpe
        console.print("§"(n + i + j))
    }
}
```

## Reductions (`reducta`, `∑ ∏ ∀ ∃`, `fer` / `siste`) and `scan via` {#reduce-scan}

Reductions fold any loop head without manual accumulators:

- **Operator reductions:** `reducta via summa|factum|maxima|minima|numeratio|omnia|quilibet|prima|argmaxima|argminima` (`reduce via sum|product|max|min|count|all|any|first|argmax|argmin`), with glyph shorthands `∑` (sum), `∏` (product), `∀` (all), and `∃` (any).
- **Carried-state reductions:** `reducta <head> fer <init> ut <carry> [sit …] { … }` (`reduce <head> carry <init> as <carry> …`) advances with `redde <next>` (`return <next>`) or exits early keeping the last accepted state with `siste` (`stop`).
- **Ordered prefix scans:** `scan via <op> [total inclusive|exclusive] ex <src> apud [i] filum lane sit <v> …`.

```faber locale-tabs
importa ex "norma:console"

incipit {
    sit numerus total ← reducta via summa ex 1 … 4
    sit numerus sym_sum ← ∑ ex 1 … 4
    sit numerus prod ← ∏ ex 1 … 4
    sit bivalens all_pos ← ∀ ex 1 … 4 sit x ∴ x ≻ 0
    sit bivalens has_even ← ∃ ex 1 … 4 sit x ∴ x % 2 ≡ 0

    sit lista<numerus> xs ← [1, 2, 3, 4]
    sit numerus capped ← reducta ex xs fer 0 ut acc sit v {
        si acc + v ≻ 6 ergo siste
        redde acc + v
    }
    console.print("§ § § § § §"(total, sym_sum, prod, all_pos, has_even, capped))
}
```

Inside a `kernel`, `scan via` computes an ordered prefix scan across lanes:

```faber locale=en
@ public
kernel prefix_sum<size N>(tf32[N] src, mut tf32[N] dst) → void {
    let tf32[N] scanned ← scan via sum total inclusive from src at [i] thread lane let v ∴ v
    dst ⇇ scanned
}
```

## Thread loops (`filum lane` and `filum group`) {#thread}

A loop marked `filum lane` (`thread lane`) runs its iterations as independent
lanes; `filum group` (`thread group`) runs a top-level single-source full-rank
group loop on `clif-jit`. Because lanes are independent, `perge` (`continue`)
skips the rest of the current lane, while `rumpe` (`break`) is `E0847`, a plain
`redde` (`return`) is `E1035`, and unproven lane independence is `E0884`.

`redde filum` (`return thread`) is the reserved lane-exit form (no value; from
any block depth of the lane body). Outside a thread loop it is `E1038`, with a
value it is `E1039`, and inside a nested closure or reduction body it is
`E1036`. Because lane-return lowering is still pending, even a correctly placed
`return thread` currently fails `faber check` with `E1037`:

```faber locale=en outcome=rejects
kernel lane_exit(tensor<f32, [4]> values) → void {
    for from values at [i] thread lane let value {
        return thread
    }
}
```

```faber locale=en outcome=rejects
fn run() → void {
    return thread
}

main {
    run()
}
```

Related: [Control flow](/cheatsheet/control-flow.html) ·
[Types and widths](/cheatsheet/types.html) ·
[Errors and catching](/cheatsheet/errors.html#attachment)
