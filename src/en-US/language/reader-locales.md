+++
title = "Reader locales"
section = "locales"
order = 6
translate_spans = false
sources = [
  "radix/locale/ (13 installed reader packs)",
]
+++

Reader locale is a property of the compiler, not a translation of this site.
English is the one maintained prose language; a reader locale changes the
**code surface** — the keywords, type names, intrinsic method names, and
diagnostic text the compiler reads and writes. The retired `/{locale}/` URL
trees redirect here and to the English pages. This page is the hub of that
feature; the pages below carry the reference data.

| Page | What it holds |
|---|---|
| [Keyword reference](/language/locales/keywords.html) | index of the per-language mapping pages, plus the pack legend |
| [Locale examples](/language/locales/examples.html) | one program shown across all thirteen surfaces |
| [Diagnostics by locale](/language/locales/diagnostics.html) | one compiler failure printed in each language |
| [Latin](/language/locales/la.html) · [العربية](/language/locales/ar.html) · [Deutsch](/language/locales/de.html) · [Español](/language/locales/es.html) · [Français](/language/locales/fr.html) · [हिन्दी](/language/locales/hi.html) · [Português](/language/locales/pt-BR.html) · [Русский](/language/locales/ru.html) · [ไทย](/language/locales/th-TH.html) · [Tiếng Việt](/language/locales/vi.html) · [简体中文](/language/locales/zh-Hans.html) · [繁體中文](/language/locales/zh-Hant.html) | per-language mapping (English \| Latin \| language), native name, and script notes |

The reference tables are generated directly from the thirteen reader packs.

## Reader locale

Reader locale is Faber's system for rendering source code, compiler diagnostics,
and language keywords in the reader's human language — without forking the
semantics. A Thai programmer can read and write Faber source with Thai keywords,
receive compiler errors in Thai, and collaborate through the same HIR as an
English, Latin, German, or Chinese user. The mechanism that localises code from
English to Thai is the same mechanism that emits code to Rust: `HIR → surface`
— neither is privileged.

### Problem {#problem}

Large language models have localised the **conversation** around programming —
a Thai computer scientist can ask an LLM for help in Thai — but not the durable
**artifact**. The generated code, APIs, compiler errors, and documentation
remain English-shaped. English proficiency becomes a gate to computer science,
not merely to conversation.

Reader locale is the design response: the language a human uses to *understand*
Faber — source, diagnostics, and embedded standard-library member spellings —
without English as a prerequisite. It is not application internationalisation.
It is reader dialect support: complete, sealed packs over a single semantic core
that does not fork.

> **Product thesis:** English should not be the required review language for
> software intent. LLMs have localised the conversation around programming;
> reader locale localises the durable artifact.

### How it works {#how}

A reader-locale pack is a `pack.toml` file (`schema_version = 2`) containing
six tables:

- `[pack]` — metadata (locale identifier, display name, script, direction)
- `[keywords]` — maps canonical Latin keyword identities to the pack's spellings
- `[types]` — maps primitive and built-in type identities to the pack's spellings
- `[intrinsics]` — maps built-in method and intrinsic identities to the pack's spellings
- `[diagnostics.*]` — maps flat `[EWI]nnnn` diagnostic codes to localised message and help templates
- `[llm]` — system prompt guidance and exemplars for LLM code generation

**Sealed surfaces, no fallback:** `en` is the product default for untagged
files, packages, stdin, and `fsh` / `faber shell`. Every surface is **sealed**
against every other: the parser accepts *only* the active pack's spellings for
keywords, types, values, and translated members. There is no Latin fallback on
parse — writing a Latin type like `textus` in an `en` file reports `E0438` and
names the active pack's spelling (`string`). A Latin file must explicitly declare
`locale = "la"` in its frontmatter or manifest (or pass `--locale la`).

Select a locale per file, in `faber.toml`, or at the command line:

```toml
# At the top of a .fab file
+++ toml
locale = "th-TH"
+++ faber
```

```toml
# faber.toml
[locale]
locale = "zh-Hans"
```

```bash
faber check --locale th-TH program.fab
faber convert program.fab --to de --stdout
fsh -l la -c 'adfirma 2 + 2 ≡ 4'
```

