# list<T, size lo ‥ hi>

A length range on a list: growing past the maximum or shrinking below the minimum reports on the error channel, and a range of at least one element is never empty.

**Term** `list<T, size lo ‥ hi>` · **Kind** `operator` · **Category** `list`

## Syntax

```
list<int, [4 ‥ 8]> — lengths 4 to 7; list<int, [1 … ∞]> — never empty
```

## Model

A length range refines the type of a list by the set of lengths it admits:

```text

  `list<T, [lo ‥ hi]>` = {  xs : lo ≤ |xs| < hi  },   
  `list<T, [lo … hi]>` = {  xs : lo ≤ |xs| ≤ hi  },

```

and `∞` removes the upper limit. The familiar forms are the same type:
`list<T>` is `list<T, [0 … ∞]>` and `list<T, [N]>` is
`list<T, [0 … N]>`. Operations that would leave the interval are not
allowed to: `append` past the maximum and `remove_first` or
`remove_last` below the minimum report on the error channel, and the
list keeps its length. A minimum of one or more makes the list never empty, so
`first()` and `last()` return the element itself rather than
`T ∪ none`. The brackets say the range bounds a count; a bare range, as in
`trapping<u8, 0 … 255>`, bounds a value.

## Recommended Patterns

  - Write `list<int, [1 … ∞]>` to state that a list is never empty
        and read its ends without a check.
  - Treat `append` and `remove_*` on a bounded list as
        failable: recover with `do { ... } catch err { ... }` or
        `⊥ default`.
  - Use `list<T, [N]>` for a plain capacity.

## Common Mistakes

  - **Writing a bare count or range (`E0657`):**
        `list<int, 4>` and `list<int, 1 … 8>` need the brackets,
        `list<int, [4]>` and `list<int, [1 … 8]>`.
  - **Building a list outside the range (`E1238`):**
        `let list<int, [1 … 3]> a ← empty` has length zero, below the
        minimum.
  - **Expecting `first()` to be plain on a possibly empty list
        (`E0974`):** with a minimum of zero it returns
        `int ∪ none`.
  - **Writing a range that holds no length (`E0721`):**
        `[8 … 1]` is empty.

## Grammar

```ebnf
type_arguments ::= '<' type_argument (',' type_argument)* '>'
shape_suffix ::= '[' figura_list? ']'
figura_list ::= (figura | range_argument) (',' (figura | range_argument))*
range_argument ::= range_bound range_glyph range_bound
sized_range_argument ::= 'size' range_argument
range_glyph ::= '‥' | '…'
```

## Example

```fab
import from "norma:console"

main {
    mut list<int, [1 … ∞]> xs ← [1, 2, 3]
    console.out ⇇ "§\n"(xs.first())
    console.out ⇇ "§\n"(xs.last())
    console.out ⇇ "§\n"(xs.length())
    xs.append(4)
    console.out ⇇ "§\n"(xs)

    mut list<int, [2 ‥ 5]> ys ← [10, 20]

    do {
        ys.append(30)
        ys.append(40)
        ys.append(50)
        console.out ⇇ "§\n"("unreachable")
    }
    catch err {
        console.out ⇇ "§\n"("full: §"(err))
    }

    console.out ⇇ "§\n"(ys)

    do {
        console.out ⇇ "§\n"(ys.remove_last())
        console.out ⇇ "§\n"(ys.remove_last())
        console.out ⇇ "§\n"(ys.remove_last())
        console.out ⇇ "§\n"("unreachable")
    }
    catch err {
        console.out ⇇ "§\n"("min: §"(err))
    }

    console.out ⇇ "§\n"(ys)

    let list<int> plain ← [7, 8]
    let list<int, [0 … ∞]> open ← plain
    let list<int, [3]> sized ← [1, 2, 3]
    let list<int, [0 … 3]> same ← copy sized
    console.out ⇇ "§\n"(open)
    console.out ⇇ "§\n"(same)
}
```

See also: [`list`](list.md), [`‥`](range-operator.md), [`…`](ellipsis.md), [`trapping<W, lo ‥ hi>`](trapping-w-lo-range-hi.md).

Fetch list: https://faberlang.dev/agents/index.md
