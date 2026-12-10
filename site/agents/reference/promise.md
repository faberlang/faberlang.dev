# promise

Promise-like result type associated with async finite functions.

**Term** `promise` · **Kind** `keyword` · **Category** `async`

## Syntax

```
promise<T> | promise<T ⇥ E>
```

## Model

`promise<T>` (Latin `promissum<T>`) is the type of a value that
will exist later: the result of calling a function marked `async`
(Latin `fiet`). A failable one, `promise<T ⇥ E>`, is the same
delay for the two-exit result of a body that can fail, the coproduct
T ⊔ E arriving later. The type exists so that the wait is visible in
signatures: a promise can be stored, passed and returned like any value, and it
is turned back into T only by an await form.

## Recommended Patterns

  - Name the type where a promise crosses a boundary, for example a
        parameter or return of type `promise<int ⇥ string>`.
  - Hold a call's result as `let _ p ← f()` and settle it later
        with `let T x ↢ p`.
  - Prefer an `async → T` function to a hand-written promise type;
        the compiler gives the call the `promise<T>` type itself.

## Common Mistakes

  - **Using a promise as the value (`E0877`):**
        `let int c ← two()` stores a `promise<int>` in an
        `int`; await it first.
  - **Storing a failable promise as an infallible one
        (`E0877`):** `let promise<int> p ← f()` loses the
        `⇥ string` channel.
  - **Dropping a failable promise (`E1820`):**
        `let promise<int ⇥ string> ? ← f()` is refused; await, return
        or pass it on.
  - **Awaiting it with no matching exit (`E0836`,
        `E0835`):** the awaiting function needs the same `⇥ E`.

## Grammar

```ebnf
failable_promissum_type ::= IDENTIFIER '<' type_annotation alternate_exit_clause '>'
callable_posture ::= ('async' 'generator'?) | 'generator'
```

## Example

```fab
import from "norma:console"

fn pass_failable(promise<int ⇥ string> pending) → promise<int ⇥ string> {
    return pending
}

fn compute() async → int {
    return 7
}

main {
    console.out ⇇ "§\n"("promissum typus notus")
}
```

See also: [`async`](async.md), [`futura`](async.md), [`await`](await.md).

Fetch list: https://faberlang.org/agents/index.md
