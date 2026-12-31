---
name: "language"
description: "Write Faber in the English reader spelling using the embedded CLI skills and agent canon."
---

# Faber language shape

## Use this skill when

- writing or reviewing `.fab` source
- translating an idea from another language into Faber
- explaining a diagnostic

## Authority

Start with the embedded skills shipped inside the `faber` binary:

```bash
faber skill list
faber skill read faber
faber skill read faber-types
faber skill read faber-collections
faber skill read faber-packages
faber skill read faber-errors
faber skill read faber-norma
faber skill read faber-kernels
```

Use `faber doc norma` (`faber doc norma:<module>`) for live standard-library
APIs, `faber explain <term|type|glyph|code>` for syntax and diagnostics, and
`faber corpus search <words>` for examples (including expected failures when
requested). Check an example with the installed compiler before relying on it.

On the web, fetch https://faberlang.org/agents/index.md and follow only the
links that page names. Those pages are the writing guide. The programs there
are English.

Meaning lives in HIR. Any of the fourteen reader locales (`en`, `la`, `ar`,
`de`, `es`, `fr`, `he`, `hi`, `pt-BR`, `ru`, `th-TH`, `vi`, `zh-Hans`, `zh-Hant`) is
a sealed rendering of that core. One source file uses one pack.

## Signals

| Signal | Rule |
|---|---|
| Type-first | `string name`, `signed n` |
| Functions | `fn name(signed a) → signed` |
| Bind / convert-assign / write-into | `←`, `↤`, `⇇` |
| Equality | `≡` (and `≢`) |
| Return / error channel | `→` / `⇥` (inline fallback `⊥`) |
| Nullable | `signed ∪ none`, missing value `null`, coalescing `coalesce` |
| Comments | `#` (own line or end-of-line) |
| Console I/O | `import from "norma:console"` + `console.print(...)` or `console.out ⇇ "§\n"(...)` |

## Do not write

- `name: T`
- `signed?`
- `//`
- Deprecated `print x` (`W0064`) or retired bare imports `import from "norma:text" text` (`W0059`)

## Programs

- https://faberlang.org/agents/program.md
- https://faberlang.org/agents/functions.md
- https://faberlang.org/agents/types.md
- https://faberlang.org/agents/errors.md
- https://faberlang.org/agents/grammar.md

## Related

- skill: `packages`
- skill: `corpus`
- https://faberlang.org/install.md
