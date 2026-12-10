# ∩

Bounds a type parameter by the intersection of two contracts.

**Term** `∩` · **Kind** `keyword` · **Category** `class`

## Syntax

```
fn <name><T implements <A> ∩ <B>>(…) | class <name> implements <A>, <B> <block>
```

## Model

A bound `T implements A ∩ B` restricts a type parameter to the
intersection of two contracts, T ∈ I(A) ∩ I(B): the
type must implement both. Inside the function the methods of both contracts
are available on a value of type `T`, and nothing else is. The bound is
checked where the function is called, against the concrete argument type.

## Recommended Patterns

  - Bound a generic by the contracts its body really uses:
        `fn both<T implements A ∩ B>(T x)`.
  - Have a class satisfy the intersection by listing both contracts,
        `class C implements A, B`; `A ∩ B` is accepted there too.
  - Prefer one small contract per capability, and combine them with
        `∩` where a function needs several.

## Common Mistakes

  - **Passing a type that satisfies only one contract
        (`E1148`):** the argument must implement every contract in the
        bound.
  - **Calling a method outside the bound (`E0547`):** a
        method that neither contract declares does not exist on `T`.

## Grammar

```ebnf
generic_bound ::= 'implements' contract_ref ('∩' contract_ref)*
contract_ref ::= IDENTIFIER ('<' type_annotation (',' type_annotation)* '>')?
genus_decl ::= 'class' IDENTIFIER generic_params? ('implements' contract_ref ((',' | '∩') contract_ref)*)? '{' genus_member* '}'
```

## Example

```fab
import from "norma:console"

interface A {
    fn a() → int
}

interface B {
    fn b() → int
}

class C implements A, B {
    fn a() → int {
        return 1
    }

    fn b() → int {
        return 2
    }
}

fn both<T implements A ∩ B>(T x) → int {
    return x.a() + x.b()
}

main {
    console.out ⇇ "§\n"(both(C {}))
}
```

See also: [`implements`](implements.md), [`interface`](interface.md).

Fetch list: https://faberlang.dev/agents/index.md
