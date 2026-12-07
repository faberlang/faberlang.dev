+++
title = "Imports"
section = "cheatsheet"
order = 38
sources = []
+++

Imports bind a module namespace or selected items from another source. Imports
are private to the current module by default; add `publica` (`public`) to
re-export them. The retired bare-name import (`import from "norma:text" text`)
emits `W0059` — always use `sit` (`let`) for aliases and selective lists, or
omit the binding clause to use the module's default name.

## From the standard library (`norma:*`) {#stdlib}

Norma modules are always named with their English source names (`norma:console`,
`norma:text`, `norma:fs`, `norma:json`, `norma:process`, `norma:time`, …) in
every reader locale. Legacy Latin or `hal` module paths are refused (`E1739`).
Run `faber doc norma` to list all embedded modules, and `faber doc norma:<name>`
for a module's signatures.

```faber locale=en
import from "norma:console"

main {
    console.print("ready")
}
```

## Renaming a module namespace (`let <alias>`) {#aliasing}

Add `let <alias>` (`sit <alias>`) to bind the module under a shorter or
non-colliding namespace name:

```faber locale=en
import from "norma:console"
import from "norma:text" let t

main {
    console.print(t.reverse("faber"))
}
```

## Importing specific items (`let { … }`) {#items}

To import individual items directly into scope — rather than the module
namespace — list them inside `let { … }` (`sit { … }`), optionally renaming with
`as` (`ut`):

```faber locale=en
import from "norma:console"
import from "norma:text" let { reverse, join as join_text }

main {
    console.print(reverse("faber"))
    console.print(join_text(["a", "b", "c"], "-"))
}
```

## From a local file {#local}

A relative path imports a sibling module without the `.fab` extension:

```faber locale-tabs
importa ex "norma:console"
importa ex "./auxilium" sit { saluta ut greet }

incipit {
    console.print("ready")
}
```

## Re-exporting (`public` / `publica`) {#publica}

`public` (`publica`) imports *and* re-exports so consumers of your module see
the binding too. Imports without it remain private.

```faber locale=en
import from "norma:console"
import from "norma:text" public let { reverse }

main {
    console.print(reverse("public"))
}
```

Use `public` only when you deliberately intend to widen your module's surface.

## The braced record form {#braced}

An import can also be written as a record. Field names are sealed to the file's
reader locale: English uses `from`, `visibility`, `name`, `as`, and `all`; Latin
uses `ex`, `visibilitas`, `nomen`, `ut`, and `omnia`. Use `all = <alias>`
(`omnia = <alias>`) to bind the whole module namespace under `<alias>`.

```faber locale=en
import from "norma:console"
import { from = "norma:text", visibility = public, all = t }

main {
    console.print(t.reverse("record form"))
}
```

A field word from another locale is refused by name (`E0450`): for example,
`import { ex = "norma:text" }` in an English file.

## From the target language {#target-bound}

A target word before the specifier imports a module of the target language
verbatim. The program then belongs to that target: building for another target,
`faber run` without that target, or a target-less `faber check` refuses it with
`E1438`.

```faber locale=en target=python
import python "math" let m

main {
    let f64 root ← m.sqrt(2.0)
    let _ ? ← root
}
```

A foreign value flows into a scalar cell directly; storing it into a structural
type such as `list<string>` requires an explicit conversion (`↤` or `↦`), or it
is rejected with `E0897`:

```faber locale=en target=ts
import from "norma:console"
import ts "node:fs" let fs

main {
    let list<string> entries ↤ fs.readdirSync(".")
    console.print("§"(entries.length()))
}
```

## At a glance {#summary}

| English | Latin | Effect |
|---|---|---|
| `import from "norma:console"` | `importa ex "norma:console"` | Default module namespace (`console`) |
| `import from "norma:text" let t` | `importa ex "norma:text" sit t` | Module namespace bound as `t` |
| `import from "norma:text" let { reverse, join as join_text }` | `importa ex "norma:text" sit { retorta, nexa ut iunge_textum }` | Selected items with optional alias |
| `import from "norma:text" public let { reverse }` | `importa ex "norma:text" publica sit { retorta }` | Imported and re-exported |
| `import { from = "norma:text", all = t }` | `importa { ex = "norma:text", omnia = t }` | Braced record form with namespace alias |
| `import ts "node:fs" let fs` | `importa ts "node:fs" sit fs` | Target-language module (`ts` builds only) |

Related: [A program is a package](/language/behavior/packages.html) ·
[Commands](/cheatsheet/commands.html)