The message language for diagnostics is independent of the code locale and is
selected with `--diagnostics-locale <locale>` (default `en`).

#### What localises and what does not {#what-localises}

| Layer | In the HIR? | Behaviour |
|---|---|---|
| Keywords, types, intrinsics, paired phrases | Yes | Lossless across all thirteen surfaces |
| Glyphs `← ↤ ↢ ⇇ → ⇥ ∴ ≡ ∪ ‥ …` | Yes (invariant) | Identical in every rendering |
| Type-first structure | Yes | Identical in every rendering |
| Numerals | — | ASCII digits (`0–9`) only in all locales |
| Comments | No | Preserved as written |
| Identifier names | No | Preserved byte-for-byte |
| Module paths (`"norma:console"`, `"norma:fs"`) | Yes | English module paths in every locale |
| Embedded Norma member packs | Yes | Shipped inside `faber` for translated stdlib members |

The critical architectural guarantee: any locale surface can convert to any
other at any time. A localised Faber file is never a trap because it is never
the only form the code can take. `faber convert --from en --to th-TH` or
`faber convert --to la` translates the entire file losslessly while preserving
its semantics.

### Shipped packs {#locales}

Thirteen reader-locale packs ship embedded in Faber 1.32.0:

| Code | Language | Script | Notes |
|---|---|---|---|
| `en` | English | Latin | **Product default** for untagged files and packages |
| `la` | Latina (Latin) | Latin | **Identity pack** (canonical pack keys) |
| `ar` | العربية | Arabic | Right-to-left script; terminal FSI/PDI bidi isolation |
| `de` | Deutsch | Latin | European Latin-script surface |
| `es` | Español | Latin | European Latin-script surface |
| `fr` | Français | Latin | European Latin-script surface |
| `hi` | हिन्दी | Devanagari | Matra/virama clusters; ASCII digits enforced |
| `pt-BR` | Português | Latin | Brazilian Portuguese surface |
| `ru` | Русский | Cyrillic | Cyrillic script surface |
| `th-TH` | ภาษาไทย | Thai | Spaceless script — tokeniser stress test |
| `vi` | Tiếng Việt | Latin | Heavy diacritics on Latin script; NFKC stress test |
| `zh-Hans` | 简体中文 | Simplified Chinese | CJK paired keywords; NFKC width collapse |
| `zh-Hant` | 繁體中文 | Traditional Chinese | Standalone pack (no `inherits` dependency on `zh-Hans`) |

### Localised source examples {#examples}

Every block below is the exact output of `faber convert --from en --to <locale>`
in Faber 1.32.0 and passes `faber check` cleanly on its own surface.

**English** `en` — *product default*

```faber locale=en
import from "norma:console"

fn greet(string name) → string {
    let string msg ← "Hello, §!"(name)
    return msg
}

main {
    let string m ← greet("world")
    console.print(m)
}
```

**Latin** `la` — *identity pack*

```faber locale=la
importa ex "norma:console"

functio greet(textus name) → textus {
    sit textus msg ← "Hello, §!"(name)
    redde msg
}

incipit {
    sit textus m ← greet("world")
    console.print(m)
}
```

**العربية** `ar`

```faber locale=ar
استورد من "norma:console"

دالة greet(نص name) → نص {
    ليكن نص msg ← "Hello, §!"(name)
    أعد msg
}

بداية {
    ليكن نص m ← greet("world")
    console.print(m)
}
```

**Deutsch** `de`

```faber locale=de
importiere aus "norma:console"

funktion greet(text name) → text {
    sei text msg ← "Hello, §!"(name)
    rückgabe msg
}

start {
    sei text m ← greet("world")
    console.print(m)
}
```

**Español** `es`

```faber locale=es
importar desde "norma:console"

función greet(texto name) → texto {
    sea texto msg ← "Hello, §!"(name)
    devolver msg
}

inicio {
    sea texto m ← greet("world")
    console.print(m)
}
```

**Français** `fr`

