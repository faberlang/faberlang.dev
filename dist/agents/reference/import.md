# import

Imports names from another module or package source, including the `norma:*` stdlib.

**Term** `import` · **Section** KEYWORDS · **Also resolves** `fs`, `read_file`, `norma`, `console`, `process`

## Syntax

```
import from <source> [public] [let <name> | let { <member> [as <alias>], … }]
```

## What this teaches

- Imports names from another module or package source.
- Related keywords: from, public, as
- Stdlib pointer — `faber doc norma` lists the Norma modules and `faber doc norma:fs` documents one; import one with `import from "norma:fs"`
- Common Norma modules — `norma:fs` (`read_file<T>`), `norma:console` (`print`), `norma:process` (`argv`), `norma:json`, `norma:text`

## Common mistakes

- Missing the `from` source in the import record — an import record requires a `from` source path.
- Looking for `fs`, `read_file`, `norma`, `console` or `process` as language terms — they are stdlib modules and functions: run `faber doc norma` (or `faber doc norma:<module>`) and import from `norma:*`

## Grammar

```
import ex "<path>" sit <name>
import ex "<path>" public sit <name> (re-export)
Requires module layout: import/import.fab imports from import/auxilium.fab.
Harness compiles single files in isolation — sibling resolution needs package
or module mode (faber check --package), not bare single-file emit.
```

## Expected output

```
"Salve, Marcus!" on successful link.
BACKEND: Rust/Go e2e whitelist — single-file compile cannot resolve sibling.
```

## Example

```fab
import from "./auxilium"

main {
    print auxilium.saluta("Marcus")
}
```

See also: [`from`](from.md), [`public`](public.md), [`as`](as.md).

Fetch list: https://faberlang.dev/agents/index.md
