# size

`faber explain size` resolves to the `string` entry. `size` is a lookup
alias the registry routes there, not a separate term and not another
spelling of `string`.

What that entry says about `size`:

> Writing len(x), x.len(), or x.size() — runtime element counts use the method `s.length()` on string, list, map, and set (`size` is the compile-time generic/shape parameter keyword, as in `fn f<size N>`)

Read the full entry at [`string`](string.md).

Source: `faber explain string`.

Fetch list: https://faberlang.dev/agents/index.md
