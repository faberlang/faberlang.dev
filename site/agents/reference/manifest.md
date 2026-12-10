# manifest

faber.toml package metadata for build, run, and test.

**Term** `manifest` · **Kind** `concept` · **Category** `package` · **Also** `faber.toml`, `package manifest`

## Syntax

```
faber.toml
```

## Model

A package is a directory with a `faber.toml` at its root. The manifest
is a closed record: a product of named tables, each with a fixed set of keys,
read by the tool before any source is parsed. A key the schema does not know is
refused rather than ignored, so a misspelled setting can never silently do
nothing. The compiler then discovers the module graph from the manifest and
the `import` statements; there is no build script.

This exemplum is not a manifest. Its runnable body is a compile smoke; the
package it stands for looks like this:
\begin{verbatim}
faber.toml
src/main.fab

[package]
name = "salve"
version = "0.1.0"
edition = "balbus"

[paths]
source = "src"
entry = "main.fab"

[build]
kind = "bin"

[format]
width = 100
\end{verbatim}
`[package]` gives the identity (`name` is limited to ASCII
letters, digits, `_` and `-`) and the `edition`
(`balbus`, the default, or `hyginus`). `[paths]` names
the source root and the entry module. `[build] kind` is `bin`
for a program or `lib` for a source library. `[format]` is
optional: `width = N` makes `faber format` wrap output at
`N` display columns, indentation included, breaking only between
tokens. With neither the key nor the flag, nothing wraps.

## Recommended Patterns

  - Start with `faber init name`: it writes `faber.toml`,
        `src/main.fab` and a starter `src/main.proba`.
  - Leave `[format]` out unless the package wants wrapped output;
        for a one-off, pass `faber format --width 100` instead.
        The flag wins over the manifest key, and input read from stdin
        (`faber format -`) has no package, so only the flag applies.
  - Keep the manifest minimal: `[package]`, plus `[paths]`
        and `[build]` for a program.

## Common Mistakes

  - **Treating all three tables as required:** only
        `[package]` `name` is. A `bin` package needs
        `[paths] entry` (exit status 78, "paths.entry is required
        when build.kind = bin"); `[build]` may be omitted.
  - **Misspelling or inventing a key:** an unknown table or key is a
        malformed manifest and stops the tool with exit status 78, as does a
        `kind` or `edition` the tool does not support.
  - **Writing `width = 0`, a negative number or a string:**
        `[format] width` must be a positive integer (exit status 78).
  - **Pointing `entry` at a file that is not there:** the
        input cannot be read and the tool exits with status 66, not 78.

## Grammar

```ebnf
incipit_stmt ::= 'main' entry_header block_stmt
```

## Example

```fab
import from "norma:console"

main {
    console.out ⇇ "§\n"("manifest exemplum — configure packages via faber.toml")
}
```

See also: [`targets`](targets.md), [`cli`](cli.md), [`main`](main.md), [`test`](test.md).

Fetch list: https://faberlang.org/agents/index.md
