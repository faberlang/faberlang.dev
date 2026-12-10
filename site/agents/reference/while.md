# while

Repeats a block while a condition remains true.

**Term** `while` · **Kind** `keyword` · **Category** `loop`

## Syntax

```
while <condition> <block|then statement>
```

## Model

`while c { B }` is guarded repetition: evaluate the Boolean c,
run B if it holds, and repeat; when c fails the loop is done. The loop
terminates exactly when some state-changing step in B moves the program to a
state where c is false. Termination is therefore not guaranteed by the
construct: it is argued from a quantity (here the counter) that strictly moves
toward the falsifying value.

## Recommended Patterns

  - Reserve `while` for loops whose end is a run-time condition.
        A known span is a range loop, `for exclusive n let i` or
        `for range a ‥ b let i`, which states the bounds directly.
  - Run the body at least once with the trailing form
        `do { ... } while c`.
  - Declare the loop variable `mut` and change it in the body so
        the condition can become false.

## Common Mistakes

  - **A non-Boolean condition (`E0877`):**
        `while n { ... }` is rejected; write the comparison, such as
        `n ≻ 0`.
  - **`break` or `continue` outside a loop
        (`E1509` / `E1510`):** both need an enclosing loop in the
        same function.
  - **Forgetting to move the state:** a counter that the body never
        changes gives a loop that never ends; check that every path through
        the body moves the condition toward false.

## Grammar

```ebnf
dum_stmt ::= 'while' expression statement_body cape_clause?
```

## Example

```fab
import from "norma:console"

test "dum counts up to its condition" {
    mut int computus ← 0

    while computus ≺ 5 {
        computus ← computus + 1
    }

    assert computus ≡ 5
}

test "dum counts down to zero" {
    mut int reliquum ← 3

    while reliquum ≻ 0 {
        reliquum ← reliquum - 1
    }

    assert reliquum ≡ 0
}

main {
    mut int computus ← 0

    while computus ≺ 5 {
        console.out ⇇ "§\n"(computus)
        computus ← computus + 1
    }

    mut int reliquum ← 3

    while reliquum ≻ 0 {
        console.out ⇇ "§\n"("reliquum: §"(reliquum))
        reliquum ← reliquum - 1
    }

    console.out ⇇ "§\n"("perfectum!")
}
```

See also: [`if`](if.md), [`then`](then.md), [`do`](do.md).

Fetch list: https://faberlang.org/agents/index.md
