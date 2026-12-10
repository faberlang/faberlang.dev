# own

An own parameter is the callee's own value: it is writable by method call, field store, reassignment, and element store.

**Term** `own` · **Kind** `concept` · **Category** `binding`

## Syntax

```
fn fill(own list<int> xs) → int { xs.append(9) }
```

## Model

`own` is a move. The call `f(own a)` transfers the value of a
to the callee, which becomes its only holder: each owned value has at most one
owner, and the name a is dead after the call. Because nothing else can
observe the value, the callee may write it in every way: a method call, a
field store, a reassignment and an element store. A fresh value, such as a
literal or a call result, has no name to retire, but still crosses the call
marked `own`.

## Recommended Patterns

  - Hand a value over with `own` when the callee will keep or
        reshape it, and pass fresh values the same way:
        `grow(own [1, 2, 3])`.
  - Pass a whole local binding and stop using it afterwards. To keep using
        it, pass `copy a` to a `copy` parameter instead.
  - Write the owned parameter in place; parameters take no `mut`
        or `ref`, because the `own` marker already says
        everything.

## Common Mistakes

  - **Using a name after giving it away (`E1529`):** the
        source is dead once passed as `own`; in a loop the same move
        repeats and is `E1526`.
  - **Moving a field or element (`E1564`):** only a whole
        local binding can be passed as `own`.
  - **Omitting or changing the marker (`E1550` /
        `E1549`):** an `own` parameter needs `own` at the
        call, and `copy a` against it is a mismatch.
  - **Owning a scalar (`E0739`):** scalars copy on every bind
        and take no access marker. An `own` parameter that is never
        consumed only draws the warning `W0021`.

## Grammar

```ebnf
owned_type ::= ('ref' | 'mut' | 'own' | 'copy')? base_type
call_marker ::= 'ref' | 'mut' | 'own' | 'copy'
```

## Example

```fab
import from "norma:console"

class Cell {
    mut int n = 0

    fn bump() → void {
        self.n ← self.n + 1
    }
}

fn grow(own list<int> xs) → int {
    xs.append(9)
    return xs.length()
}

fn rebuild(own list<int> xs) → int {
    xs ← [1, 2]
    return xs.length()
}

fn poke(own list<int> xs) → int {
    xs[0] ← 7
    return xs[0]
}

fn store(own Cell c) → int {
    c.n ← 5
    return c.n
}

fn step(own Cell c) → int {
    c.bump()
    c.bump()
    return c.n
}

main {
    console.out ⇇ "§\n"(grow(own [1, 2, 3]))
    console.out ⇇ "§\n"(rebuild(own [4, 5, 6]))
    console.out ⇇ "§\n"(poke(own [0, 0]))
    console.out ⇇ "§\n"(store(own Cell {}))
    console.out ⇇ "§\n"(step(own Cell {}))
}
```

See also: [`list`](list.md).

Fetch list: https://faberlang.org/agents/index.md
