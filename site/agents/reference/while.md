# while

Continues a loop while the guard is true.

**Term** `while` · **Kind** `keyword` · **Category** `loop`

## Syntax

```
for exclusive n let i while <condition> { … }
```

## Usage

A `while` guard is evaluated before the loop body. The first false result ends the traversal. An `until` guard instead stops on the first true result. An `if` filter skips a single iteration without ending the loop.

## Example

```fab
import from "norma:console"

fn sum_prefix_while(list<signed> xs, signed limit) → signed {
    mut signed total ← 0

    for exclusive limit let i while i ≺ xs.length() {
        total ← total + xs.at(i)
    }

    return total
}

main {
    let list<signed> xs ← [3, -1, 5, 0, 9]
    mut signed acc ← 0

    for from xs let x while x ≢ 0 if x ≻ 0 {
        acc ← acc + x
    }

    console.out ⇇ "§\n"(acc)

    mut signed pos ← 0

    for ∞ while pos ≺ 4 {
        pos ← pos + 2
    }

    console.out ⇇ "§\n"(pos)

    for range 1 ‥ ∞ let k while k ≼ 3 {
        console.out ⇇ "§\n"(k)
    }

    let list<signed> ys ← [10, 20, 30, 40, 50]
    mut signed paired ← 0

    for from xs with ys let a with b while a ≢ 0 if a ≻ 0 {
        let signed step ← a + b
        paired ← paired + step
    }

    console.out ⇇ "§\n"(paired)
    console.out ⇇ "§\n"(sum_prefix_while([10, 20, 30], 5))

    mut signed ∪ none cur ← 3
    mut signed countdown ← 0

    for ∞ while cur ≢ null {
        countdown ← countdown + cur

        if cur ≻ 1 {
            cur ← cur - 1
        }
        else {
            cur ← null
        }
    }

    console.out ⇇ "§\n"(countdown)

    mut signed until_acc ← 0

    for from xs let x until x ≡ 0 if x ≻ 0 {
        until_acc ← until_acc + x
    }

    console.out ⇇ "§\n"(until_acc)
}
```

See also: [`for`](for.md), [`until`](until.md), [`if`](if.md), [`break`](break.md).

Fetch list: https://faberlang.org/agents/index.md
