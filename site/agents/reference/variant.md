# variant

Constructs a tagged union variant.

**Term** `variant` · **Kind** `keyword` · **Category** `class`

## Syntax

```
variant <variant> [{ <field> ← <expr>, ... }] [∷ <type>]
```

## Model

For a union $`S = V_1(\vec{T}_1) \sqcup \cdots \sqcup V_n(\vec{T}_n)`$, each
variant is an injection $`\iota_i : \vec{T}_i \to S`$ into the sum.
`variant Name { f ← v }` applies $`\iota_i`$: it builds the value tagged
$`V_i`$ from the payload fields, and a unit variant is the injection of the empty
product, written `variant Name`. The optional `∷ S` ascribes the
union type; when the destination is already annotated, it is redundant and the
checker says so (`W0018`), as it does for the example below.

## Recommended Patterns

- Let the annotated destination supply the type:
  `let Nuntius e ← variant Pulsus { x ← 100, y ← 200 }`.
- Qualify the variant with its union, `variant Nuntius.Finis`, when
  two unions in scope would otherwise share a variant name.
- Supply exactly the declared payload fields, and none for a unit
  variant.

## Common Mistakes

- **Wrong payload (`E0551` / `E1323` /
  `E0825`):** a field name the variant does not declare, a
  missing payload, a payload on a unit variant, or a field of the wrong
  type is rejected.
- **Naming a variant the union lacks (`E0512` /
  `E0772`).**
- **Sharing a bare variant name across unions
  (`E0514`):** the name is ambiguous, even with `∷`; qualify
  it.
- **Constructing like an enum member (`E0522`):**
  `Nuntius.Pulsus { ... }` without `variant` is not a
  construction.

## Grammar

```ebnf
finge_expr ::= 'variant' qualified_ident ('{' field_list? '}')? ('∷' type_annotation)?
```

## Example

```fab
import from "norma:console"

union Condicio {
    Agens,
    Iners,
    Pendens
}

union Nuntius {
    Pulsus {
        signed x
        signed y
    },
    Clavis {
        string clavis
    },
    Finis
}

union Responsum {
    Bonum {
        string nuntius
    },
    Malum {
        string causa
    }
}

main {
    let Condicio s1 ← variant Agens
    let Condicio s2 ← variant Pendens

    let Nuntius e1 ← variant Pulsus { x ← 100, y ← 200 }
    let Nuntius e2 ← variant Clavis { clavis ← "intro" }
    let Nuntius e3 ← variant Finis

    let Responsum r1 ← variant Bonum { nuntius ← "opus perfectum" }
    let Responsum r2 ← variant Malum { causa ← "opus fractum" }
    console.out ⇇ "§ § § § § § §\n"(s1, s2, e1, e2, e3, r1, r2)
}
```

See also: [`union`](union.md).

Fetch list: https://faberlang.org/agents/index.md
