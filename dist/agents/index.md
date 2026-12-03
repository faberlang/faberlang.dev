# Faber Romanus — agent reference

The reference surface for a model that writes Faber: one page per thing the
language has, plus the families of detail pages behind them. New to the
language? Read the tutorial first, in order, then come back here.

## Guided read

- https://faberlang.dev/agents/tutorial.md — the first hour, in order.
- https://faberlang.dev/install.md — install the CLI before anything runs.

## Language

- https://faberlang.dev/agents/program.md — the smallest package that checks.
- https://faberlang.dev/agents/functions.md — one function, and its detail pages: parameters, returns, borrows, `async`, `main args`.
- https://faberlang.dev/agents/types.md — type before name, and its detail pages: widths, null, collections, conversions, text.
- https://faberlang.dev/agents/errors.md — the `⇥` channel, and its detail pages: failable functions, guards, recovery.
- https://faberlang.dev/agents/control.md — `if`, `for from`, and `while`.
- https://faberlang.dev/agents/generics.md — a function with a type parameter.
- https://faberlang.dev/agents/modules.md — a second source file.
- https://faberlang.dev/agents/check.md — a program `faber check` rejects.

## Grammar and spellings

- https://faberlang.dev/agents/grammar.md — the forms the other pages use.
- https://faberlang.dev/agents/grammar/productions.md — the full English-spelling EBNF, one production per entry.
- https://faberlang.dev/agents/locales.md — one reader pack per file, and the cross-language keyword table.

## Packages and libraries

- https://faberlang.dev/agents/packages.md — the manifest `faber init` writes.
- https://faberlang.dev/agents/libraries.md — `import from "norma:text"`, and how a module function is called.

## Tensor and device

- https://faberlang.dev/agents/tensors.md — `reduce via`, `reduce via first`, `per` grouping, `scan via`, `.edge<clamp>()`.
- https://faberlang.dev/agents/device.md — `kernel`, argument exclusivity, `do batch`, `do device`, `do eligible`, and `faber check --device`.

## Generated term reference

- https://faberlang.dev/agents/reference/index.md — one page per `faber explain` entry, generated from the compiler registry; also the alias and section indexes.

Fetch list: https://faberlang.dev/agents/index.md
