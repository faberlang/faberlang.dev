+++
title = "Sealed reader locales"
section = "language"
order = 13
translate_spans = false
sources = [
  "radix/locale/",
]
+++

Large models have localised the *conversation* around programming. A Thai
computer scientist can ask for help in Thai. The durable artifact — the source,
the compiler errors, the standard library — stayed English-shaped, so English
proficiency became a gate to computer science rather than to conversation.

A reader locale is Faber's answer: the compiler renders keywords, primitive
type names, intrinsic methods, and diagnostics in the reader's language without
forking the semantics. A Thai file, an English file, and a Latin file lower to
exactly the same HIR. The mechanism that renders Faber to Thai is the same one
that renders it to Rust — `HIR → surface` — and neither is privileged.

## One file, one locale {#sealed}

A source file is lexed under **exactly one** reader pack (`en` is the product
default for untagged files and packages; a Latin file declares `locale = "la"`).
Keywords and types from another pack are not accepted as fallbacks — they are
rejected so a file can never silently mix vocabularies. Sealing is what makes a
locale surface reliable: inside a Thai file every keyword is Thai, and inside an
English file every keyword is English.

```faber locale=la outcome=rejects
functio duplica(numerus n) → numerus {
    return n * 2
}
```

`return` is the English spelling of the Latin keyword `redde`; under the Latin
pack it is just an unknown word, and the file is rejected. The fix is to commit
to one surface for the file.

## The glyphs never move {#glyphs}

Only words are localised. The glyphs (`←`, `↤`, `↢`, `⇇`, `→`, `⇥`, `≡`, `∪`,
`↦`, `‥`, `…`) and the type-first order are identical in every rendering, and
user identifiers are preserved byte-for-byte. Module paths (`"norma:console"`,
`"norma:fs"`) stay English across every locale, and numeric literals use ASCII
digits everywhere. A reader who knows Faber in one locale can scan it in any
locale because the structure never moves.

## It is never a one-way door {#lossless}

Any surface can convert to any other at any time. `faber convert --to la` or
`faber convert --to th-TH` translates a file losslessly and stamps the target
`locale` in its frontmatter, so a localised file is never a trap.

## What it looks like {#shape}

The same program in English and converted to Thai with `faber 1.32.0`:

```faber locale=en
import from "norma:console"

fn salve(string name) → string {
    let string msg ← "Salve, §!"(name)
    return msg
}

main {
    console.print(salve("munde"))
}
```

```console
$ faber convert --from en --to th-TH --stdout salve.fab
+++ toml
locale = "th-TH"

+++ faber
นำเข้า ออก "norma:console"

ฟังก์ชัน salve(ข้อความ name) → ข้อความ {
    กำหนด ข้อความ msg ← "Salve, §!"(name)
    คืน msg
}

เริ่ม {
    console.print(salve("munde"))
}
```

The keywords and built-in type names changed (`let` → `กำหนด`, `fn` → `ฟังก์ชัน`,
`string` → `ข้อความ`, `main` → `เริ่ม`); the glyphs, type-first order, module
path, and identifier `salve` did not. The program still runs identically:

```text
$ faber run
Salve, munde!
```

Thirteen packs ship embedded in Faber 1.32.0: `en` (product default), `la`
(canonical pack keys), `ar`, `de`, `es`, `fr`, `hi`, `pt-BR`, `ru`, `th-TH`,
`vi`, `zh-Hans`, and `zh-Hant`. Diagnostics carry flat `[EWI]nnnn` codes and
named arguments so messages render cleanly in any diagnostic locale, with
Unicode FSI/PDI bidi isolation in terminal output. The full tables are in
[Reader locales](/language/reader-locales.html).
