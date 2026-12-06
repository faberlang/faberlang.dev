# faber

Marks declarations deprecated and configures scoped diagnostic policy under the reserved @ faber annotation root.

**Term** `faber` · **Section** ANNOTATIONS

## Syntax

```
@ faber deprecated [since] [note] | @ faber allow/warn/deny(target, ...)
```

## What this teaches

- `@ faber deprecated` marks a declaration deprecated with optional `since`, `note`, `replace`, and `retired` metadata
- `@ faber allow(...)`, `@ faber warn(...)`, and `@ faber deny(...)` override diagnostic severity on a module or declaration scope

## Common mistakes

- Declaring `@ annotation struct faber` — `faber` is a reserved compiler-owned annotation family
- Naming an unknown edition in `retired` or an unknown group/code target in `allow`/`warn`/`deny`

## Example

```fab
import from "norma:console"
```

See also: `annotation`, [`unstable`](unstable.md).

Fetch list: https://faberlang.dev/agents/index.md
