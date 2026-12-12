# ?[

Null-safe member, index, and call access.

**Term** `?[` · **Kind** `operator` · **Category** `type`

## Syntax

```
<expression>?<name> | <expression>?[<expression>] | <expression>?(<args>)
```

## Model

An optional type T ∪ `none` is a coproduct with a one-element
set: either a T or the absence. `?`, `?[` and `?(` apply
an access to the T side and carry the absence through:

```text

  x `?f`  = 
  
    x.f, & x  present,; 
    `none`, & otherwise,
  

```

so the result is itself optional. That is why a chain needs the glyph at every
optional step: after `aelia?locus` the value is still optional, and the
next access is `?urbs`, not `.urbs`. An optional *type* is
written `T ∪ none`, never `T?`.

## Recommended Patterns

  - Settle the absence once, at the end of the chain, with
        `coalesce`: `p?urbs coalesce "?"`.
  - When several accesses follow, narrow instead with
        `if p ≢ null { p.nomen }`, which makes plain access legal
        inside the branch.
  - Read an optional list slot with `xs?[i]`, which gives
        `none` for a missing receiver or an index past the end.

## Common Mistakes

  - **Using plain `.` on an optional (`E0539`):**
        `aelia?locus.urbs` is refused because `locus` is
        optional; write `?` again.
  - **Storing an optional result in a plain slot
        (`E0974`):** `let string u ← p.urbs` may be none and needs
        `coalesce`, a narrowing test, or a `T ∪ none` slot.
  - **Calling an optional function directly (`E1314`):**
        `g(5)` where `g` is `Op ∪ none`; use
        `g?(5)` or narrow first.

## Grammar

```ebnf
optional_suffix ::= '?' NO_NEWLINE IDENTIFIER | '?[' expression ']' | '?(' argument_list ')'
```

## Example

```fab
import from "norma:console"

class Locus {
    mut string urbs
    mut string regio optional
}

class Civis {
    mut string nomen
    mut Locus locus optional
}

main {
    let Civis aelia ← Civis { nomen = "Aelia", locus = Locus { urbs = "Roma", regio = "Italia" } }
    console.out ⇇ "§\n"(aelia?locus?urbs)
    console.out ⇇ "§\n"(aelia?locus?regio)
    let Civis brutus ← Civis { nomen = "Brutus" }
    console.out ⇇ "§\n"(brutus?locus?urbs)
    console.out ⇇ "§\n"(brutus?locus?regio)
    let list<string, [3]> litterae ← ["a", "b", "c"]
    console.out ⇇ "§\n"(litterae?[0])
    console.out ⇇ "§\n"(litterae?[10])
}
```

See also: [`?`](question.md), [`?[`](question-bracket.md), [`?(`](question-paren.md), [`coalesce`](coalesce.md), [`optional`](optional.md).

Fetch list: https://faberlang.org/agents/index.md
