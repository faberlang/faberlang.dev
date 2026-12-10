# tuple

Labeled `tuple` elements: type args, construction, member access, objectPattern, and holes.

**Term** `tuple` · **Kind** `keyword` · **Category** `literal`

## Syntax

```
tuple<gx: A, B>
```

## Model

A tuple type is a finite product A_1 × ⋅s × A_n with one
projection \pi_i per position. A label names a projection without changing the
type: `tuple<gx: string, gw: int>` and `tuple<string, int>` are
the same product, labels are erased from identity, and assignment works in both
directions. With a label, `pair.gx` is `pair[0]`, the object
pattern `let {gx, gw} ← pair` binds by label, and `rest` takes
the elements not bound by name as a smaller tuple. Labels and unlabeled slots
mix freely, and the hole `_` is solved from the construction witness,
so `tuple<f32, _>` accepts a `tuple<f32, int>` value. A union
element is written as a binary cup, `tuple<f32, string ∪ none>`.

## Recommended Patterns

  - Label the elements of a result that callers unpack by name:
        `tuple<loss: f32, steps: int>`.
  - Destructure by label and keep the remainder:
        `let {loss, rest leftover} ← metrics`.
  - Use an unlabeled tuple for a short anonymous pair and index it.

## Common Mistakes

  - **Writing `pair.0` (`E0141`):** positions are read
        with `pair[0]`; a member name must be an identifier.
  - **Naming a label that is not there (`E0777`):**
        `pair.other`, or a by-label pattern against an unlabeled tuple.
  - **Repeating a label (`E0132`):**
        `tuple<gx: f32, gx: int>`.
  - **Putting `∪` in an element slot (`E0651`):**
        `tuple<f32, ∪>` is refused; the union is a binary cup.
  - **Supplying the wrong number of elements (`E1319`):**
        a three-element literal for a two-element tuple type; reading past the
        end of one is `E1082`.

## Grammar

```ebnf
iuncta_expr ::= 'tuple' type_arguments '[' argument_list? ']'
labeled_type_argument ::= IDENTIFIER ':' type_annotation
```

## Example

```fab
import from "norma:console"

main {
    let tuple<gx: string, gw: int> pair ← tuple<gx: string, gw: int> ["salve", 42]
    console.out ⇇ "§\n"(pair.gx)
    console.out ⇇ "§\n"(pair.gw)
    console.out ⇇ "§\n"(pair[0])

    let tuple<gx: string, int> mixed ← tuple<gx: string, int> ["mundus", 7]
    console.out ⇇ "§\n"(mixed.gx)
    console.out ⇇ "§\n"(mixed[1])

    let tuple<f32, _> hole ← tuple<f32, int> [1.0, 2]
    console.out ⇇ "§\n"(hole[1])

    let tuple<loss: _, int> labeled_hole ← tuple<f32, int> [1.0, 3]
    console.out ⇇ "§\n"(labeled_hole.loss)
    console.out ⇇ "§\n"(labeled_hole[1])

    let tuple<f32, string ∪ none> cup ← tuple<f32, string ∪ none> [1.0, "x"]
    console.out ⇇ "§\n"(cup[1])

    let {gx, gw} ← pair
    console.out ⇇ "§\n"(gx)
    console.out ⇇ "§\n"(gw)

    let tuple<loss: f32, steps: int> metrics ← tuple<loss: f32, steps: int> [1.0, 4]
    let {loss, rest leftover} ← metrics
    console.out ⇇ "§\n"(loss)
    console.out ⇇ "§\n"(leftover[0])

    let tuple<string, int> plain ← pair
    console.out ⇇ "§\n"(plain[1])
}
```

See also: [`list`](list.md), [`rest`](rest.md), [`∪`](cup.md).

Fetch list: https://faberlang.dev/agents/index.md
