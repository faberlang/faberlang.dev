# map

Built-in key/value map type: literals, bracket access, and the map method surface.

**Term** `map` · **Section** KEYWORDS · **Also resolves** `dictionary`, `delete`, `get`

## Syntax

```
map<K, V> | m[k] | m.get(k) | m.put(k, v) | m.keys() | m.values() | m.length()
```

## What this teaches

- Map declaration — `map<K,V>` with bracket syntax for keyed access
- Map literals — empty map via `empty`, then populating with index assignment
- the full method surface: length() / is_empty()          size queries get(k)                         value as V ∪ none (also on lists and strings; pair with `coalesce default`) put(k, v)                      insert or replace has(k)                         key membership delete(k)                      remove a key keys() / values()              key and value lists
- indexing — `m[k]` reads and `m[k] ← v` stores; a missing key on read is a trap, so use `get(k)` when the key may be absent

## Common mistakes

- using bracket syntax with a key type that doesn't match the map declaration, or inserting duplicate keys
- Writing len(m) or m.size() — the length method is `m.length()`
- Expecting `m[k]` to return none — a missing key traps; `m.get(k)` is the optional read

## Grammar

```
mapDecl :← 'mut' 'map<' type ',' type '>' ident '←' expr
mapAcc  :← expr '[' expr ']'
```

## Expected output

```
longitudo() plus keyed lookups for alpha/beta/gamma (map.expected).
```

## Example

```fab
main {
    mut map<string, int> puncta ← empty
    puncta["alpha"] ← 1
    puncta["beta"] ← 2
    puncta["gamma"] ← 3
    print puncta.length()
    print puncta["alpha"]
    print puncta["beta"]
    print puncta["gamma"]
    let int ∪ none absens ← puncta.get("missing")
    print absens
}
```

See also: [`list`](list.md), [`set`](set.md), [`∷`](∷.md), [`for`](for.md).

Fetch list: https://faberlang.dev/agents/index.md
