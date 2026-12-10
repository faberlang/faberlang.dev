# self

Refers to the current instance inside a method.

**Term** `self` · **Kind** `keyword` · **Category** `class` · **Also** `this`

## Syntax

```
self.<member>
```

## Model

A method is a function whose first argument is the instance,
m : C × A → R. `self` names that receiver, so
`self.titulus` is the projection \pi_{titulus}(c) on the
instance the method was called on. The receiver is the only way in: a field is
never in scope by its bare name inside a method.

## Recommended Patterns

  - Reach every field and sibling method through `self`:
        `self.titulus`, `self.numera()`.
  - Change state only through `mut` fields, and call such a method
        on a `mut` value: `self.n ← self.n + 1`.
  - Construct outside the method with a literal,
        `Capsa { titulus ← "prima" }`, then call methods on the
        result.

## Common Mistakes

  - **Using `self` outside a method (`E0615`):** there
        is no receiver in a free function.
  - **Writing `this`, or a bare field name
        (`E0510`):** both are unknown identifiers; the receiver is
        `self`.
  - **Writing a `let` field through `self`
        (`E1500`):** only `mut` fields can be reassigned.
  - **Calling a mutating method on a `let` value
        (`E1503`):** declare the receiver `mut`.

## Grammar

```ebnf
primary ::= IDENTIFIER | literal | regex_literal | 'self' | array_literal | json_literal | typed_constructor | iuncta_expr | ad_expr | clausura_expr | praefixum_expr | scriptum_expr | lege_expr | reducta_expr | carried_reducta_expr | mapa_expr | scan_expr | sort_expr | capta_expr | '(' expression ')'
functio_method_decl ::= 'fn' IDENTIFIER generic_params? '(' param_list ')' func_modifier* callable_posture? return_clause? alternate_exit_clause? statement_body
```

## Example

```fab
import from "norma:console"

class Capsa {
    mut string titulus

    fn narra() → string {
        return "capsa: " + self.titulus
    }
}

main {
    let Capsa capsa ← Capsa { titulus ← "prima" }
    console.out ⇇ "§\n"(capsa.narra())
}
```

See also: [`const`](const.md), [`class`](class.md).

Fetch list: https://faberlang.dev/agents/index.md
