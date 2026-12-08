# set

Built-in set collection type: membership and the set algebra method surface.

**Term** `set` · **Section** KEYWORDS

## Syntax

```
set<T> | s.add(x) | s.has(x) | s.union(t) | s.intersection(t) | s.length()
```

## What this teaches

- Generic set collection type.
- Related keywords: list, map, ∈
- the full method surface: length() / is_empty()          size queries add(x)                         insert one member has(x) / contains(x)           membership delete(x)                      remove one member union(t) / intersection(t)     set algebra, returning new sets difference(t) / difference_symmetric(t) subset(t) / subseteq(t)        inclusion tests supset(t) / supseteq(t)        inclusion tests

## Common mistakes

- Using `set<T>` without an explicit type — `empty` requires an explicit type annotation like `set<int>` (SEM014).
- Writing len(s) or s.size() — the length method is `s.length()`
- Indexing a set with `s[i]` — a set is unordered and has no index; `has(x)` is membership

## Grammar

```
copia.add(x) | copia.has(x) | copia.delete(x)
copia.length() | copia.is_empty()
copia<T> is a set-like collection; vacua with copia<T> creates an empty set.
```

## Expected output

```
Smoke asserts exit 0 only.
BACKEND: Go e2e whitelist — copia method surface not yet lowered for Go.
```

## Example

```fab
main {
    mut set<int> numeri ← empty
    numeri.add(1)
    numeri.add(2)
    numeri.add(3)
    let bool habetduo ← numeri.has(2)
    let bool remotus ← numeri.delete(3)
    let int longitudo ← numeri.length()
    let bool vacuaest ← numeri.is_empty()
    print habetduo, remotus, longitudo, vacuaest
}
```

See also: [`list`](list.md), [`map`](map.md), [`∈`](∈.md).

Fetch list: https://faberlang.dev/agents/index.md
