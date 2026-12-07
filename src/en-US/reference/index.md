+++
title = "Reference"
section = "reference"
order = 0
sources = []
+++

Look-up surfaces. Nothing here teaches — these are the pages you come back to
with a specific question.

## Answering a specific question {#lookup}

| Question | Go to |
|---|---|
| Is this valid syntax? | [Grammar](/reference/grammar.html) — the full EBNF |
| Does target X support construct Y? | [Target matrix](/toolchain/target-matrix.html) — measured, per term |
| How does this keyword behave? | [/corpus/](/corpus/), or `faber explain <term>` |
| What changed in this version? | [Releases](/releases/) |
| Why is the language like this? | [Design notes](/reference/design.html) |
| Where does the source live? | [Repositories](/open-source.html) |

The fastest of these is usually the CLI:

```bash
faber explain return
faber explain ⇥
faber doc norma
faber skill list
faber targets
```

## From the terminal {#cli-reference}

`faber explain` prints live help for keywords, built-in types, glyphs, and flat
`[EWI]nnnn` diagnostic codes from the installed compiler binary, matching your
exact version even when the website updates on a different cadence. `faber doc norma`
lists every embedded standard-library module and `faber doc norma:<module>`
renders its exact signatures. `faber skill list` and `faber skill read <name>`
serve the eight embedded agent guides, and `faber targets` prints the live
capability notes for every backend compiled into your binary.

## Machine surfaces {#machine}

These are locale-less and live at the site root, not under `/reference/`:

| Surface | Purpose |
|---|---|
| [`/llms.txt`](/llms.txt) | index for models — start here |
| [`/llms-full.txt`](/llms-full.txt) | expanded corpus frontmatter reference |
| [`/agents/index.md`](/agents/index.md) | learning path for agents |
| [`/.well-known/agent-skills/`](/.well-known/agent-skills/index.json) | focused skill guides |

## Pages here {#pages}

| Page | What it is |
|---|---|
| [Grammar](/reference/grammar.html) | the full EBNF, rendered from the compiler's own specification |
| [Releases](/releases/) | generated release inventory with assets and checksums |
| [Design notes](/reference/design.html) | the design laws, standard-library architecture, and how the language got here |
| [Repositories](/open-source.html) | the faberlang organization, repo by repo |
