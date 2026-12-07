+++
title = "Errors and catching"
section = "cheatsheet"
order = 33
sources = []
+++

Faber does not throw exceptions the way most languages do. A recoverable failure
travels back through a **dedicated error channel**, declared in the signature
and separate from the return value. Unrecoverable faults use `mori` (`panic`).

## The error channel {#channel}

`→` declares what a function returns. `⇥` declares what it may fail with.

```faber locale-tabs
functio divide(numerus a, numerus b) → numerus ⇥ textus {
    si b ≡ 0 ergo iace "division by zero"
    redde a / b
}
```

Read it as: *returns an integer, or fails with a string*. The two channels are
independent — the success type is not widened, wrapped, or made optional to
accommodate failure. `iace` (`throw`) sends a value down the error channel.

Outside `incipit` (`main`), calling any `⇥` function without handling it — via
an inline `⊥` fallback, a local `cape` (`catch`), or an enclosing `⇥ E`
signature — is a compile error (`E1137`).

## Inline fallback `⊥` vs optional `vel` (`coalesce`) {#fallback}

`⊥` handles a failable call or conversion inline with a fallback value. Do not
confuse it with `vel` (`coalesce`), which handles an optional `T ∪ nihil`
(`T ∪ none`) value:

```faber locale-tabs
importa ex "norma:console"

functio divide(numerus a, numerus b) → numerus ⇥ textus {
    si b ≡ 0 ergo iace "division by zero"
    redde a / b
}

incipit {
    sit numerus safe ← divide(10, 0) ⊥ 0
    sit numerus ∪ nihil maybe ← nulla
    sit numerus present ← maybe vel 42
    console.print("§ §"(safe, present))
}
```

## Guards and `mori` (`panic`) {#guards}

`requirit` (`require`) and `reice` (`reject`) pair a condition with `iace`
(`throw`, recoverable error channel). For trailing inline guards, write
`iace "<msg>" si <cond>` (`throw "<msg>" if <cond>`) or `mori "<msg>" si <cond>`
(`panic "<msg>" if <cond>`, unrecoverable abort):

```faber locale-tabs
functio divide(numerus a, numerus b) → numerus ⇥ textus {
    requirit b ≢ 0 iace "division by zero"
    redde a / b
}

functio exige_positivum(numerus value) → numerus ⇥ textus {
    reice value ≺ 0 iace "negative value"
    redde value
}

functio bounded_step(numerus count) → numerus ⇥ textus {
    iace "zero step" si count ≡ 0
    mori "count must never be negative" si count ≺ 0
    redde count
}
```

Guarded `iace` needs a `⇥` channel; `mori` does not, because a panic aborts
rather than returning through the error channel.

## Catching {#cape}

`cape` (`catch`) binds whatever came down the error channel.

```faber locale-tabs
importa ex "norma:console"

functio divide(numerus a, numerus b) → numerus ⇥ textus {
    si b ≡ 0 ergo iace "division by zero"
    redde a / b
}

functio tutum(numerus a, numerus b) → textus {
    fac {
        redde "§"(divide(a, b))
    }
    cape err {
        redde "failed: §"(err)
    }
}

incipit {
    console.print(tutum(10, 2))
    console.print(tutum(10, 0))
}
```

`tutum` has no `⇥` in its signature, and that is the point: it handles the
failure, so it cannot itself fail. The error channel stops here.

## `cape` attaches to structured statements {#attachment}

`cape` is not tied to a special `try` keyword — it attaches directly to
structured statements such as `itera` (`for`) and `dum` (`while`) loops. `fac`
(`do`) is simply the bare block form when you have no other statement to hang a
handler on.

```faber locale-tabs
importa ex "norma:console"

incipit {
    sit lista<textus> raw ← ["1", "two", "3"]
    varia lista<numerus> parsed ← vacua
    itera ex raw sit item {
        sit numerus n ↤ item
        parsed.appende(n)
    }
    cape err {
        console.warn_line("§"(err))
    }
    console.print("§"(parsed.longitudo()))
}
```

And on a `dum` (`while`) loop:

