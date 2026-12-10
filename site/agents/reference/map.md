# map

Built-in key/value map type: literals, bracket access, and the map method surface.

**Term** `map` · **Kind** `keyword` · **Category** `map` · **Also** `dictionary`, `delete`, `get`

## Syntax

```
map<K, V> | m[k] | m.get(k) | m.put(k, v) | m.keys() | m.values() | m.length()
```

## Model

`map<K, V>` (Latin `tabula<K, V>`) is a finite partial function
K ⇀ V. The bracket read `m[k]` is defined only on keys
that are present, and ends the run for a missing key. `m.get(k)` makes
the function total by lifting it to V ∪ `none`, which a
`coalesce` default then closes. The stored key order is unspecified:
never print a whole map and expect a stable order, and sort the keys when the
output must be stable.

## Recommended Patterns

  - Declare it with its types, `mut map<string, int> m ← empty`, and
        store with `m[k] ← v` (or `put`).
  - Read a possibly missing key with `m.get(k) coalesce 0`; test with
        `has(k)`, remove with `delete(k)`.
  - Walk entries with `for from m at [key] let value`, and take
        `keys()` or `values()` when a list is wanted.

## Common Mistakes

  - **Putting `coalesce` on a bracket read (`E1870`):**
        `m["a"] coalesce 0` is refused, because the bracket read traps
        rather than returning `none`; use `m.get("a") coalesce 0`.
  - **Using the wrong key or value type (`E0950`,
        `E0829`):** `m[1] ← 2` on a `map<string, int>` and
        `m["a"] ← "x"` are both refused.
  - **Storing into a `let` map (`E1502`):** declare the
        map `mut`.
  - **Adding a key while walking the map (`E1192`):** a store
        that could grow the map inside its own loop is refused.
  - **Calling `contains` or `size()`
        (`E0547`):** the methods are `has(k)` and
        `length()`.

## Grammar

```ebnf
qualified_type ::= type_head ('.' IDENTIFIER)*
type_arguments ::= '<' type_argument (',' type_argument)* '>'
member_suffix ::= '.' IDENTIFIER | '[' expression ']'
```

## Example

```fab
import from "norma:console"

main {
    mut map<string, int> puncta ← empty
    puncta["alpha"] ← 1
    puncta["beta"] ← 2
    puncta["gamma"] ← 3
    console.out ⇇ "§\n"(puncta.length())
    console.out ⇇ "§\n"(puncta["alpha"])
    console.out ⇇ "§\n"(puncta["beta"])
    console.out ⇇ "§\n"(puncta["gamma"])
    let int ∪ none absens ← puncta.get("missing")
    console.out ⇇ "§\n"(absens)
}
```

See also: [`list`](list.md), [`set`](set.md), [`∷`](ascription.md), [`for`](for.md).

Fetch list: https://faberlang.dev/agents/index.md
