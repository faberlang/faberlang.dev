# until

Stop guard (`until` / `until`) on a `for` loop head that breaks when true before optional `if` filtering and body entry.

**Term** `until` · **Kind** `keyword` · **Category** `loop`

## Syntax

```
for <clause> [let <binders>] [until <cond>] [if <cond>] { ... }
```

## Model

`until` is the stop guard of a loop head. With a loop body B and a
predicate p, `for from xs let x until p(x) { B }` runs
B on the prefix of the source before the first element where p holds:
p is tested on every iteration, before the optional `if` filter and
before the body, and the first true value ends the loop. It is the dual of the
`while` guard, which continues while its predicate holds:
`until` p stops exactly where `while` ¬ p would.

## Recommended Patterns

  - Cut a walk at a sentinel with `until`, as in
        `for from xs let x until x ≡ 0`, instead of a `break`
        at the top of the body.
  - Pair it with the unbounded head, `for ∞ until done`, for a
        loop whose end is a state condition, and combine it with lockstep
        `with` heads.
  - Put the optional `if` filter after the guard:
        `... until stop if keep`.

## Common Mistakes

  - **Combining `while` and `until`
        (`E1825`):** one head allows a single termination guard, of
        either kind.
  - **A second `until` (`E1767`) or a guard after the
        filter (`E1766`):** the order is guard, then `if`.
  - **Guarding a comma multi-head (`E1770`):**
        `until` is accepted on single-clause and lockstep heads only;
        it is also refused on `thread` loops (`E1771`) and
        reductions (`E1769`).

## Grammar

```ebnf
itera_stmt ::= 'for' (itera_clause (',' itera_clause)* | 'ref' expression) apud_clause? filum_clause? (('mut' | 'let') itera_binding)? (('while' | 'until') expression)? ('if' expression)? statement_body cape_clause?
```

## Example

```fab
import from "norma:console"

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

    console.out ⇇ "§\n"(acc)

    mut int pos ← 0

    for ∞ until pos ≽ 4 {
        pos ← pos + 1
    }

    console.out ⇇ "§\n"(pos)

    let list<int> ys ← [10, 20, 30, 40, 50]
    mut int paired ← 0

    for from xs with ys let a with b until a ≡ 0 if a ≻ 0 {
        let int step ← a + b
        paired ← paired + step
    }

    console.out ⇇ "§\n"(paired)
    console.out ⇇ "§\n"(sum_prefix([10, 20, 30], 5))

    mut int ∪ none cur ← 3
    mut int countdown ← 0

    for ∞ until cur ≡ null {
        countdown ← countdown + cur

        if cur ≻ 1 {
            cur ← cur - 1
        }
        else {
            cur ← null
        }
    }

    console.out ⇇ "§\n"(countdown)
}
```

See also: [`for`](for.md), [`if`](if.md), [`break`](break.md).

Fetch list: https://faberlang.org/agents/index.md