```faber locale-tabs
importa ex "norma:console"

incipit {
    varia numerus i ← 0
    dum i ≺ 3 {
        i ← i + 1
        si i ≡ 2 ergo iace "halfway"
    }
    cape err {
        console.warn_line(err)
    }
}
```

## Propagating errors {#propagate}

A function that declares `⇥` and does not catch propagates automatically —
callers must handle it or declare their own error channel.

```faber locale-tabs
importa ex "norma:console"

functio parse(textus raw) → numerus ⇥ textus {
    si raw ≡ "" ergo iace "empty input"
    redde raw ↦ numerus ⊥ 0
}

functio duplum(textus raw) → numerus ⇥ textus {
    redde parse(raw) * 2
}

incipit {
    varia numerus result ← 0
    fac {
        result ← duplum("21")
    }
    cape err {
        console.warn_line(err)
    }
    console.print("§"(result))
}
```

`duplum` never mentions failure in its body. It declares `⇥ textus` and lets
`parse`'s failure travel through.

## Failable promises (`promissum<T ⇥ E>`) {#promises}

Calling an `fiet` (`async`) function that declares `⇥ E` yields
`promissum<T ⇥ E>` (`promise<T ⇥ E>`). Silently discarding a failable promise
(as a bare statement, via `?`, or leaving an owned binding unawaited) is a
compile error (`E1820`): await it, return it, or pass it on.

```faber locale-tabs
importa ex "norma:console"

functio load(numerus id) fiet → numerus ⇥ textus {
    requirit id ≻ 0 iace "invalid id"
    redde id * 10
}

incipit fiet {
    varia numerus loaded ← 0
    fac {
        sit promissum<numerus ⇥ textus> job ← load(4)
        sit numerus value ↢ job
        loaded ← value
    }
    cape err {
        console.warn_line(err)
    }
    console.print("§"(loaded))
}
```

## Execution regions and discipline blocks (`fac` / `do`) {#do-regions}

A `fac` (`do`) block accepts at most one runtime modifier and any combination of
discipline modifiers (each at most once, in any order):

- **Runtime modifiers:** `fac gregatim` (`do batch`) defers kernel fault
  delivery to block exit; `fac machina` (`do device`) also checks the body as a
  device-resident region; `fac idonea` (`do eligible`) marks placement
  eligibility while keeping regular fault timing.
- **Discipline modifiers:** `purus` (`pure`), `immutata` (`readonly`), and
  `generis` (`static`, allocation-free).

```faber locale-tabs
importa ex "norma:console"

incipit {
    fac gregatim {
        console.print("batched region")
    }
    cape err {
        console.warn_line("§"(err))
    }

    fac idonea purus {
        sit _ ? ← 1 + 2
    }
}
```

## Kernels and `⇥ textus` {#kernel-errors}

A host-free `nucleum` (`kernel`) may declare `⇥ textus` (`⇥ string`) and use
`iace` (`throw`). Any other error type on a kernel is rejected (`E0693`):

```faber locale=en
@ public
kernel checked_copy<size N>(tf32[N] src, mut tf32[N] dst) → void ⇥ string {
    if src[0] ≺ 0.0 then throw "negative input"
    dst ⇇ src
}
```

## Errors as an ordinary parameter {#errata}

A caught error is an ordinary value, so pass it to a helper function like any
other parameter:

```faber locale-tabs
importa ex "norma:console"

functio divide(numerus a, numerus b) → numerus ⇥ textus {
    si b ≡ 0 ergo iace "division by zero"
    redde a / b
}

functio format_err(textus context, textus err) → textus {
    redde "[§] §"(context, err)
}

incipit {
    varia numerus quotient ← 0
    fac {
        quotient ← divide(1, 0)
    }
    cape err {
        console.warn_line(format_err("divide", err))
    }
    console.print("§"(quotient))
}
```

Related: [Testing](/cheatsheet/testing.html) ·
[Conversions](/cheatsheet/conversions.html) for `⊥` on conversions ·
[Errors and testing](/language/errors.html) for the full treatment.
