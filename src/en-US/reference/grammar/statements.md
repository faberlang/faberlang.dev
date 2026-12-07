+++
title = "Statements & control flow"
section = "grammar-statements"
order = 6
translate_spans = false  # rule names are the Latin identity, not a spelling
sources = [
  "radix/grammar/EBNF.md",
  "radix/grammar/sources/grammar.jsonl",
  "radix/locale/en/pack.toml",
]
+++

A statement is a step the program takes. This family is how control
moves: `if` / `elif` / `else` choose a branch, `while` repeats while a
condition holds, `for` walks a collection or a range, `switch` selects an
arm by value, and `match` exhausts a closed set (unions, enums, variants).

`then` lets a branch be a single statement instead of a block, and `∴ expr`
is shorthand for `then return expr`. `guard` groups checks at the top of
a function. `return` leaves a function; `break` and `continue` leave or
skip a loop; `stop` exits a carried reduction; `pass` is the explicit empty
body. `assert` and `panic` are diagnostics. `require` and `reject` are
one-line throws; they need an error channel, which lives on the
[error channel](errors.html) page.

```faber locale=en
import from "norma:console"

main {
    let i32 score ← 85
    if score ≽ 90 {
        console.print("A")
    }
    elif score ≽ 80 {
        console.print("B")
    }
    else {
        console.print("C")
    }
    let list<i32> nums ← [1, 2, 3]
    for from nums let item {
        console.print("§"(item))
    }
    mut i32 n ← 0
    while n ≺ 2 {
        n ← n + 1
    }
    console.print("§"(n))
}
```

`switch` picks the first matching value. `default` is the fallback:

```faber locale=en
import from "norma:console"

fn describe(i32 value) → string {
    switch value {
        case 1 { return "one" }
        case 2 { return "two" }
        default { return "many" }
    }
}

main {
    console.print(describe(2))
}
```

Return to the [grammar overview](/en-US/reference/grammar.html).

## Terms {#terms}

These are the words you write in this part of the language. Each links to its
page. The second column names the grammar rule the word belongs to.

| Term | Grammar rule |
|---|---|
| [`if`](/en-US/corpus/if.html) | `si_stmt` |
| [`elif`](/en-US/corpus/elif.html) | `si_tail` |
| [`else`](/en-US/corpus/else.html) | `secus_clause` |
| [`while`](/en-US/corpus/while.html) | `dum_stmt` |
| [`ref`](/en-US/corpus/ref.html), [`until`](/en-US/corpus/until.html), [`while`](/en-US/corpus/while.html), [`for`](/en-US/corpus/for.html), [`if`](/en-US/corpus/if.html), [`let`](/en-US/corpus/let.html), [`mut`](/en-US/corpus/mut.html) | `itera_stmt` |
| [`range`](/en-US/corpus/range.html), `with`, [`from`](/en-US/corpus/from.html) | `itera_clause` |
| `with` | `itera_binding` |
| [`at`](/en-US/corpus/at.html) | `apud_clause` |
| [`switch`](/en-US/corpus/switch.html) | `elige_stmt` |
| [`case`](/en-US/corpus/case.html) | `casu_elige_clause` |
| [`default`](/en-US/corpus/default.html) | `ceterum_clause` |
| [`match`](/en-US/corpus/match.html), [`all`](/en-US/corpus/all.html) | `discerne_stmt` |
| `with` | `discriminants` |
| [`case`](/en-US/corpus/case.html) | `casu_variant_clause` |
| [`guard`](/en-US/corpus/guard.html) | `custodi_stmt` |
| [`if`](/en-US/corpus/if.html) | `si_guard_clause` |
| [`from`](/en-US/corpus/from.html), [`let`](/en-US/corpus/let.html), [`mut`](/en-US/corpus/mut.html) | `ex_stmt` |
| [`as`](/en-US/corpus/as.html) | `extract_field` |
| [`rest`](/en-US/corpus/rest.html) | `ceteri_field` |
| [`await`](/en-US/corpus/await.html), `thread`, [`return`](/en-US/corpus/return.html) | `redde_stmt` |
| [`await`](/en-US/corpus/await.html) | `exspecta_stmt` |
| [`yield`](/en-US/corpus/yield.html), [`await`](/en-US/corpus/await.html) | `cede_stmt` |
| [`break`](/en-US/corpus/break.html) | `rumpe_stmt` |
| [`continue`](/en-US/corpus/continue.html) | `perge_stmt` |
| [`pass`](/en-US/corpus/pass.html) | `tacet_stmt` |
| `stop` | `siste_stmt` |
| [`assert`](/en-US/corpus/assert.html), [`panic`](/en-US/corpus/panic.html) | `adfirma_stmt` |
| [`throw`](/en-US/corpus/throw.html), [`require`](/en-US/corpus/require.html) | `requirit_stmt` |
| [`throw`](/en-US/corpus/throw.html), [`reject`](/en-US/corpus/reject.html) | `reice_stmt` |
| [`warn`](/en-US/corpus/warn.html), [`print`](/en-US/corpus/print.html), [`write`](/en-US/corpus/write.html), [`debug`](/en-US/corpus/debug.html) | `nota_stmt` |
| [`while`](/en-US/corpus/while.html), [`do`](/en-US/corpus/do.html) | `fac_stmt` |
| [`static`](/en-US/corpus/static.html), `batch`, [`eligible`](/en-US/corpus/eligible.html), [`readonly`](/en-US/corpus/readonly.html), [`device`](/en-US/corpus/device.html), [`all`](/en-US/corpus/all.html), [`pure`](/en-US/corpus/pure.html) | `fac_modifier` |
## Formal grammar {#formal-grammar}

The rules for this part of the language are the parser's own definition of it.
They are written for models and tools, so this page does not repeat them; the
full list is at [every production](/agents/grammar/productions.md).
