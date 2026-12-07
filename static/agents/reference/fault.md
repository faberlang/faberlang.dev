# fault

`faber explain fault` resolves to the `trapped` entry. `fault` is a lookup
alias the registry routes there, not a separate term and not another
spelling of `trapped`.

What that entry says about `fault`:

> Standard-library faults (`fault`) — I/O and library error types (such as `IoFault`) live in `norma:fault` (`faber doc norma:fault`) and travel on the `⇥` error channel, handled with `do`/`catch`, `⊥`, or `trap { ... }`.

Read the full entry at [`trapped`](trapped.md).

Source: `faber explain trapped`.

Fetch list: https://faberlang.dev/agents/index.md
