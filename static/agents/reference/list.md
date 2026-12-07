# list

Built-in ordered list type: literals, indexed access, and the collection method surface.

**Term** `list` · **Section** KEYWORDS · **Also resolves** `array`, `join`, `remove_at`

## Syntax

```
list<T> | [<element>, …] | xs.append(x) | xs.length() | xs[i] | xs.slice(from, to)
```

## What this teaches

- list literal syntax — `[elem, ...]` with typed empty collections using `empty`
- the `spread` operator — splicing one list into another literal
- basic access: `longitudo()` and indexed reads via `[n]`
- the full method surface: length() / is_empty()          size queries get(i) / at(i)                 checked element read first() / last()               bounded reads as T ∪ none slice(from, to)                sub-list contains(x) / position(x)      membership queries append(x) / extend(xs)         growth insert(i, x) / swap(i, j)      in-place checked edits remove_first() / remove_last() removal (no `remove_at(i)`: rebuild via `slice`, `filter`, or a `for` loop) sort() / sorted() / reverse()  ordering filter(f) / map(f) / reduce(f, seed)  bulk transforms find(f) / any(f) / all(f)      predicate queries sum() / join(sep)              reductions

## Common mistakes

- Using empty without an explicit type annotation — empty requires a declared collection type like list<T>.
- Writing len(xs) or xs.size() — the length method is `xs.length()`
- Reaching for array indexing on a `set` — a set has no index; use `has(x)`

## Grammar

```
listDecl :← ('mut' | 'sit') 'list<' type '>' ident '←' expr
listLit  :← '[' (expr | spread)* ']'
```

## Expected output

```
Scalar longitudo() and indexed accipe only (list.expected).
```

## Example

```fab
main {
    let list<int> vacuares ← empty
    let _ numeri ← [1, 2, 3, 4, 5]
    let _ nomina ← ["Marcus", "Julia", "Gaius"]
    let _ vexilla ← [true, false, true]
    let _ matrix ← [[1, 2], [3, 4], [5, 6]]
    let list<int> primum ← [1, 2, 3]
    let list<int> secundum ← [4, 5, 6]
    let _ coniuncta ← [spread primum, spread secundum]
    let _ aucta ← [0, spread primum, 99]
    print vacuares.length()
    print numeri.length()
    print numeri[0]
    print numeri[4]
    print nomina.length()
    print nomina[1]
    print vexilla[0]
    print vexilla[2]
    print matrix.length()
    print matrix[1][0]
    print coniuncta.length()
    print aucta.length()
    print aucta[0]
    print aucta[4]
}
```

See also: [`map`](map.md), [`set`](set.md), [`∷`](∷.md), [`for`](for.md).

Fetch list: https://faberlang.dev/agents/index.md
