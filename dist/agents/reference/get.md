# get

`faber explain get` resolves to the `map` entry. `get` is a lookup
alias the registry routes there, not a separate term and not another
spelling of `map`.

What that entry says about `get`:

> get(k) value as V ∪ none (also on lists and strings; pair with `coalesce default`)
> indexing — `m[k]` reads and `m[k] ← v` stores; a missing key on read is a trap, so use `get(k)` when the key may be absent
> Expecting `m[k]` to return none — a missing key traps; `m.get(k)` is the optional read

Read the full entry at [`map`](map.md).

Source: `faber explain map`.

Fetch list: https://faberlang.dev/agents/index.md
