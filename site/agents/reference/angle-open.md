# <

Delimit type arguments and generic parameters.

**Term** `<` · **Kind** `keyword` · **Category** `type`

## Syntax

```
list<signed> | fn f<T>(T x) → T
```

## Usage

Use `<` and `>` around a generic parameter list or its arguments. For comparisons use `≺` and `≻`. In `list<signed>`, the inner type identifies the element type.

## Grammar

```ebnf
typus_decl ::= 'type' IDENTIFIER generic_params? '=' type_annotation
concrete_type ::= intersection_type ('∪' intersection_type)*
type_arguments ::= '<' type_argument (',' type_argument)* '>'
```

## Example

```fab
main {
    let list<signed> values ← [1, 2]
    assert values[0] ≺ values[1]
}
```

See also: [`class`](class.md), [`interface`](interface.md), [`object`](object.md), [`∪`](cup.md).

Fetch list: https://faberlang.org/agents/index.md
