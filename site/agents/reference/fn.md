# fn

Declares a named function or method.

**Term** `fn` · **Kind** `keyword` · **Category** `function` · **Also** `function`

## Syntax

```
fn <name>(<params>) [modifiers] [→ <type>] [⇥ <error-type>] <block>
```

## Model

A function is a map f : A_1 × ⋅s × A_n → R from its
parameters to its result, written type first:
`fn duplica(int n) → int`. A second exit adds an error channel,
f : A → R ⊎ E, spelled `⇥ E`. The signature is the whole
contract: every call is checked against its arity and argument types, and the
body against its result type. Functions are declared at the top level of a
module; the program starts in `main`.

## Recommended Patterns

  - Write parameters type first and give the result after `→`; an
        effect-only function states `→ void` or omits the arrow.
  - Return with `return`, and report failure on the second exit with
        `⇥ E` instead of encoding it in the result.
  - Keep functions small and name them for what they compute; call them
        from `main`.

## Common Mistakes

  - **Carrying over another language's signature
        (`E0327` / `E1867`):** `fn f(int a) -> int { }`
        leaves the function without a body, and `a: int` puts the type
        after the name.
  - **A result that does not match (`E1513` /
        `E1040` / `E1512`):** returning a value from a function
        with no `→ T`, returning the wrong type, or leaving a path with
        no `return`.
  - **A call that does not match (`E1323` /
        `E0825`):** the wrong number of arguments, or an argument of the
        wrong type.
  - **Redeclaring a name (`E0559`):** there is no overloading
        by parameter type; two functions cannot share a name.

## Grammar

```ebnf
functio_decl ::= 'fn' IDENTIFIER generic_params? '(' param_list ')' func_modifier* callable_posture? return_clause? alternate_exit_clause? statement_body
param_list ::= (parameter (',' parameter)*)?
parameter ::= 'rest'? 'axis'? type_annotation name_slot ('as' IDENTIFIER)? ('coalesce' expression)?
return_clause ::= '→' type_annotation
```

## Example

```fab
import from "norma:console"

fn saluta() → void {
    console.out ⇇ "§\n"("Salve, Mundus!")
}

fn dic(string verbum) → void {
    console.out ⇇ "§\n"(verbum)
}

fn nomen() → string {
    return "Marcus Aurelius"
}

fn duplica(int n) → int {
    return n * 2
}

main {
    saluta()
    dic("Bonum diem!")
    let string rex ← nomen()
    console.out ⇇ "§\n"(rex)
    console.out ⇇ "§\n"(duplica(21))
}
```

See also: [`→`](arrow.md), [`⇥`](exit-arrow.md), [`return`](return.md), [`optional`](optional.md), [`rest`](rest.md), [`prae`](prae.md), [`futura`](async.md), [`cursor`](cursor.md).

Fetch list: https://faberlang.org/agents/index.md
