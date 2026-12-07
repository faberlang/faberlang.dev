# optional

Marks a named declaration slot (parameter or `class` field) as voluntary — the caller or provider may omit the value.

**Term** `optional` · **Section** KEYWORDS · **Also resolves** `voluntary`

## Syntax

```
<type> <name> optional [= default | coalesce default]
```

## What this teaches

- Voluntary parameter syntax — using `optional` to mark function parameters or class fields as optional
- Default values — combining `optional` with `coalesce` to provide fallbacks when the value is omitted

## Common mistakes

- confusing optional (optional parameter with a default) with `∪ none` (la `∪ none`, the nullable type) — optional marks omission, `∪ none` marks absence

## Grammar

```
optionalMarker :← 'optional'
```

## Expected output

```
No main — declaration or test-runner surface only.
```

## Backend

```
declaration-only optional slots (whitelist: optional/optional.fab). Cross-ref: optionalis/optionalis.fab.
```

## Example

```fab
fn greet(string name, string titulus optional) → string {
    return name
}

fn paginate(int page optional coalesce 1) → string {
    return "page"
}

class User {
    mut string name
    mut string email optional
}
```

See also: [`coalesce`](coalesce.md), [`none`](none.md), [`∪`](∪.md), [`fn`](fn.md), [`class`](class.md).

Fetch list: https://faberlang.dev/agents/index.md
