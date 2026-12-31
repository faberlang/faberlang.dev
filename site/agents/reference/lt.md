# ≺

Whole-string ordering on text compares Unicode code points.

**Term** `≺` · **Kind** `operator` · **Category** `comparison`

## Syntax

```
<string> ≺ <string> | <string> ≻ <string> | <string> ≼ <string> | <string> ≽ <string>
```

## Model

Whole-string order is lexicographic order over Unicode code points. Two
strings are compared one scalar value at a time, the first difference decides,
and a proper prefix sorts before the longer string, so `"ab" ≺ "abc"`.
The order is therefore the order of code point numbers, not a locale
collation: `"Zeta" ≻ "alpha"` is false because `Z` (U+005A)
precedes `a` (U+0061), and `"é" ≻ "z"` is true. The fullwidth
tilde (U+FF5E) sorts before the emoji (U+1F600) even on a target whose native
strings order UTF-16 code units, where the surrogate pair would sort first.
``` math
s \prec t \iff
  \exists k.\; s_{<k} = t_{<k} \,\wedge\,
  (k = \lvert s \rvert < \lvert t \rvert \,\vee\, s_k < t_k).
```

## Recommended Patterns

- Compare strings directly with `≺ ≻ ≼ ≽`; no helper is needed.
- For a sort key that must ignore case or follow a locale, normalize the
  text first and compare the normalized form.
- Test equality with `≡`, which also works between strings.

## Common Mistakes

- **Expecting dictionary or case-insensitive order:** uppercase
  sorts before lowercase, and accented letters sort after `z`.
- **Writing `<` or `>` (`E0381`):** the ASCII
  symbols are not comparison operators.
- **Comparing a string with a number (`E1208`):**
  `"a" ≺ 1` has no ordering; convert one side with `↦`.

## Grammar

```ebnf
comparison ::= format_expr (('≺' | '≻' | '≼' | '≽' | '∈' | '∉' | '⊂' | '⊆' | '⊃' | '⊇' | '⊏' | '⊑' | '⊐' | '⊒') format_expr)*
```

## Example

```fab
import from "norma:console"

test "whole-string order is code-point order" {
    assert "abc" ≺ "abd"
    assert "ab" ≺ "abc"
    assert "b" ≻ "abc"
    assert "\u{FF5E}" ≺ "\u{1F600}"
}

main {
    let string a ← "abc"
    let string b ← "abd"
    console.out ⇇ "§\n"(a ≺ b)
    console.out ⇇ "§\n"("ab" ≺ a)
    console.out ⇇ "§\n"("b" ≻ a)
    console.out ⇇ "§\n"("Zeta" ≻ "alpha")
    console.out ⇇ "§\n"(a ≼ "abc")
    console.out ⇇ "§\n"(a ≽ "abc")
    console.out ⇇ "§\n"("\u{FF5E}" ≺ "\u{1F600}")
    console.out ⇇ "§\n"("\u{1F600}" ≺ "\u{FF5E}")
    console.out ⇇ "§\n"("é" ≻ "z")
}
```

See also: [`≡`](eq-eq.md), [`≼`](lt-eq.md), [`≽`](gt-eq.md).

Fetch list: https://faberlang.org/agents/index.md
