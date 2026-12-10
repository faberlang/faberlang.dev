# copy

D-6: a copy parameter receives a deep duplicate at entry; the caller's value is untouched.

**Term** `copy` · **Kind** `concept` · **Category** `binding`

## Syntax

```
fn take(copy list<int> items)
```

## Model

Passing by `copy` is call by value of a duplicate. The call
`f(copy a)` evaluates f(a'), where a' is a deep duplicate of a
with storage of its own: a' = a as values, but no write to a' can reach
a. The caller's name stays live afterwards, which is what separates
`copy` from `own`, where the source is given away. The duplicate
belongs to the callee, so the parameter is writable: a method call, a field
store, a reassignment and an element store all act on the duplicate alone.

## Recommended Patterns

  - Declare `copy` when the callee needs a private version to
        change, and echo the marker at the call: `take(copy a)`.
  - Write to the parameter directly (`items.append(5)`). Binding it
        to a `mut` local first, as the example below does, is allowed
        but not required.
  - Leave the parameter unmarked when the callee only reads, so no
        duplicate is made; use `mut` when the caller should see the
        change.

## Common Mistakes

  - **Omitting or changing the marker at the call
        (`E1550` / `E1549`):** a `copy` parameter needs
        `copy a` at the call; `own a` against it is a mismatch.
  - **Marking an argument for a read-only parameter
        (`E1551`):** an unmarked parameter takes no `copy`.
  - **Using `copy` on a scalar parameter
        (`E0739`):** scalars are copied on every bind already.
  - **Expecting the callee's writes to show in the caller:** they
        never do; pass the value as `mut` to share the change.

## Grammar

```ebnf
owned_type ::= ('ref' | 'mut' | 'own' | 'copy')? base_type
call_marker ::= 'ref' | 'mut' | 'own' | 'copy'
```

## Example

```fab
import from "norma:console"

class Counter {
    mut int n = 0

    fn inc() → void {
        self.n ← self.n + 1
    }
}

fn take(copy list<int> items) → int {
    mut list<int> fresh ← items
    fresh.append(5)
    return fresh.length()
}

fn bump(copy Counter c) → int {
    mut Counter mine ← c
    mine.inc()
    return mine.n
}

main {
    let list<int> a ← [1, 2]
    console.out ⇇ "§\n"(take(copy a))
    console.out ⇇ "§\n"(a.length())
    mut Counter c ← Counter {}
    c.inc()
    console.out ⇇ "§\n"(bump(copy c))
    console.out ⇇ "§\n"(c.n)
}
```

See also: [`list`](list.md).

Fetch list: https://faberlang.dev/agents/index.md
