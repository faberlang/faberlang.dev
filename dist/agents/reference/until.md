# until

Stop guard (`until` / `until`) on a `for` loop head that breaks when true before optional `if` filtering and body entry.

**Term** `until` · **Section** KEYWORDS

## Syntax

```
for <clause> [let <binders>] [until <cond>] [if <cond>] { ... }
```

## Example

```fab
fn sum_prefix(list<int> xs, int limit) → int {
    mut int total ← 0

    for exclusive limit let i until i ≽ xs.length() {
        total ← total + xs.at(i)
    }

    return total
}

main {
    let list<int> xs ← [3, -1, 5, 0, 9]
    mut int acc ← 0

    for from xs let x until x ≡ 0 if x ≻ 0 {
        acc ← acc + x
    }

    print acc

    mut int pos ← 0

    for ∞ until pos ≽ 4 {
        pos ← pos + 1
    }

    print pos

    let list<int> ys ← [10, 20, 30, 40, 50]
    mut int paired ← 0

    for from xs with ys let a with b until a ≡ 0 if a ≻ 0 {
        let int step ← a + b
        paired ← paired + step
    }

    print paired
    print sum_prefix([10, 20, 30], 5)

    mut int ∪ none cur ← 3
    mut int countdown ← 0

    for ∞ until cur ≡ null {
        countdown ← countdown + cur

        if cur ≻ 1 {
            cur ← cur - 1
        } else {
            cur ← null
        }
    }

    print countdown
}
```

See also: [`for`](for.md), [`if`](if.md), [`break`](break.md).

Fetch list: https://faberlang.dev/agents/index.md
