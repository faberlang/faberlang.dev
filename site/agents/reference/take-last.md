# take_last

Marks a test for metered or measured execution.

**Term** `take_last` · **Kind** `type` · **Category** `testing`

## Syntax

```
bench
```

## Model

A list is a finite sequence, and reading it by position is a partial
function: `first`, `last` and `get(i)` have no value on an
empty list or an index past the end. Faber makes each total by widening the
codomain to `T ∪ none`, so the empty case is a value the type forces
you to handle rather than a trap. `length`, `is_empty` and
`contains` are total. `take(n)` and `take_last(n)`
return the first or last n elements as a new list.

This entry is indexed under `bench`, `first` and
`take_last`, but the program below only reads lists. `bench` is
a test modifier, written `test "name" bench { ... }`, that
`faber test` refuses to run: benchmarks are not executed.

## Recommended Patterns

  - Give the read a default with `coalesce`, as in
        `res.get(2) coalesce 0`.
  - Narrow before using the value:
        `if x ⊭ none { ... }` makes `x` a plain `int`
        inside the block.
  - Ask `is_empty()` or `contains(x)` for yes/no questions
        instead of comparing `length()` or scanning by hand.

## Common Mistakes

  - **Storing a read in a plain `int` (`E0974`):**
        `let int a ← res.first()` is refused because the value may be
        `none`.
  - **Comparing with `none` (`E0409`):**
        `none` names the null type, not the null value; write
        `null`.
  - **Using a Latin spelling in an English file
        (`E0547`):** `res.primus()` is an unknown method; the
        English spelling is `res.first()`.
  - **Indexing past the end:** `res[7]` aborts at run time
        with an index-out-of-bounds error (`ERR019`), while
        `res.get(7)` yields `none`.

## Grammar

```ebnf
member_suffix ::= '.' IDENTIFIER | '[' expression ']'
```

## Example

```fab
import from "norma:console"

main {
    let list<int> res ← [1, 2, 3, 4, 5] ∷ list<int>
    let int ∪ none primus ← res.first()
    let int ∪ none ultimus ← res.last()
    let int ∪ none tertius ← res.get(2)
    let int longitudo ← res.length()
    let bool vacuaest ← res.is_empty()
    let bool habettres ← res.contains(3)
    console.out ⇇ "§ § §\n"(primus, ultimus, tertius)
    console.out ⇇ "§ § §\n"(longitudo, vacuaest, habettres)
}
```

See also: [`timeout`](timeout.md), [`first`](first.md), [`take_last`](take-last.md).

Fetch list: https://faberlang.dev/agents/index.md
