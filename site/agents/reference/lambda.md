# lambda

Anonymous functions use a lexical block, a single then statement, or an expression body.

**Term** `lambda` · **Kind** `keyword` · **Category** `function`

## Syntax

```
fn (<parameters>) [→ <type>] [⇥ <error-type>] { ... } | then <statement> | ∴ <expression>
```

## Model

A closure is an anonymous function value, λ x.  e : A → R, written
`fn (A x) ∴ e`. A closure that reads a binding from an enclosing scope
is a pair of code and captured environment, and Faber makes that visible: the
environment is empty unless the closure is marked `capture`. Three body
forms exist: a lexical block `{ ... }`, `then` followed by one
statement, and `∴` followed by one expression, as in the example.

## Recommended Patterns

  - Use the `∴` form for a one-expression body, and a block when
        the body needs statements:
        `fn (int x) { return x * 2 }`.
  - Write `capture` on both the literal and its function type when
        the body reads outer bindings:
        `let (int) capture → int add ← fn (int x) capture ∴ x + base`.
  - Give a function-typed parameter its signature,
        `fn apply((int) → int g, int v)`, and pass the closure
        directly at the call.

## Common Mistakes

  - **Reading an outer binding without `capture`
        (`E0887`):** a closure is closed by default.
  - **Wrapping the body in `do` after `∴`
        (`E1861`):** `∴ do { ... }` is retired; use a block
        body.
  - **Arrow forms from other languages (`E0119` /
        `E0208`):** `fn (int x) -> x * 2` and
        `(int x) => x * 2` are not closures.
  - **Calling with the wrong shape (`E1323` /
        `E0825`):** a closure call is checked against its function
        type, arity and argument types alike.

## Grammar

```ebnf
clausura_expr ::= compact_clausura_expr | clausura_legacy_expr
compact_clausura_expr ::= clausura_signature clausura_joint (expression | fac_block)
clausura_signature ::= (clausura_param | '(' clausura_params? ')') callable_purity? return_clause? alternate_exit_clause?
clausura_joint ::= '∴'
```

## Example

```fab
import from "norma:console"

main {
    let (int) → int dupla ← fn (int x) ∴ x * 2
    console.out ⇇ "§\n"(dupla(5))
    let (int, int) → int summa ← fn (int a, int b) → int ∴ a + b
    console.out ⇇ "§\n"(summa(2, 3))
}
```

See also: [`∴`](therefore.md), [`fn`](fn.md), [`do`](do.md), [`catch`](catch.md), [`yield`](yield.md).

Fetch list: https://faberlang.dev/agents/index.md
