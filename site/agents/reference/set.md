# set

Built-in set collection type: membership and the set algebra method surface.

**Term** `set` · **Kind** `keyword` · **Category** `set`

## Syntax

```
set<T> | s.add(x) | s.has(x) | s.union(t) | s.intersection(t) | s.length()
```

## Model

`set<T>` (Latin `copia<T>`) is a finite set: a collection of
distinct values of one type with no order and no positions. Adding a member that
is already present changes nothing, so membership is the only question a set
answers, and the algebra

```text

  A ∪ B,    A ∩ B,    A ∖ B,    A  △  B

```

(`union`, `intersection`, `difference`,
`difference_symmetric`) returns new sets. Because a set promises no
order, convert it to a list and sort before showing it. `length()` is
the member count, and the inclusion glyphs `⊂ ⊆ ⊃ ⊇` compare sets.

## Recommended Patterns

  - Declare it with a destination type,
        `mut set<int> numeri ← empty`, then `add` members.
  - Ask membership with `has(x)` or `x ∈ s`, and remove with
        `delete(x)`, which reports whether the member was there.
  - Use the algebra methods or the inclusion glyphs instead of looping.

## Common Mistakes

  - **Leaving `empty` without a type (`E1339`):**
        `let _ s ← empty` cannot know what the set holds; write
        `mut set<int> s ← empty`.
  - **Indexing a set (`E1169`):** `s[0]` has no meaning,
        since a set has no positions; ask `has(x)`.
  - **Reaching for `contains` or `size()`
        (`E0547`):** the methods are `has(x)` and
        `length()`.
  - **Adding while walking the set (`E1192`):** growing the
        collection a loop is visiting is refused; build into another set.

## Grammar

```ebnf
qualified_type ::= type_head ('.' IDENTIFIER)*
type_arguments ::= '<' type_argument (',' type_argument)* '>'
```

## Example

```fab
import from "norma:console"

main {
    mut set<int> numeri ← empty
    numeri.add(1)
    numeri.add(2)
    numeri.add(3)
    let bool habetduo ← numeri.has(2)
    let bool remotus ← numeri.delete(3)
    let int longitudo ← numeri.length()
    let bool vacuaest ← numeri.is_empty()
    console.out ⇇ "§ § § §\n"(habetduo, remotus, longitudo, vacuaest)
}
```

See also: [`list`](list.md), [`map`](map.md), [`∈`](element-of.md).

Fetch list: https://faberlang.dev/agents/index.md
