# lambda

Anonymous functions use a lexical block, a single then statement, or an expression body.

**Term** `lambda` · **Section** KEYWORDS

## Syntax

```
fn (<parameters>) [→ <type>] [⇥ <error-type>] { ... } | then <statement> | ∴ <expression>
```

## What this teaches

- Write `fn (...)` (la `fn (...)`), even for no parameters.
- A body is a lexical block, `then` plus a statement, or `∴` plus a value.

## Common mistakes

- `∴` also introduces valued-return bodies for `if`, `while`, and `case`; `then` takes a full statement, so the joints are not generally interchangeable

## Grammar

```
closureExpr :← 'fn' '(' params? ')' ('{' ... '}' | 'then' stmt | '∴' expr)
```

## Expected output

```
Scalar stdout smoke (see body).
```

## Backend

```
Cross-ref: clausa/clausa.fab.
```

## Example

```fab
main {
    let (int) → int dupla ← fn (int x) ∴ x * 2
    print dupla(5)
    let (int, int) → int sum ← fn (int a, int b) → int ∴ a + b
    print sum(2, 3)
}
```

See also: [`∴`](∴.md), [`fn`](fn.md), [`do`](do.md), [`catch`](catch.md), [`yield`](yield.md).

Fetch list: https://faberlang.dev/agents/index.md
