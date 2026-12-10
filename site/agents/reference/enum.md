# enum

Declares an enumeration.

**Term** `enum` · **Kind** `keyword` · **Category** `variant`

## Syntax

```
enum <name> <block>
```

## Model

An `enum` is a finite set of named constants,
E = {  m_1, …, m_n  }, each with a discriminant in
Z: the declaration order by default, or the number written after
`=`. The members carry no data, which separates an enum from a
`union`, whose variants carry payloads. Members compare by
discriminant, and `c ↦ int` yields it. The reverse, `n ↦ E`,
needs the conversion as well; an enum is never an `int` implicitly.

## Recommended Patterns

  - Name members for what they mean and read them through the enum:
        `Color.rubrum`.
  - Select on an enum with `switch` or `match` and cover
        every member; add `default` only when an open fallback is real.
  - Write explicit discriminants, `pendens = 0`, when the numbers
        are part of a format.

## Common Mistakes

  - **Naming a member that does not exist (`E0512`):**
        `Color.blue` is an unknown member.
  - **Leaving a member uncovered (`E1517`):** a
        `switch` or `match` over an enum without
        `default` must list every member.
  - **Mixing an enum with an integer (`E0877`):**
        `let int n ← c` needs `c ↦ int`.
  - **Expecting a payload on a member:** members hold no fields; use
        a `union` when they must. A repeated member name is
        `E0559`.

## Grammar

```ebnf
ordo_decl ::= 'enum' IDENTIFIER '{' enum_member (',' enum_member)* '}'
enum_member ::= annotation* IDENTIFIER ('=' ('-'? NUMBER | STRING))?
```

## Example

```fab
import from "norma:console"

enum Color {
    rubrum,
    viridis,
    caeruleum
}

enum Condicio {
    pendens = 0,
    actum = 1,
    finitum = 2
}

main {
    let Color color ← Color.rubrum
    let Condicio condicio ← Condicio.actum

    switch color {
        case Color.rubrum {
            console.out ⇇ "§\n"("rubrum")
        }
        case Color.viridis {
            console.out ⇇ "§\n"("viridis")
        }
        case Color.caeruleum {
            console.out ⇇ "§\n"("caeruleum")
        }
    }

    switch condicio {
        case Condicio.pendens {
            console.out ⇇ "§\n"("pendens")
        }
        case Condicio.actum {
            console.out ⇇ "§\n"("actum")
        }
        case Condicio.finitum {
            console.out ⇇ "§\n"("finitum")
        }
    }
}
```

See also: [`union`](union.md).

Fetch list: https://faberlang.org/agents/index.md
