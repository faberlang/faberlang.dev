# ratio

Labeled ad-hoc record type: construction, .name access, objectPattern, and holes.

**Term** `ratio` · **Kind** `keyword` · **Category** `type` · **Also** `record`

## Syntax

```
record<label: type, …> { label = value }
```

## Model

A record is a labeled product: a finite map from labels to values, written
`record<g: f32, w: int>`. The labels are the only way to reach a field,
so unlike a tuple there is no positional access, and the order in which the
labels are written does not matter. Construction supplies every label with a
compile-time fact, `{ g = 1.0, w = 2 }`. Fields are read as
`point.g`, destructured by label with `let {g, w} ← point`, and
`rest` binds the unbound labels as a smaller record. A hole,
`record<g: _, w: int>`, is solved from the construction witness, and a
union element is a binary cup, `record<g: string ∪ none>`. The type head
is spelled in the file's own locale: `record` in English, and the Latin
`ratio` only in a Latin file.

## Recommended Patterns

  - Use a record for an ad-hoc result whose fields are read by name:
        `record<loss: f32, steps: int>`.
  - Destructure by label and keep the rest:
        `let {loss, rest leftover} ← metrics`.
  - Move to a `class` when the shape needs methods or a name.

## Common Mistakes

  - **Reaching for a position (`E1169`, `E0141`):**
        `point[0]` and `point.0` are refused; a record has
        labels only.
  - **Leaving a label unlabeled (`E0215`):**
        `record<f32>` needs `label: type`.
  - **Omitting or inventing a label (`E0540`,
        `E0511`):** a missing required field, or a field the type does
        not declare, such as `point.zzz`.
  - **Using the Latin head in an English file (`E0438`):**
        `ratio<g: f32>` is not declared on this reader surface.
  - **Assigning to a field (`E1500`):** fields of a record
        are immutable.

## Grammar

```ebnf
ratio_type ::= 'record' '<' ('*' | labeled_type_argument (',' labeled_type_argument)*) '>'
```

## Example

```fab
import from "norma:console"

main {
    let record<g: f32, w: int> point ← record<g: f32, w: int> { g = 1.0, w = 2 }
    console.out ⇇ "§\n"(point.g)
    console.out ⇇ "§\n"(point.w)

    let record<g: _, w: int> hole ← record<g: f32, w: int> { g = 1.0, w = 2 }
    console.out ⇇ "§\n"(hole.g + 0.0)
    console.out ⇇ "§\n"(hole.w)

    let record<g: string ∪ none> cup ← record<g: string ∪ none> { g = "x" }
    console.out ⇇ "§\n"(cup.g)

    let {g, w} ← point
    console.out ⇇ "§\n"(g)
    console.out ⇇ "§\n"(w)

    let record<loss: f32, steps: int> metrics ← record<loss: f32, steps: int> { loss = 3.0, steps = 4 }
    let {loss, rest leftover} ← metrics
    console.out ⇇ "§\n"(loss)
    console.out ⇇ "§\n"(leftover.steps)
}
```

See also: [`class`](class.md), [`rest`](rest.md), [`tuple`](tuple.md).

Fetch list: https://faberlang.org/agents/index.md
