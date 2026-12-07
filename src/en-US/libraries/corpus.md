+++
title = "The language corpus"
section = "libraries"
order = 7
sources = [
  "radix/corpus/",
  "faber corpus --help",
  "faber explain --help",
]
+++

The Faber language corpus is the executable language dictionary and behavioral
test suite. It backs `faber explain`, drives `faber corpus`, and serves as the
primary input for multi-target compile and execution matrices.

## Location {#location}

Corpus content is divided by shape:

| Content | Lives in |
|---------|----------|
| Single-file language exempla (keywords, operators, types, concepts, rejects) | `radix/corpus/reference/` |
| Black-box compile-accept, compile-reject, and output behavior cases | `radix/corpus/behavior/` |
| Device kernel compilation and execution cases | `radix/corpus/device/` |
| Package-shaped corpus fixtures (`faber.toml` per case) | `radix/corpus/product/` |
| The Norma suite, one proof package per case | `radix/corpus/norma/` |
| Formatter input/output cases | `radix/corpus/format/` |
| Complete physical and numerical simulations (10 programs) | [Proof](/libraries/proof.html) (`faberlang/proof/simulations/`) |

The generated corpus pages on this site are built from `radix/corpus/`.

## Simulations {#simulations}

The 10 complete physical and numerical simulation programs (`a2-flood`,
`chemical-diffusion`, `drone-mission`, `fusion-containment`, `global-flood`,
`h264-encoder`, `rocket-nozzle-flow`, `schelling-nd`, `structural-fea`, and
`swarm-decimal`) live in [Proof](/libraries/proof.html) under
`faberlang/proof/simulations/`, each with a self-contained smoke, reference
oracle, `README.md`, and `PROVENANCE.md`.

## Size {#stats}

The corpus tree in Faber 1.32.0 contains over 8,000 `.fab` files:

- `corpus/behavior/` — over 5,500 black-box behavior, accept, and reject cases
- `corpus/reference/` — over 2,100 single-file language exempla organized by term
- `corpus/product/` — over 200 package-shaped multi-file fixtures
- `corpus/device/` — over 110 device kernel cases
- `corpus/norma/` — 85+ Norma library proof packages

The `faber` binary embeds the corpus directly, so `faber explain` and
`faber corpus` work anywhere without a separate checkout or index file.

## Layout {#layout}

One `corpus/` tree holds every suite, and each subtree states what its cases
cover. A language exemplum lives at `reference/<kind>/<term>/<file>.fab`.

```text
corpus/
  reference/         # language exempla, one directory per term
    keyword/         #   keywords (itera/, functio/, …)
    type/            #   types (lista/, tensor/, …)
    operator-group/  #   glyph and operator groups
    reject/          #   programs the compiler must refuse
    ...
  behavior/          # black-box accept, reject, and stdout/stderr behavior cases
  device/            # device kernel cases (CPU, Metal, CUDA, AMD)
  product/           # package-shaped fixtures, one faber.toml per case
  norma/             # the Norma suite
  format/            # faber format inputs and their expected output
```

A case's expected output lives in the file itself, in `+++ text stdout` (or
`stderr`, `json`, `jsonl`, `base64`) sections; a reject case names its expected
flat diagnostic codes (`diagnostics = ["E####"]`) in its `+++ toml` header.
There are no `.expected` or `.stdin` sidecar files.

## File format {#file-format}

Each `.fab` file begins with a `+++ toml` section, followed by `+++ faber`
source and optional expectation sections such as `+++ text stdout`:

```faber locale=en
+++ toml
term = "fn"
kind = "keyword"
category = "function"
canonical = false
summary = "Declares a named function or method."
syntax = "fn <name>(<params>) [modifiers] [→ <type>] [⇥ <error-type>] <block>"
related = ["→", "⇥", "return"]
locale = "en"

+++ faber
import from "norma:console"

fn greet() → string {
    return "Salve, Mundus!"
}

main {
    console.print(greet())
}

+++ text stdout
Salve, Mundus!
```

## Usage {#usage}

Browse and verify the embedded corpus with `faber corpus`:

```bash
faber corpus list                     # list embedded corpus entries (filterable)
faber corpus search <query>           # full-text search across embedded entries
faber corpus show <id>                # render an entry in a reader locale
faber corpus emit <id> -t <target>    # emit live target code for an entry
faber corpus run [id_or_path]         # verify the embedded corpus or a path/suite
```

Look up language terms, glyphs, and diagnostic codes with `faber explain`:

```bash
faber explain fn                      # show keyword reference (in active locale)
faber explain ≡                       # show glyph reference
faber explain E1739                   # explain a diagnostic code
faber explain --search <query>        # ranked search across explain entries
faber explain --list                  # list all canonical explain terms
faber explain --codes                 # list diagnostic codes in active locale
faber explain --category <CATEGORY>   # list entries in one category
```

## Categories {#categories}

Terms are organized by category — for example `function`, `control-flow`,
`type`, `collection`, `conversion`, and `testing`. List one category with
`faber explain --category <CATEGORY>`.
