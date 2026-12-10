# +

`+` adds two numbers and concatenates two strings.

**Term** `+` · **Kind** `operator` · **Category** `arithmetic`

## Syntax

```
<number> + <number> | <string> + <string>
```

## Model

`+` is one glyph for two structures chosen by the operand type. On
numbers it is addition, exact over Z or R: the result
widens to hold the true sum (`u64 + u64` needs 65 bits) and the
destination checks it once, at the store. On text it is the concatenation of
two strings, the product of the free monoid on characters, and both operands
must be text. Over lists and tensors a numeric `+` lifts per element,
so `[1] + [2]` is `[3]`, not an append.

## Recommended Patterns

  - Add numbers directly: `let int total ← 2 + 3`.
  - Join text with `+`, and build formatted pieces with a template
        such as `"n=§"(3)` before joining.
  - Grow a list with `xs.append(x)` or `xs.extend(ys)`, and
        join many strings with `parts.join(sep)`.

## Common Mistakes

  - **Adding a string and a number (`E1260`):**
        `"x" + 1` needs the number converted first, for example
        `1 ↦ string`.
  - **Mixing integer and float operands (`E1204`):**
        `x + n` with `f64` and `int` must convert one
        side explicitly.
  - **Adding a Boolean (`E1208`):** `true + 1` has no
        meaning; the operands must be numeric.
  - **Appending to a list with `+`:** it adds element by
        element and raises no diagnostic; use `append` or
        `extend`.
  - **Calling a `concat` function (`E0510`):** there is
        none; concatenation is the operator.

## Grammar

```ebnf
additive_expr ::= multiplicative_expr (('+' | '-' | '⊔' | '⊓') multiplicative_expr)*
```

## Example

```fab
import from "norma:console"

main {
    let int total ← 2 + 3
    let string greeting ← "Salve, " + "Mundus"
    console.out ⇇ "§\n"(total)
    console.out ⇇ "§\n"(greeting)
}
```

See also: [`string`](string.md), [`string (type)`](string-type.md), [`§`](text-hole.md), [`↦`](conversion.md).

Fetch list: https://faberlang.org/agents/index.md
