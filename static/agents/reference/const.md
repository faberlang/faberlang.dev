# const

Declares a compile-time constant.

**Term** `const` · **Section** KEYWORDS · **Also resolves** `immutable`

## Syntax

```
const <type> <NAME> = <expression>
```

## What this teaches

- Compile-time constants — English `const` (the identity `const`) uses `=` and binds a value known during compilation.
- Runtime bindings are separate — use `let` (identity `let`) with `←` for a write-once runtime value; use `mut` (identity `mut`) when it can change.
- Class constants use the same compile-time declaration form and are read through their type name.

## Common mistakes

- Using `←` with `const` — compile-time declarations use `=`.
- Using `const` for an ordinary runtime binding — use `let` or `mut`.

## Example

```fab
const int FACTOR = 10

main {
    let int answer ← FACTOR * 3
    print answer
}
```

See also: [`mut`](mut.md), [`let`](let.md), [`←`](←.md).

Fetch list: https://faberlang.dev/agents/index.md
