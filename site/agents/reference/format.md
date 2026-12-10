# format

Creates a formatted string with `§` placeholders.

**Term** `format` · **Kind** `keyword` · **Category** `format`

## Syntax

```
"<template>"(<args>...)
```

## Model

A template with n holes is a function of n arguments into `string`:

```text

  `"a § b §"`  :  V × V → `string`,

```

and applying it, `"Salve, §!"(nomen)`, renders each hole with the
display of its argument. The application is the one explicit form of the
operation; the word form `format("...", args)` (la `scriptum`) is
the same call, and `"..."(args)` lowers to it. Faber has no string
interpolation and `+` joins only strings, so a value enters text only
through a hole. The template must be a literal, which lets the compiler count
its holes against the arguments.

## Recommended Patterns

  - Build text with a template instead of joining pieces:
        `"§ habet annos §"(nomen, aetas)`.
  - Pass any expression as an argument, not just a name:
        `"10 + 20 ← §"(10 + 20)`.
  - Bind the rendered text with a `string` annotation when it is
        reused, as in `let string salutatio ← "Salve, §!"(nomen)`.

## Common Mistakes

  - **Giving the wrong number of arguments (`E0756`):**
        `"§ §"(x)` has two holes and one argument.
  - **Applying a variable as the template (`E1314`,
        `E0149`):** `t(1)` calls a string, and
        `format(t, 1)` needs a string literal.
  - **Expecting interpolation or concatenation:** `"x={x}"`
        is plain text, and `"a" + 1` is refused (`E1260`).
  - **Escaping a hole (`E0078`):** `\ §` is
        an unknown escape; there is no way to write a literal hole, but a
        `§` passed as an argument prints as text.

## Grammar

```ebnf
scriptum_expr ::= 'format' '(' STRING (',' expression)* ')'
```

## Example

```fab
import from "norma:console"

main {
    let string nomen ← "Marcus"
    let int aetas ← 30

    let string salutatio ← "Salve, §!"(nomen)
    console.out ⇇ "§\n"(salutatio)

    let string notitia ← "§ habet annos §"(nomen, aetas)
    console.out ⇇ "§\n"(notitia)

    let string summa ← "10 + 20 ← §"(10 + 20)
    console.out ⇇ "§\n"(summa)
}
```

See also: [`read`](read.md), [`line`](line.md).

Fetch list: https://faberlang.dev/agents/index.md
