# prae

Angle-bracket generic parameters on functions and declarations.

**Term** `prae` · **Kind** `concept` · **Category** `type`

## Syntax

```
fn name<T>(...) | class Name<T, size N>
```

## Model

A generic declaration is one definition quantified over types, so
`fn identity<T>(T value) → T` denotes

```text

  ∀ T.  T → T .

```

The body is checked once with T abstract. It may move, store and return
values of type T, but it cannot assume any operation on them: `value
+ 1` on an unconstrained T is refused. Each call instantiates T from its
arguments, or from explicit ones such as `f<int>(x)`, and is checked at
that type.

The angle-bracket list is ordered by kind: type parameters first, then
`size N` parameters (compile-time naturals, `magnitudo` in
Latin), then `via` policy parameters. A parameter with a default must be
followed only by parameters that also have one.

## Recommended Patterns

  - Name the parameter in the declaration and let the arguments decide it:
        `fn first<T>(list<T> items) → T ∪ none`.
  - Add a size parameter after the types when a bounded shape is part of
        the contract: `fn first<T, size N>(list<T, [N]> items)`.
  - Write explicit arguments only where nothing infers them, for example a
        result-only parameter: `make<string>()`.

## Common Mistakes

  - **Using an operation the parameter does not promise
        (`E1208`):** `value + 1` on a bare `T`. Constrain
        the parameter with a family such as `float F` or
        `signed I`, or take a concrete type.
  - **Misordering the list (`E0337`, `E0332`):**
        `<size N, T>` puts a size before a type, and
        `<T = int, U>` leaves a defaulted parameter before a plain one.
  - **Forgetting to declare the parameter (`E0528`):**
        `fn f(T v)` without `<T>` names an unknown type.
  - **Miscounting arguments (`E1324`, `E1332`):**
        `f<int, string>(1)` supplies more type arguments than declared,
        and a size that no argument or result fixes cannot be inferred.
  - **Writing the old prefix form:** `prae typus T` is gone;
        it is a parse error (`E0174`).

## Grammar

```ebnf
generic_params ::= '<' (type_param_list (',' size_param_list)? (',' policy_param_list)? | size_param_list (',' policy_param_list)? | policy_param_list) '>'
type_param_list ::= generic_param (',' generic_param)*
generic_param ::= float_param | decimal_param | signed_param | unsigned_param | bits_param | word_param | page_param | IDENTIFIER generic_bound? generic_type_default?
size_param_list ::= size_param (',' size_param)*
size_param ::= 'size' IDENTIFIER generic_size_default?
```

## Example

```fab
fn identitas<T>(T value) → T {
    return value
}

fn primum<T>(list<T> res) → T ∪ none {
    return res.first()
}
```

See also: [`type`](type.md), [`fn`](fn.md).

Fetch list: https://faberlang.org/agents/index.md
