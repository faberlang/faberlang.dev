# capture

Marks a closure or function type as capturing outer bindings.

**Term** `capture` · **Kind** `modifier` · **Category** `function`

## Syntax

```
(<params>) capture → <type>
```

## Model

A closure is code together with an environment. `capture` (Latin
`captura`) states that the environment is not empty: the closure, or
the function type, may read and write bindings of the enclosing scope. Without
it a closure is closed, with no free variables. The qualifier is part of the
type, so it orders the types: a capture-free function can stand where a
`capture` function is expected, as `add_one` does for
`apply`, but a capturing closure cannot stand where a capture-free
one is expected.

## Recommended Patterns

  - Write `capture` on the literal and on its function type when the
        body uses outer bindings: `(int) capture → int`.
  - Ask for `capture` in a parameter type only when the callee
        needs to accept closures that capture; named top-level functions are
        accepted there too.
  - Prefer passing the value as a parameter over capturing it when that
        keeps the closure closed.

## Common Mistakes

  - **Reading an outer binding without the qualifier
        (`E0887`):** a closure that mentions an enclosing local needs
        `capture`.
  - **Storing a capturing closure in a capture-free type
        (`E0877`):** the qualifier must be written on the type too.
  - **Writing it on a declaration (`E1795`):** `capture`
        belongs to closures and function types, not to a named function or
        method.

## Grammar

```ebnf
callable_purity ::= ('capture' | 'static' | 'readonly' | 'pure')+
function_type ::= '(' type_list? ')' callable_purity? '→' type_annotation alternate_exit_clause?
```

## Example

```fab
import from "norma:console"

fn add_one(int x) pure → int {
    return x + 1
}

fn apply((int) capture → int f, int v) → int {
    return f(v)
}

main {
    let int base ← 10
    let (int) capture → int f ← fn (int x) capture → int ∴ x + base
    console.out ⇇ "§\n"(f(32))
    console.out ⇇ "§\n"(apply(f, 9))
    console.out ⇇ "§\n"(apply(add_one, 9))
}
```

See also: [`pure`](pure.md), [`lambda`](lambda.md).

Fetch list: https://faberlang.org/agents/index.md
