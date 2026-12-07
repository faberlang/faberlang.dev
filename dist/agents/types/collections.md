# Collections

A list names its element type. `empty` is the empty collection in any typed
slot. A literal writes the elements in brackets.

```faber locale=en
import from "norma:console"

main {
    let list<i32> nums ← [1, 2, 3]
    let list<i32> blank ← empty
    console.print("§ §"(nums, blank))
}
```

## Bracket capacities and bounded buffers (`E1666`)

Bounded capacities are written in brackets: `list<T, [N]>`,
`list<T, [lo … hi]>`, `string[N]`, `ascii[N]`, `queue<T, [N]>`, and
`stack<T, [N]>` (`…` includes the upper bound, `‥` excludes it, `∞` leaves a
side open). A bare angle-list count such as `list<int, 4>` is refused
(`E0657`, `E0594`, `E0783`). Appending past the upper bound reports on the
error channel:

```faber locale=en
import from "norma:console"

main {
    let list<int, [0 … 3]> pair ← [1, 2]
    let list<int, [0 … 3]> clone ← copy pair
    let string[8] code ← "OK"
    let ascii[8] tag ← 'v1'
    let queue<int, [4]> q ← empty
    let stack<int, [4]> st ← empty
    mut list<int, [2 ‥ 5]> ys ← [10, 20]
    do {
        ys.append(30)
        ys.append(40)
        ys.append(50)
    }
    catch err {
        console.print("full: §"(err))
    }
    console.print("§ § § § § §"(clone, code, tag, q.length(), st.length(), ys))
}
```

Bounded buffers never alias: binding or passing one from a named place without
`copy` (deep copy), `own` (move), or `ref` (read-only view freezing the source)
is `E1666`. Bounded reference results retain their storage through Rust and
Swift callable values; contextual closure returns are checked against borrow
origins. Bounded list view copies trap through the runtime when bounds cannot
be met. Swift bounded byte views retain construction and append capacity
checks.

## Indexing, windows, search, selection, and mutation

Three reads exist on lists and text: `xs[i]` traps out of range, `xs.get(i)`
returns `T ∪ none`, and `xs.at(i)` reports unproven bounds failures on `⇥`.
`take(n)` and `slice(a, b)` are also failable (they never clamp; outside `main`
use `⊥`, `do`/`catch`, or `⇥`).

Lists also provide `bisect(v)` / `bisect<via upper>(v)` (lower/upper-bound
insertion index), `position(pred)` (`int ∪ none`), `argsort()` /
`argsort<via desc>()`, `topk(k)` / `topk<via asc>(k)`, checked in-place
`insert(i, v)` and `swap(i, j)`, and linear `list<string>.join(sep)`:

```faber locale=en
import from "norma:console"

fn head(list<i32> xs, i32 n) → list<i32> {
    return xs.take(n) ⊥ xs
}

main {
    let list<i32> nums ← [10, 20, 30, 40]
    let int idx ← nums.bisect(25)
    let int ∪ none pos ← nums.position(fn (i32 x) → bool ∴ x ≻ 25)
    let list<int> order ← [30, 10, 20].argsort<via desc>()
    let _ top ← [5, 1, 9, 3].topk(2)
    mut list<int> items ← [1, 3]
    items.insert(1, 2)
    items.swap(0, 2)
    let list<string> parts ← ["a", "b", "c"]
    let string joined ← parts.join("-")
    console.print("§ § § § § § §"(head(nums, 2), idx, pos, order, top, items, joined))
}
```

## Sink delivery (`⇇`)

`target ⇇ value` writes one typed item into a `Sink<T>` (or copies values in
place into writable tensor storage). On a mutable `list<T>` it appends; on a
mutable `set<T>` it adds a missing item; on `console.out` it writes a string. A
class becomes a sink by implementing `Sink<T>` with `sink(T)` and `flush()`.

```faber locale=en
import from "norma:console"

main {
    mut list<string> log ← []
    log.append("begin")
    log ⇇ "step"
    console.out ⇇ "§\n"(log)
}
```

## Records, matrices, sets, and ranges

A record is a labeled value; a bare `{ x ← 1.5, y ← 2 }` in an inferred slot is
a `record<*>` whose fields are immutable (`E1500` on assignment). Generic field
maps specialize for concrete record shapes, including recursive and imported
maps. Within the documented Cranelift subset, they support lockstep sources and
uniform result conversion. Class field maps visit reachable fields and refuse
inaccessible ones.

Matrices read and write by `[row, col]` with double brackets (`m[[r, c]]`):

```faber locale=en
import from "norma:console"

main {
    let _ point ← { x ← 1.5, y ← 2 }
    mut matrix<f32, [2, 2]> m ↤ [[1.0, 2.0], [3.0, 4.0]]
    m[[1, 0]] ← 7.5
    console.print("§ § §"(point.y, point, m[[1, 0]]))
}
```

Ranges have type `range<int>` (or `range<int, step>` when carrying a compile-time
step). Both `set<T>` and unit-step `range<T>` support inclusion glyphs `⊂`,
`⊆`, `⊃`, `⊇` (and `.subset()`, `.subseteq()`, `.supset()`, `.supseteq()`):

```faber locale=en
import from "norma:console"

main {
    let range<int> r ← 0 ‥ 3
    let range<int, 2> evens ← 0 … 10 step 2
    let set<int> small ← [1, 2]
    let set<int> large ← [1, 2, 3]
    console.print("§ § § § §"(r, evens.length(), evens.contains(3), small ⊂ large, (1 ‥ 4) ⊆ (1 … 5)))
}
```

Write English type names (`range`, `sparse`, `set`, `list`), not Latin spellings
(`intervallum`, `sparsa`, `copia`, `lista`), in an English file (`E0438`).

Parent: https://faberlang.dev/agents/types.md
Next: https://faberlang.dev/agents/types/conversions.md
