# named-holes

Named template holes, positional rendering, and forma capture.

**Term** `named-holes` · **Kind** `type` · **Category** `literal`

## Syntax

```
"§{label} …"(label: value)
```

## Model

A template with holes h_1, …, h_n is a function from an argument tuple to a
string. A plain `§` takes the next argument, an indexed hole
`§k` selects argument k and may repeat, and a named hole
`§{label}` is filled by a labeled actual, `(label: value)`.
Names are erased before rendering, so a named hole renders exactly like a plain
one: `"§{greet} world"("Salve")` and the labeled form give the same
text. Named and anonymous holes share one positional sequence. When the
template is captured by a backtick `forma`, the stored text has each
named hole erased to `§`.

## Recommended Patterns

  - Label the actual when the template reads better with names:
        `"§{greet} world"(greet: "Salve")`.
  - Use an indexed hole to repeat one value or to reorder:
        `"§0, §0 and §1"("her", "me")`.
  - Number every hole in a template that uses indices.

## Common Mistakes

  - **Labeling an ordinary call (`E0191`):**
        `f(greet: "x")` is refused; labels belong to template calls.
        Writing the label with `=` is `E0190`.
  - **Using an unknown label (`E0776`):**
        `"§{greet} world"(other: "x")`, which also leaves the named
        hole unfilled (`E0769`).
  - **Miscounting arguments (`E0756`):** a template of two
        holes applied to one argument, or a template of one hole applied to
        two.
  - **Mixing plain and numbered holes (`W0056`):** the plain
        holes count from zero on their own, which collides with `§0`.

## Grammar

```ebnf
template_argument ::= 'spread'? IDENTIFIER ':' expression
```

## Example

```fab
import from "norma:console"

main {
    let _ named ← "§{greet} world"(greet: "Salve")
    console.out ⇇ "§\n"(named)

    let _ mixed ← "§{greet} §"("Salve", "Mundus")
    console.out ⇇ "§\n"(mixed)

    let _ erased ← "§{greet} world"("Salve")
    console.out ⇇ "§\n"(erased)

    let _ captured ← `where id = §{id}`(id: "42")
    console.out ⇇ "§\n"(captured.template)

    console.out ⇇ "§\n"("§0, §0, §0, and §1"("her", "me"))

    console.out ⇇ "§\n"("§1 then §0"("a", "b"))
}
```

See also: [`forma`](forma.md), [`format`](format.md), [`string`](string.md), [`string (type)`](string-type.md), [`§`](text-hole.md).

Fetch list: https://faberlang.dev/agents/index.md
