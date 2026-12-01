# copy

D-6: a copy parameter receives a deep duplicate at entry; the caller's value is untouched.

**Term** `copy` · **Section** CONCEPTS

## Syntax

```
fn take(copy list<int> items)
```

## Example

```fab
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
    print take(copy a)
    print a.length()
    mut Counter c ← Counter {}
    c.inc()
    print bump(copy c)
    print c.n
}
```

See also: [`list`](list.md).

Fetch list: https://faberlang.dev/agents/index.md
