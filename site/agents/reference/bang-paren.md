# !(

Asserted member, index, and call access on known-present values.

**Term** `!(` · **Kind** `operator` · **Category** `type`

## Syntax

```
<expression>!<name> | <expression>![<expression>] | <expression>!(<args>)
```

## Model

Where `?` carries absence through, `!`, `![` and
`!(` assert it away. On T ∪ `none` they are a partial
projection onto T: defined when the value is present, and when it is
`none` the run stops with `unwrap of none`. The assertion is
therefore a claim about the program, not a test of the value, and belongs only
where something else already guarantees presence.

## Recommended Patterns

  - Prefer proving presence: narrow with `if p ≢ null { p.nomen }`,
        or give a fallback with `coalesce`.
  - Keep `!` for a fact established elsewhere, such as a value
        constructed a few lines earlier.
  - Use `?` instead when absence is an ordinary outcome.

## Common Mistakes

  - **Using plain `.` on an optional (`E0539`):**
        `p.nomen` where `p` is `Persona ∪ none` is
        refused; the checker asks for `?` or `!`.
  - **Storing an optional field in a plain slot
        (`E0974`):** `let string u ← p.urbs` on an
        `optional` field needs `coalesce` or a narrowed branch.
  - **Asserting a value that can be none:** `p!nomen` with
        `p` equal to `null` ends the run; use `!` only
        when presence is known.

## Grammar

```ebnf
non_null_suffix ::= '!' NO_NEWLINE IDENTIFIER | '![' expression ']' | '!(' argument_list ')'
```

## Example

```fab
import from "norma:console"

class Persona {
    mut string nomen
    mut string urbs optional
}

main {
    let Persona ∪ none p ← Persona { nomen = "Marcus", urbs = "Roma" }
    console.out ⇇ "§\n"(p!nomen)
    console.out ⇇ "§\n"(p!urbs)
    let list<string, [3]> litterae ← ["a", "b", "c"]
    console.out ⇇ "§\n"(litterae![0])
}
```

See also: [`!`](bang.md), [`![`](bang-bracket.md), [`!(`](bang-paren.md).

Fetch list: https://faberlang.org/agents/index.md
