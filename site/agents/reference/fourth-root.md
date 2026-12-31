# ∜

Prefix radicals √ ∛ ∜ on a float: square, cube and fourth root, sugar for .sqrt() and .cbrt().

**Term** `∜` · **Kind** `operator` · **Category** `arithmetic`

## Syntax

```
√ <float expression> | ∛ <float expression> | ∜ <float expression>
```

## Model

`√`, `∛` and `∜` are the prefix radicals
$`\sqrt{x}`$, $`\sqrt[3]{x}`$ and $`\sqrt[4]{x}`$. `√ x` is sugar for
`x.sqrt()`, `∛ x` for `x.cbrt()` and `∜ x` for
`x.sqrt().sqrt()`, and the glyph reaches exactly as far as the method
does: floats, float tensors and `d64`. The cube root is real, so
$`\sqrt[3]{-8} = -2`$. A radical is a prefix operator that binds like unary
`-`, which means `√ x + 1.0` is $`(\sqrt{x}) + 1`$, never
$`\sqrt{x + 1}`$. A negative operand gives `NaN` for floats and a fault
for `d64`. The formatter writes the glyph spaced from its operand.

## Recommended Patterns

- Put the whole radicand in parentheses:
  `√ (a * a + b * b)`.
- Convert an integer first, `√ (n ↦ f64)`, and apply the radical
  to the float.
- Apply the glyph to a float tensor to take the root of every element.

## Common Mistakes

- **Expecting the root to cover a sum:** `√ 81.0 + 1.0` is
  `10.0`; write `√ (81.0 + 63.0)` for `12.0`.
- **Using a radical on an integer (`E0547`):**
  `√ n` with a `signed` has no `sqrt` method;
  convert to a float first.
- **Feeding it a negative float:** the result is `NaN` with
  no diagnostic, except for `∛`, which is defined on negatives.

## Grammar

```ebnf
unary_expr ::= ('-' | '∼' | '¬' | '√' | '∛' | '∜') unary_expr | MATH_WORD NO_NEWLINE unary_expr | rounding_expr | finge_expr | cast_expr
```

## Example

```fab
import from "norma:console"

main {
    console.out ⇇ "§\n"(√ 81.0)
    console.out ⇇ "§\n"(√ 81.0 + 1.0)
    console.out ⇇ "§\n"(√ (81.0 + 63.0))
    console.out ⇇ "§\n"(∛ 8.0)
    console.out ⇇ "§\n"(∛ (-8.0))
    console.out ⇇ "§\n"(∜ 81.0)
    console.out ⇇ "§\n"(∜ 16.0)
}
```

See also: [`tensor`](tensor.md).

Fetch list: https://faberlang.org/agents/index.md
