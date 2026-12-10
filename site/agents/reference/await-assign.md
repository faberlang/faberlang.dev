# ↢

Awaits a `promise` while initializing an ordinary binding.

**Term** `↢` · **Kind** `operator` · **Category** `async`

## Syntax

```
let T name ↢ future
```

## Model

`↢` binds the result of an await: in `let T x ↢ p` the name
`x` has the resolved type T, while p has type `promise<T>`,
so the glyph is the elimination promise⟨ T⟩ → T built
into a declaration. It is a binding boundary, not an expression operator: it
follows the name in `let` or `mut` (Latin `sit` and
`varia`), or the name hole `?`, and the whole right-hand side is
the promise. It needs an asynchronous context, `async` or
`main async`.

## Recommended Patterns

  - Keep the declaration word and add `↢`:
        `let int x ↢ f()`, or `mut` when the name changes
        later.
  - Let the type be inferred with `let _ x ↢ f()`.
  - Settle a stored promise in a later declaration:
        `let promise<int> p ← f()` then
        `let int x ↢ p`.

## Common Mistakes

  - **Awaiting something that is not a promise
        (`E0834`):** `let int x ↢ simple()` on an ordinary
        call is refused.
  - **Using it outside an asynchronous context
        (`E0833`):** in a plain function the glyph is refused.
  - **Treating it as an operator (`E0397`,
        `E1208`):** a bare `x ↢ f()` is a parse error, and in
        `let int x ↢ f() + 1` the addition is applied to the promise
        before the await.
  - **Destructuring with it (`E0110`):**
        `let [a, b] ↢ p` is refused; destructuring uses `←`.

## Grammar

```ebnf
sit_decl ::= ('let' 'size' name_slot '←' expression) | ('let' type_annotation name_slot (('←' (value_marker? expression | await_rhs)) | (('↤' | '↞') (assignment | await_rhs) via_clause? inline_default?) | ('↢' expression))?)
varia_decl ::= 'mut' type_annotation IDENTIFIER (('←' (value_marker? expression | await_rhs)) | (('↤' | '↞') (assignment | await_rhs) via_clause? inline_default?) | ('↢' expression))?
```

## Example

```fab
import from "norma:console"

fn answer(int value) async → int {
    return value
}

main async {
    let promise<int> pending ← answer(7)
    let int fixed ↢ pending
    mut int counter ↢ answer(8)
    let _ inferred ↢ answer(9)
    counter ← counter + 1
    console.out ⇇ "§\n"(fixed)
    console.out ⇇ "§\n"(counter)
    console.out ⇇ "§\n"(inferred)
}
```

See also: [`let`](let.md), [`mut`](mut.md), [`await`](await.md), [`async`](async.md), [`promise`](promise.md).

Fetch list: https://faberlang.org/agents/index.md
