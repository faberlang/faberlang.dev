# lambda

Anonymous functions use a lexical block, a single then statement, or an expression body.

**Term** `lambda` · **Kind** `keyword` · **Category** `function`

## Syntax

```
fn (<parameters>) [→ <type>] [⇥ <error-type>] { ... } | then <statement> | ∴ <expression>
```

## Model

A closure is an anonymous function value, $`\lambda x.\, e : A \to R`$, written
`fn (A x) ∴ e`. A closure that reads a binding from an enclosing scope
is a pair of code and captured environment, and Faber makes that visible: the
environment is empty unless the closure is marked `capture`. Three body
forms exist: a lexical block `{ ... }`, `then` followed by one
statement, and `∴` followed by one expression, as in the example.

## Recommended Patterns

- Use the `∴` form for a one-expression body, and a block when
  the body needs statements:
  `fn (signed x) { return x * 2 }`.
- Write `capture` on both the literal and its function type when
  the body reads outer bindings:
  `let (signed) capture → signed add ← fn (signed x) capture ∴ x + base`.
- Give a function-typed parameter its signature,
  `fn apply((signed) → signed g, signed v)`, and pass the closure
  directly at the call.

## Common Mistakes

- **Reading an outer binding without `capture`
  (`E0887`):** a closure is closed by default.
- **Wrapping the body in `do` after `∴`
  (`E1861`):** `∴ do { ... }` is retired; use a block
  body.
- **Arrow forms from other languages (`E0119` /
  `E0208`):** `fn (signed x) -> x * 2` and
  `(signed x) => x * 2` are not closures.
- **Calling with the wrong shape (`E1323` /
  `E0825`):** a closure call is checked against its function
  type, arity and argument types alike.

## Grammar

```ebnf
clausura_expr ::= 'fn' '(' clausura_params? ')' callable_purity? return_clause? alternate_exit_clause? statement_body
```

## Example

```fab
import from "norma:console"

main {
    let (signed) → signed dupla ← fn (signed x) ∴ x * 2
    console.out ⇇ "§\n"(dupla(5))
    let (signed, signed) → signed summa ← fn (signed a, signed b) → signed ∴ a + b
    console.out ⇇ "§\n"(summa(2, 3))
}
```

See also: [`∴`](therefore.md), [`fn`](fn.md), [`do`](do.md), [`catch`](catch.md), [`yield`](yield.md).

Fetch list: https://faberlang.org/agents/index.md
