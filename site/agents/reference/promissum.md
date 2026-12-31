# promissum

Promise-like result type associated with async finite functions.

**Term** `promissum` · **Kind** `keyword` · **Category** `async` · **Also** `promise`

## Syntax

```
async<T> | async<T ⇥ E>
```

## Model

`async<T>` (Latin `fiet<T>`) is the type of a value that
will exist later: the result of calling a function marked `async`
(Latin `fiet`). A failable one, `async<T ⇥ E>`, is the same
delay for the two-exit result of a body that can fail, the coproduct
$`T \sqcup E`$ arriving later. The type exists so that the wait is visible in
signatures: a promise can be stored, passed and returned like any value, and it
is turned back into $`T`$ only by an await form.

## Recommended Patterns

- Name the type where a promise crosses a boundary, for example a
  parameter or return of type `async<signed ⇥ string>`.
- Hold a call’s result as `let _ p ← f()` and settle it later
  with `let T x ↢ p`.
- Prefer an `async → T` function to a hand-written promise type;
  the compiler gives the call the `async<T>` type itself.

## Common Mistakes

- **Using a promise as the value (`E0877`):**
  `let signed c ← two()` stores a `async<signed>` in a
  `signed`; await it first.
- **Storing a failable promise as an infallible one
  (`E0877`):** `let async<signed> p ← f()` loses the
  `⇥ string` channel.
- **Dropping a failable promise (`E1820`):**
  `let async<signed ⇥ string> ? ← f()` is refused; await, return
  or pass it on.
- **Awaiting it with no matching exit (`E0836`,
  `E0835`):** the awaiting function needs the same `⇥ E`.

## Grammar

```ebnf
failable_promissum_type ::= 'async' '<' type_annotation alternate_exit_clause '>'
callable_posture ::= 'async' | 'generator' | 'stream'
```

## Example

```fab
import from "norma:console"

@ public
fn pass_failable(async<signed ⇥ string> pending) → async<signed ⇥ string> {
    return pending
}

@ public
fn compute() async → signed {
    return 7
}

main {
    console.out ⇇ "§\n"("promissum typus notus")
}
```

See also: [`async`](async.md), [`futura`](async.md), [`await`](await.md).

Fetch list: https://faberlang.org/agents/index.md