```faber locale=fr
importer de "norma:console"

fonction greet(chaîne name) → chaîne {
    soit chaîne msg ← "Hello, §!"(name)
    retourner msg
}

principal {
    soit chaîne m ← greet("world")
    console.print(m)
}
```

**हिन्दी** `hi`

```faber locale=hi
आयात सेवन "norma:console"

फलन greet(पाठ name) → पाठ {
    बैठा पाठ msg ← "Hello, §!"(name)
    लौटाओ msg
}

आरंभ {
    बैठा पाठ m ← greet("world")
    console.print(m)
}
```

**Português (Brasil)** `pt-BR`

```faber locale=pt-BR
importe de "norma:console"

função greet(texto name) → texto {
    seja texto msg ← "Hello, §!"(name)
    retorne msg
}

principal {
    seja texto m ← greet("world")
    console.print(m)
}
```

**Русский** `ru`

```faber locale=ru
импорт из "norma:console"

функция greet(текст name) → текст {
    пусть текст msg ← "Hello, §!"(name)
    верни msg
}

начало {
    пусть текст m ← greet("world")
    console.print(m)
}
```

**ภาษาไทย** `th-TH`

```faber locale=th-TH
นำเข้า ออก "norma:console"

ฟังก์ชัน greet(ข้อความ name) → ข้อความ {
    กำหนด ข้อความ msg ← "Hello, §!"(name)
    คืน msg
}

เริ่ม {
    กำหนด ข้อความ m ← greet("world")
    console.print(m)
}
```

**Tiếng Việt** `vi`

```faber locale=vi
nhập từ "norma:console"

hàm greet(văn_bản name) → văn_bản {
    đặt văn_bản msg ← "Hello, §!"(name)
    trả msg
}

bắt_đầu {
    đặt văn_bản m ← greet("world")
    console.print(m)
}
```

**简体中文** `zh-Hans`

```faber locale=zh-Hans
导入 取自 "norma:console"

函数 greet(文本 name) → 文本 {
    设 文本 msg ← "Hello, §!"(name)
    返回 msg
}

入口 {
    设 文本 m ← greet("world")
    console.print(m)
}
```

**繁體中文** `zh-Hant`

```faber locale=zh-Hant
匯入 取自 "norma:console"

函式 greet(文字 name) → 文字 {
    設為 文字 msg ← "Hello, §!"(name)
    傳回 msg
}

入口 {
    設為 文字 m ← greet("world")
    console.print(m)
}
```

> The glyphs (`← →`), structural positions, module path (`"norma:console"`),
> and user identifiers (`greet`, `name`, `msg`, `m`) are **identical** across
> all thirteen renderings above. Only the keywords and built-in type names
> change. The compiler produces the exact same HIR from every one.

### Localised diagnostics {#diagnostics}

Diagnostics are **structured facts before prose**. Every diagnostic carries a
stable flat code (`E####` errors, `W####` warnings, `I####` placement info) and
named arguments; the pack supplies the rendered message and help template text.
Inspect any code with `faber explain <CODE>` or choose a message language
independently of source locale with `faber check --diagnostics-locale <locale>`.

Terminal diagnostic output wraps source excerpts in Unicode **First Strong
Isolate / Pop Directional Isolate** marks (`U+2068` FSI … `U+2069` PDI) so
right-to-left Arabic code and mixed-script identifiers stay visually isolated in
standard terminal emulators without HTML markup.

### Status {#status}

| Layer | Status |
|---|---|
| `pack.toml` schema v2, sealed lexing, type & intrinsic resolution, manifest/CLI/`fsh -l` selection | **Shipped** |
| Thirteen standalone reader packs (`en` default, `la`, `ar`, `de`, `es`, `fr`, `hi`, `pt-BR`, `ru`, `th-TH`, `vi`, `zh-Hans`, `zh-Hant`) | **Shipped** |
| Flat `[EWI]nnnn` diagnostics, `faber explain`, Unicode FSI/PDI terminal bidi isolation | **Shipped** |
| Locale-preserving formatting (`faber format`) and lossless conversion (`faber convert --to <locale>`) | **Shipped** |
| Embedded Norma locale packs | **Shipped** |
| Full diagnostic template coverage across every newer European pack | In progress |
