# errors

Marks a function parameter or binding as carrying an error value.

**Term** `errors` · **Kind** `keyword` · **Category** `function`

## Syntax

```
fn <name>(...) errors <ident> → <type>
```

## Model

`errors NAME` is a legacy function modifier, and it does not declare an
error channel. A failable function has two exits,
f : A → R ⊎ E, and the second one is spelled `⇥ E` in the
signature. The modifier only introduces a local: `NAME` is a fresh
writable binding of type `unknown` that starts out as `none`. In
the example, `errors string` therefore binds a local called
`string`; it is not a type.

## Recommended Patterns

  - Declare failure with `→ R ⇥ E`, and handle it at the call with
        `⊥ default`, `do { ... } catch err { ... }`, or
        `trap { ... }`.
  - Treat `errors NAME` as historical: it is kept for syntax
        coverage and old code, and new code does not need it.

## Common Mistakes

  - **Reading the word after `errors` as a type
        (`W0023`):** it is a name, and the checker warns that an
        explicit `unknown` annotation disables precise checking.
  - **Using the local as a typed value (`E0900`):**
        `let int x ← e` fails because `e` is `unknown`.
  - **Expecting callers to be forced to handle it
        (`E1137`):** only a `⇥ E` signature makes a call
        failable; `errors NAME` does not.
  - **Confusing it with `⊥`:** `⊥` gives an inline
        default to a failable call or conversion and has nothing to do with
        this modifier.

## Grammar

```ebnf
func_modifier ::= 'args' IDENTIFIER | 'errors' IDENTIFIER | 'exit' (IDENTIFIER | NATURAL) | 'static' | 'readonly' | 'throws' | 'options' IDENTIFIER | 'pure'
```

## Example

```fab
fn parse(string raw) errors string → int {
    return 0
}
```

See also: [`⇥`](exit-arrow.md), [`catch`](catch.md), [`throw`](throw.md).

Fetch list: https://faberlang.dev/agents/index.md
