---
name: "corpus"
description: "Search embedded corpus examples with faber corpus search and look up terms in the generated catalog."
---

# Faber language corpus

## Use this skill when

- you need corpus examples for a construct or diagnostic
- you need the catalog entry or reference page for a keyword, glyph, or type
- you want to inspect live standard-library signatures

## Write first

Start with the embedded CLI skills (`faber skill list`, `faber skill read faber`)
or the web writing guide at https://faberlang.org/agents/index.md. Use the
corpus and keyword catalog after that as lookup references. Check examples
with the installed compiler; diagnostic entries can be expected failures.

## CLI lookup (preferred)

The installed `faber` binary embeds the corpus, skills, and Norma docs:

```bash
faber corpus search <words>          # search examples and diagnostics (--diagnostic E0877, --locale en)
faber corpus list --category <cat>   # list embedded corpus examples (--json, --term, --reject)
faber corpus show <id>               # render an entry in your reader locale
faber explain <term|type|glyph|code> # reference entry for one term or diagnostic
faber doc norma                      # list Norma stdlib modules (`faber doc norma:<module>`)
```

## Web lookup

| Surface | URL |
|---|---|
| Writing guide | https://faberlang.org/agents/index.md |
| Keyword catalog | https://faberlang.org/llms-full.txt |
| One term page the catalog names | https://faberlang.org/agents/reference/fn.md |
| CLI corpus lookup | `faber corpus search <words>` |

## How to look up a construct on the web

1. Read https://faberlang.org/llms-full.txt.
2. Use the English reader spelling the catalog entry names.
3. Open the page URL in that entry.
4. Check the term page's example against your installed compiler. Real-world benchmarks,
   simulations, and end-to-end workloads live in the public `Proof` and `Demos`
   repositories.

The catalog record for `fn` names https://faberlang.org/agents/reference/fn.md (or run `faber explain fn`).

## Related

- skill: `language`
- skill: `packages`
- https://faberlang.org/agents/grammar.md
