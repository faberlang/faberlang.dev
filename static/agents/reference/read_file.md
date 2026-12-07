# read_file

`faber explain read_file` resolves to the `import` entry. `read_file` is a lookup
alias the registry routes there, not a separate term and not another
spelling of `import`.

What that entry says about `read_file`:

> Common Norma modules — `norma:fs` (`read_file<T>`), `norma:console` (`print`), `norma:process` (`argv`), `norma:json`, `norma:text`
> Looking for `fs`, `read_file`, `norma`, `console` or `process` as language terms — they are stdlib modules and functions: run `faber doc norma` (or `faber doc norma:<module>`) and import from `norma:*`

Read the full entry at [`import`](import.md).

Source: `faber explain import`.

Fetch list: https://faberlang.dev/agents/index.md
