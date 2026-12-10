# rest

Collects remaining parameters, operands, or extracted fields.

**Term** `rest` · **Kind** `keyword` · **Category** `function`

## Syntax

```
rest <type> <name>
```

## Model

`rest` names a remainder: what is left of a value once the listed
components are taken away. In a list pattern, `[first, rest tail]`
binds tail = (x_2, …, x_n); in a field extraction or object
pattern it binds the fields not named, as a record; as a CLI operand it
collects the trailing operands into a list. It is always the last component,
and there is at most one. The word also parses before a parameter type, but a
function declared `rest list<int> xs` is not variadic: it takes one
list argument, exactly as the example below does with a plain
`list<int>` parameter.

## Recommended Patterns

  - Split a head from its tail with
        `let [first, rest tail] ← xs`, or keep the leftover fields with
        `from p let name, rest others`.
  - Collect trailing command-line operands with
        `@ operand { rest = true, type = string, binding = files }`.
  - To give a function many values, pass one list explicitly:
        `summa([1, 2, 3, 4])`.

## Common Mistakes

  - **Expecting variadic calls (`E1323`):**
        `summa(1, 2, 3)` against a list parameter has the wrong number
        of arguments; write the list.
  - **Writing two rest names in one pattern (`E0131`), or one
        that is not last (`E0175`).**
  - **Misplacing a rest operand (`E0814` /
        `E0812` / `E0795`):** it must be the final operand, and a
        program has only one.

## Grammar

```ebnf
parameter ::= 'rest'? 'axis'? type_annotation name_slot ('as' IDENTIFIER)? ('coalesce' expression)?
array_pattern_element ::= '?' | 'rest'? name_slot
pattern_property ::= 'rest'? IDENTIFIER ('as' IDENTIFIER)?
ceteri_field ::= 'rest' IDENTIFIER
```

## Example

```fab
import from "norma:console"

fn summa(list<int> numeri) → int {
    return numeri.reduce(fn (int acc, int n) capture ∴ acc + n, 0)
}

main {
    console.out ⇇ "§\n"(summa([1, 2, 3, 4]))
}
```

See also: [`fn`](fn.md), [`operand`](operand.md), [`from`](from.md).

Fetch list: https://faberlang.dev/agents/index.md
