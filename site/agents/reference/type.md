# type

Declares a type alias.

**Term** `type` · **Kind** `keyword` · **Category** `type`

## Syntax

```
type <name> = <type>
```

## Model

`type N = T` is a definition: it gives a new name to an existing type
expression, $`N :\equiv T`$, and the two are interchangeable everywhere. The alias
is transparent, so `type Meters = signed` and `type Feet = signed` are
the same type, and the checker will not stop one being passed for the other.
These examples choose `signed` for values that can be negative; use
`unsigned` when the domain is nonnegative. A nominal type needs a `class`. An alias may take parameters,
`type Pair<T> = tuple<T, T>`, and angle brackets instantiate any generic
type. The union `A ∪ B` is a type whose values are those of either side,
and `T ∪ none` is the nullable form. `object` (Latin
`objectum`) is another spelling of the `unknown` type and carries
the same warning (`W0023`).

## Recommended Patterns

- Shorten a long type once: `type Index = map<string, signed>`.
- Name a nullable shape: `type NomenOptivum = string ∪ none`.
- Parameterize an alias when the shape repeats over a type:
  `type Pair<T> = tuple<T, T>`.

## Common Mistakes

- **Expecting a distinct type:** two aliases of `signed`
  convert silently; use a `class` for a nominal type.
- **Using the wrong operator (`E0255`):**
  `type Meters ← signed`; an alias is a fact and takes `=`.
- **Giving the wrong number of arguments (`E1700`):**
  `Pair` or `Pair<signed, signed>` for a one-parameter alias.
- **Defining a cycle or a repeat (`E0581`,
  `E0559`):** `type Loop = Loop`, or two aliases with one
  name.
- **Using `null` as a type (`E0427`):**
  `string ∪ null`; the absent member is `none`.
- **Calling the alias like a constructor (`E0505`):**
  `Meters(5)`; an alias names a type, not a value.

## Grammar

```ebnf
typus_decl ::= 'type' IDENTIFIER generic_params? '=' type_annotation
concrete_type ::= intersection_type ('∪' intersection_type)*
type_arguments ::= '<' type_argument (',' type_argument)* '>'
```

## Example

```fab
import from "norma:console"

type Signum = signed

type Cognomen = string

type Viget = bool

type Nomina = list<string>

type Puncta = list<signed>

type Index = map<string, signed>

type NomenOptivum = string ∪ none

main {
    let Signum signum ← 42
    let Cognomen cognomen ← "Marcus"
    let Viget viget ← true
    console.out ⇇ "§\n"(signum)
    console.out ⇇ "§\n"(cognomen)
    console.out ⇇ "§\n"(viget)

    let Nomina sodales ← ["Gaius", "Lucius", "Titus"]
    console.out ⇇ "§\n"(sodales)
    let Puncta puncta ← [100, 95, 87]
    console.out ⇇ "§\n"(puncta)
}
```

See also: [`class`](class.md), [`interface`](interface.md), [`object`](object.md), [`∪`](cup.md).

Fetch list: https://faberlang.org/agents/index.md
