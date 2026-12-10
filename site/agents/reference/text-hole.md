# §

String-template substitution holes inside quoted literals.

**Term** `§` · **Kind** `operator` · **Category** `format`

## Syntax

```
"<template>"(<args>...)
```

## Model

`§` (U+00A7) marks a hole in a quoted literal. A literal with n plain
holes, applied to n arguments, renders to a `string`: each hole is
replaced by the display of the argument that fills it, in order. The holes
are positions, not names, so the template is a function of its arguments and
nothing is read from the surrounding scope. The application lowers to the
`format` call (la `scriptum`). A hole is filled by a value and the
result is not expanded again, so a `§` that arrives as an argument
prints as text. Besides plain holes there are numbered holes (`§0`,
`§1`, which select an argument and may repeat) and named holes
(`§{label}`, filled by a labeled argument,
`"§{n} sees §{n}"(n: 7)`).

## Recommended Patterns

  - Put the arguments in the parentheses after the literal:
        `"Salve, §!"(nomen)`.
  - Number every hole when a value is used twice or reordered:
        `"§1 §0"(a, b)`.
  - Join text with a template rather than `+`, which accepts only
        strings.

## Common Mistakes

  - **Counting holes wrong (`E0756`):** the argument count
        must match the hole count; `"a §"(1, 2)` is refused, and so is
        `"no hole"(1)`.
  - **Writing the value inside the string:**
        `"hello §nome"` is plain text with a `§` in it, not an
        interpolation; the argument goes in the parentheses.
  - **Leaving a gap in numbered holes (`E0757`):**
        `"§0 and §2"` never reads argument 1. Mixing plain and numbered
        holes is only a warning (`W0056`); number every hole.
  - **Using a variable as the template (`E1314`):** the
        template must be the literal itself, and a hole cannot be escaped
        (`\ §` is `E0078`).

## Grammar

```ebnf
scriptum_expr ::= 'format' '(' STRING (',' expression)* ')'
```

## Example

```fab
import from "norma:console"

main {
    let string nomen ← "Marcus"
    console.out ⇇ "§\n"("Salve, §!"(nomen))
    console.out ⇇ "§\n"("§ + § = §"(1, 2, 3))
}
```

See also: [`string (type)`](string-type.md), [`write`](write.md).

Fetch list: https://faberlang.org/agents/index.md
