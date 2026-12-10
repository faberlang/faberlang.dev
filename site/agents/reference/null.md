# null

Null literal and nullable union bindings.

**Term** `null` · **Kind** `literal` · **Category** `literal`

## Syntax

```
none
```

## Model

`null` is the one value of the type `none`, a unit type with a
single inhabitant. A type that may be absent is the sum
T ⊔ {`null`}, written `T ∪ none`. The test
`x ⊨ none` asks which side of the sum a value is on, and
`x ⊭ none` is its negation; after `if x ≢ null` the branch knows
the value is present. `x coalesce d` supplies a default for the absent
side. The two names are never interchangeable: `none` is the type and
`null` is the value.

## Recommended Patterns

  - Declare an optional value with its union:
        `let int ∪ none absent ← null`.
  - Test with `⊨ none` and `⊭ none`, or narrow with
        `≢ null` and use the value in the branch.
  - Supply a default with `x coalesce 7`.

## Common Mistakes

  - **Storing `null` in a plain type (`E0877`):**
        `let int a ← null` needs `int ∪ none`.
  - **Putting the wrong name in the wrong place (`E0409`,
        `E0420`):** `none` is not a value, and `x ⊨ null`
        tests a type against a value.
  - **Using other nullable spellings (`E0428`,
        `E0427`):** `int?` and `int ∪ null` are refused.
  - **Using an optional without a check (`E0539`,
        `E0974`):** `p.x` on a nullable `p`, or storing an
        `int ∪ none` into an `int`.
  - **Writing the retired tests (`E1886`, `E1885`):**
        `is none` and prefix `not` are gone; use `⊨` and
        `⊭`.

## Grammar

```ebnf
literal ::= NUMBER | STRING | ASCII_STRING | BACKTICK_STRING | OCTETI_STRING | 'true' | 'false' | 'null' | '∞' | 'NaN' | 'π'
```

## Example

```fab
import from "norma:console"

fn maybe() → int ∪ none {
    return 42
}

main {
    let int ∪ none absent ← null
    console.out ⇇ "§\n"(absent)
    let bool nihilne ← absent ⊨ none
    console.out ⇇ "§\n"(nihilne)
    console.out ⇇ "§\n"(maybe() ⊭ none)
}
```

See also: [`∪`](cup.md), [`optional`](optional.md), [`none`](none.md).

Fetch list: https://faberlang.org/agents/index.md
