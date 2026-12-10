# list

Built-in ordered list type: literals, indexed access, and the collection method surface.

**Term** `list` · **Kind** `keyword` · **Category** `list` · **Also** `array`, `join`, `remove_at`

## Syntax

```
list<T> | [<element>, …] | xs.append(x) | xs.length() | xs[i] | xs.slice(from, to)
```

## Model

`list<T>` (Latin `lista<T>`) is a finite sequence: a function
i ↦ x_i from the positions {0, 1, …, n-1} into T. Order and
repeated values are part of the value, `length()` is n, and
`xs[i]` is defined only for 0 ≤ i < n; outside that domain the run
ends. An unbounded list is an aliasing container: `mut b ← a` shares the
storage with `a`, while `copy a` makes an independent list. The
literal `[a, b, c]` builds a list, and `spread` splices another
list into it.

## Recommended Patterns

  - Give the destination its type: `let list<int> xs ← [1, 2, 3]`,
        or `let list<int> v ← empty` for an empty list.
  - Choose the read by what a missing position means: `xs[i]` when
        the index is known to be valid, `xs.get(i)` for
        `T ∪ none`, `xs.at(i)` to report on the error channel.
  - Declare the list `mut` before calling `append`,
        `insert`, `remove_first` and the other mutators.

## Common Mistakes

  - **Leaving the element type unknown (`E1339`,
        `E1371`):** `let _ xs ← empty` and
        `let _ xs ← []` give the compiler nothing to infer from.
  - **Mutating a `let` list (`E1503`):**
        `xs.append(3)` needs `mut xs`.
  - **Using another language's names (`E0547`,
        `E0535`):** `xs.size()` and `xs.remove_at(0)` are
        unknown methods, and `xs.length` without parentheses is refused
        because `length` is a method.
  - **Reading past the end:** `xs[5]` on a three-element list
        ends the run; use `get` or `at` when the index is not
        proven.

## Grammar

```ebnf
array_literal ::= '[' array_element_list? ']'
qualified_type ::= type_head ('.' IDENTIFIER)*
type_arguments ::= '<' type_argument (',' type_argument)* '>'
```

## Example

```fab
import from "norma:console"

main {
    let list<int> vacuares ← empty
    let _ numeri ← [1, 2, 3, 4, 5]
    let _ nomina ← ["Marcus", "Julia", "Gaius"]
    let _ vexilla ← [true, false, true]
    let _ matrix ← [[1, 2], [3, 4], [5, 6]]
    let list<int> primum ← [1, 2, 3]
    let list<int> secundum ← [4, 5, 6]
    let _ coniuncta ← [spread primum, spread secundum]
    let _ aucta ← [0, spread primum, 99]
    console.out ⇇ "§\n"(vacuares.length())
    console.out ⇇ "§\n"(numeri.length())
    console.out ⇇ "§\n"(numeri[0])
    console.out ⇇ "§\n"(numeri[4])
    console.out ⇇ "§\n"(nomina.length())
    console.out ⇇ "§\n"(nomina[1])
    console.out ⇇ "§\n"(vexilla[0])
    console.out ⇇ "§\n"(vexilla[2])
    console.out ⇇ "§\n"(matrix.length())
    console.out ⇇ "§\n"(matrix[1][0])
    console.out ⇇ "§\n"(coniuncta.length())
    console.out ⇇ "§\n"(aucta.length())
    console.out ⇇ "§\n"(aucta[0])
    console.out ⇇ "§\n"(aucta[4])
}
```

See also: [`map`](map.md), [`set`](set.md), [`∷`](ascription.md), [`for`](for.md).

Fetch list: https://faberlang.org/agents/index.md
