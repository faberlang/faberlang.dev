# guard

Groups early-exit guard checks before the main body of a function.

**Term** `guard` · **Kind** `keyword` · **Category** `branch`

## Syntax

```
guard <block>
```

## Model

`guard` groups precondition clauses in front of the main work. Each
clause is an ordinary `if c_i { B_i }`, tried in order, with no
`else`. When every body leaves the block (`return`,
`continue`, `break`), control only reaches the code after the
guard when ¬ c_1 ∧ ¬ c_2 ∧ … ∧ ¬ c_n holds, so
the rest of the function can be read under that conjunction as its
precondition.

## Recommended Patterns

  - Put the rejecting cases first in `guard { ... }` and the
        main logic after it, unindented, so the happy path is one straight
        line.
  - Let each clause exit: `return` a fallback value, or
        `continue` / `break` when the guard sits inside a loop.
  - Use a plain `if c then return x` for a single check; reach for
        `guard` when several checks belong together.

## Common Mistakes

  - **Anything but `if` clauses in the block
        (`E0143`):** the body of `guard` is a list of `if`
        clauses, so a bare statement, or an `else` after a clause, is a
        parse error.
  - **Assuming the clause body exits:** the compiler does not
        require it, so a clause that only assigns lets control fall to the
        code below.
  - **Returning the wrong type from a clause (`E1040`):**
        each `return` is checked against the function signature like
        any other.

## Grammar

```ebnf
custodi_stmt ::= 'guard' '{' si_guard_clause+ '}'
si_guard_clause ::= 'if' expression statement_body
```

## Example

```fab
import from "norma:console"

fn divide(int a, int b) → int {
    guard {
        if b ≡ 0 {
            return 0
        }
    }

    return a / b
}

fn tracta(int x) → int {
    guard {
        if x ≺ 0 {
            return -1
        }
        if x ≻ 100 {
            return -1
        }
    }

    return x * 2
}

fn stringe(int value, int minimum, int maximum) → int {
    guard {
        if minimum ≻ value {
            return minimum
        }
        if maximum ≺ value {
            return maximum
        }
    }

    return value
}

main {
    console.out ⇇ "§\n"(divide(10, 2))
    console.out ⇇ "§\n"(divide(10, 0))

    console.out ⇇ "§\n"(tracta(50))
    console.out ⇇ "§\n"(tracta(-10))
    console.out ⇇ "§\n"(tracta(150))
    console.out ⇇ "§\n"(stringe(5, 0, 10))
    console.out ⇇ "§\n"(stringe(-5, 0, 10))
    console.out ⇇ "§\n"(stringe(15, 0, 10))
}
```

See also: [`if`](if.md), [`return`](return.md).

Fetch list: https://faberlang.org/agents/index.md
