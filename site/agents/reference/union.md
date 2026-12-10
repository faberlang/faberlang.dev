# union

Declares a tagged union with variant payloads.

**Term** `union` · **Kind** `keyword` · **Category** `variant` · **Also** `sum type`

## Syntax

```
union <name> [<type-params>] <block>
```

## Model

A `union` is a tagged sum (coproduct) of its variants:

```text

  S  =  V_1(T_1)  ⊔  ⋅s  ⊔  V_n(T_n),

```

where each variant is a name with a product of named payload fields, and a
unit variant has the empty product. A value carries exactly one tag, and the
tag is the only way to know which fields exist. This is the dual of a
`class`, which is a product: a class has all its fields at once, a union
has the fields of one variant at a time. Consuming a union is case analysis,
so `match` must cover every variant.

## Recommended Patterns

  - Separate variants with commas and write payload fields one per line
        without commas; a unit variant is a bare name, like `Finis`.
  - Build values with `variant Name { field ← value }` and take
        them apart with an exhaustive `match` that binds the payload:
        `case Pulsus let x, y`.
  - Parameterize a union over a type when the payload varies:
        \texttt{union Opt<T> { Some { T value }, Nada }}.

## Common Mistakes

  - **Reading a payload field straight off the union
        (`E0545`):** `s.x` is rejected because `x` is not
        common to every variant; match first.
  - **A match that misses a variant, or names a stranger
        (`E1517` / `E0867`):** every variant must be covered, and
        every arm must name a variant of the union.
  - **Binding the wrong number of payload fields
        (`E1321`):** `case A { }` against a payload variant
        is an arity mismatch.
  - **Reusing a variant name (`E0559` / `E0514`):**
        within one union it is a duplicate, and across unions in scope the bare
        name is ambiguous.

## Grammar

```ebnf
discretio_decl ::= 'union' IDENTIFIER generic_params? '{' union_fields? variant (',' variant)* '}'
variant ::= annotation* IDENTIFIER ('{' variant_fields '}')?
variant_fields ::= (type_annotation IDENTIFIER)*
```

## Example

```fab
import from "norma:console"

union Exitus {
    Bonum {
        string nuntius
    },
    Malum {
        string causa
    }
}

union Actum {
    Pulsus {
        int x
        int y
    },
    Clavis {
        string clavis
    },
    Finis
}

union Figura {
    Rectum {
        int x
        int y
        int latitudo
        int altitudo
    },
    Circulus {
        int cx
        int cy
        int radius
    },
    Punctum {
        int x
        int y
    }
}

main {
    console.out ⇇ "§\n"("discretiones paratae")
}
```

See also: [`enum`](enum.md), [`match`](match.md), [`variant`](variant.md).

Fetch list: https://faberlang.dev/agents/index.md
