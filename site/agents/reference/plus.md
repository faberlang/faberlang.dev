# +

Adds numbers or concatenates strings.

**Term** `+` · **Kind** `operator` · **Category** `arithmetic`

## Syntax

```
<number> + <number> | <string> + <string>
```

## Usage

Host integer addition can widen before the destination applies its storage policy. Floating-point addition has finite precision. Two strings joined with `+` form a new string. For mixed types, use a template such as `"n=§"(n)`.

## Grammar

```ebnf
additive_expr ::= multiplicative_expr (('+' | '-' | '⊔' | '⊓') multiplicative_expr)*
```

## Example

```fab
import from "norma:console"

main {
    let signed total ← 2 + 3
    let string greeting ← "Salve, " + "Mundus"
    console.out ⇇ "§\n"(total)
    console.out ⇇ "§\n"(greeting)
}
```

See also: [`string`](string.md), [`string (type)`](string-type.md), [`§`](text-hole.md), [`↦`](conversion.md).

Fetch list: https://faberlang.org/agents/index.md
