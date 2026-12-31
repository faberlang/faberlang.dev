# object

An alternative spelling of `unknown` that triggers W0023 when explicitly annotated.

**Term** `object` · **Kind** `keyword` · **Category** `type`

## Syntax

```
object
```

## Usage

A binding with an unknown type loses static information. Prefer a concrete type or a finite union. If the compiler can determine the type from the initializer, write `let _`. The examples below use type aliases to retain static information.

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

See also: [`class`](class.md), [`interface`](interface.md), [`∪`](cup.md).

Fetch list: https://faberlang.org/agents/index.md
