# Borrows

The access marker sits before the parameter type: `ref` reads, `mut` writes
back to the caller, `own` consumes the value, and `copy` receives an
independent deep duplicate. Calls repeat `mut`, `own`, and `copy` (omitting a
required marker is `E1550`). Do not write the marker after the type.

```faber locale=en
import from "faber:console"

fn measure(ref string label) → signed {
    return label.length()
}

fn double_in_place(mut signed value) → void {
    value ← value * 2
}

fn consume(own string buffer) → string {
    return buffer
}

fn append_clone(copy list<signed> items, signed extra) → list<signed> {
    mut list<signed> out ← items
    out.append(extra)
    return out
}

main {
    console.print("§"(measure("hi")))
    mut signed n ← 3
    double_in_place(mut n)
    console.print("§"(n))
    console.print(consume(own "buf"))
    let list<signed> base ← [1, 2]
    console.print("§"(append_clone(copy base, 3)))
}
```

`double_in_place(mut n)` leaves `n` as `6`.

## Three type kinds for bindings and borrows

Unmarked `b ← a` and `ref` / `copy` / `own` follow three type kinds:

1. **Scalars and register-class `vector` / `matrix`** copy the whole value on
   every bind and store (`mut` from `let` copies directly) and refuse `ref`,
   `copy`, and `own` with `E0739`.
2. **Bounded buffers** (`list<T, [N]>`, upper-bounded `list<T, [lo … hi]>`,
   `string[N]`, `ascii[N]`, `queue<T, [N]>`, `stack<T, [N]>`) never alias.
   Acquiring one from a named place without a marker is `E1666`: spell `copy`
   (deep duplicate), `own` (move), or `ref` (borrowed read-only view that
   freezes the source until last use — writing or moving a frozen source is
   `E1535` / `E1537`).
3. **Aliasing containers** (unbounded `list`, `queue`, `stack`, `map`,
   `ledger`, `set`, `tensor`, `sparse`, unbounded-max `list<T, [lo … ∞]>`,
   `pages[N]`) **and `class` instances** alias on unmarked `b ← a`.

Read-only is deep: an unmarked parameter is `ref` (read-only all the way
down), and storing a `let` or `ref` aliasing container or `class` into a `mut`
cell without `copy` or `own` is `E1662`:

```faber locale=en
import from "faber:console"

fn replace_copy(list<signed> xs) → list<signed> {
    mut list<signed> ys ← copy xs
    ys ← [9]
    return ys
}

main {
    let list<signed> a ← [1, 2]
    console.print("§"(replace_copy(a)))
}
```

`copy` duplicates deeply and refuses any value reaching a `channel` or a
`Closable` class through a field, element, union, or tuple member (`E1663`).
Share such a value without `copy`, or transfer it with `own`:

```faber locale=en outcome=rejects
import from "faber:console"

class Envelope {
    mut channel payload
}

main {
    let channel source ← call 'runtime:echo' ("hello")
    let Envelope packet ← Envelope { payload ← source }
    mut Envelope duplicate ← copy packet
    console.print("§"(duplicate.payload))
}
```

Parent: https://faberlang.org/agents/functions.md
Next: https://faberlang.org/agents/functions/async.md
