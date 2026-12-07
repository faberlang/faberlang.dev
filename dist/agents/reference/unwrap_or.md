# unwrap_or

`faber explain unwrap_or` resolves to the `coalesce` entry. `unwrap_or` is a lookup
alias the registry routes there, not a separate term and not another
spelling of `coalesce`.

What that entry says about `unwrap_or`:

> Unwrap with fallback (`unwrap_or`) — `x coalesce default` unwraps an optional `T ∪ none` value; for a failable `⇥` call, use `call() ⊥ default` instead

Read the full entry at [`coalesce`](coalesce.md).

Source: `faber explain coalesce`.

Fetch list: https://faberlang.dev/agents/index.md
