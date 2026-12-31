# first

Reads list elements and prefixes or suffixes.

**Term** `first` · **Kind** `type` · **Category** `list` · **Also** `last`

## Syntax

```
<list>.first(), <list>.last(), <list>.take(n), <list>.take_last(n)
```

## Model

A list is a finite sequence, and reading it by position is a partial
function: `first`, `last` and `get(i)` have no value on an
empty list or an index past the end. Faber makes each total by widening the
codomain to `T ∪ none`, so the empty case is a value the type forces
you to handle rather than a trap. `length`, `is_empty` and
`contains` are total. `take(n)` and `take_last(n)`
return the first or last $`n`$ elements as a new list when $`n`$ is between zero
and the list length, inclusive; out-of-range counts raise an error.

This entry explains `prima` and `ultima`, including list
reads with `first`, `last`, `take` and
`take_last`.

## Recommended Patterns

- Give the read a default with `coalesce`, as in
  `res.get(2) coalesce 0`.
- Narrow before using the value:
  `if x ⊭ none { ... }` makes `x` a plain `signed`
  inside the block.
- Ask `is_empty()` or `contains(x)` for yes/no questions
  instead of comparing `length()` or scanning by hand.

## Common Mistakes

- **Storing a read in a plain `signed` (`E0974`):**
  `let signed a ← res.first()` is refused because the value may be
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
    let list<signed> res ← [1, 2, 3, 4, 5]
    let signed ∪ none primus ← res.first()
    let signed ∪ none ultimus ← res.last()
    let signed ∪ none tertius ← res.get(2)
    let signed longitudo ← res.length()
    let bool vacuaest ← res.is_empty()
    let bool habettres ← res.contains(3)
    console.out ⇇ "§ § §\n"(primus, ultimus, tertius)
    console.out ⇇ "§ § §\n"(longitudo, vacuaest, habettres)
    let _ primaduo ← res.take(2) ⊥ [0]
    let _ ultimaduo ← res.take_last(2)
    console.out ⇇ "§ §\n"(primaduo, ultimaduo)
}
```

See also: [`list`](list.md), [`bench`](bench.md).

Fetch list: https://faberlang.org/agents/index.md
