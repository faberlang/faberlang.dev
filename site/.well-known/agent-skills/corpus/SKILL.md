---
name: "corpus"
description: "Search embedded corpus examples with faber corpus search and look up terms in the generated catalog."
---

# Faber language corpus

## Use this skill when

- you need verified, runnable examples for a construct or diagnostic
- you need the catalog entry or reference page for a keyword, glyph, or type
- you want to inspect live standard-library signatures

## Write first

Start with the embedded CLI skills (`faber skill list`, `faber skill read faber`)
or the web writing guide at https://faberlang.dev/agents/index.md. Use the
corpus and keyword catalog after that, as verified lookup references.

## CLI lookup (preferred)

The installed `faber` binary embeds the corpus, skills, and Norma docs:

```bash
faber corpus search <words>          # search examples and diagnostics (--diagnostic E0877, --locale en)
faber corpus list --category <cat>   # list embedded corpus examples (--json, --term, --reject)
faber corpus show <id>               # render a verified example in your reader locale
faber explain <term|type|glyph|code> # reference entry for one term or diagnostic
faber doc norma                      # list Norma stdlib modules (`faber doc norma:<module>`)
```

## Web lookup

| Surface | URL |
|---|---|
| Writing guide | https://faberlang.dev/agents/index.md |
| Keyword catalog | https://faberlang.dev/llms-full.txt |
| One term page the catalog names | https://faberlang.dev/agents/reference/fn.md |
| CLI corpus lookup | `faber corpus search <words>` |

## How to look up a construct on the web

1. Read https://faberlang.dev/llms-full.txt.
2. Use the English reader spelling the catalog entry names.
3. Open the page URL in that entry.
4. Each term page carries its verified source program. Real-world benchmarks,
   simulations, and end-to-end workloads live in the public `Proof` and `Demos`
   repositories.

The catalog record for `fn` names https://faberlang.dev/agents/reference/fn.md (or run `faber explain fn`).

## Related

- skill: `language`
- skill: `packages`
- https://faberlang.dev/agents/grammar.md
