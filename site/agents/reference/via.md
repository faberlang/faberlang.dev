# via

Selects a conversion policy or compile-time policy argument.

**Term** `via` · **Kind** `conversion` · **Category** `conversion` · **Also** `via clause`, `convert hint`

## Syntax

```
x ↦ signed via floor | f<via policy>(x)
```

## Usage

The destination and source types determine the valid conversion policies. Use `via floor` for downward rounding, `via hex` for a supported hexadecimal conversion, or `via le` and `via be` to specify byte order. An explicit policy argument in a generic call also carries the `via` marker.

## Grammar

```ebnf
via_clause ::= NO_NEWLINE 'via' NO_NEWLINE IDENTIFIER
conversio_tail ::= '↦' type_annotation via_clause? inline_default?
inline_default ::= '⊥' unary_expr
policy_param ::= 'via' IDENTIFIER generic_policy_domain? generic_policy_default?
policy_arg ::= 'via' (IDENTIFIER | '_')
reducta_head ::= 'reduce' 'via' reducta_op | '∑' | '∏' | '∀' | '∃'
scan_expr ::= 'scan' 'via' scan_op ('total' ('inclusive' | 'exclusive'))? 'from' expression apud_clause scan_group? scan_order_clause? filum_clause 'let' IDENTIFIER conversio_tail? (block_stmt | '∴' expression)
sort_expr ::= 'sort' 'via' sort_direction ('from' | 'ref') expression sort_body?
```

## Example

```fab
import from "norma:console"

main {
    let list<b8> raw ← |3c 00|

    let u16 little ← raw[0 ‥ 2] ↦ u16 via le
    console.out ⇇ "§\n"(little)
    let u16 big ← raw[0 ‥ 2] ↦ u16 via be
    console.out ⇇ "§\n"(big)

    let f64 widened ← ("ff" ↦ u32 via hex) ↦ f64
    console.out ⇇ "§\n"(widened)

    let i32 parsed ← "ff" ↦ i32 via hex
    console.out ⇇ "§\n"(parsed)
    let i32 rescued ← "zz" ↦ i32 via hex ⊥ (-1)
    console.out ⇇ "§\n"(rescued)

    let ascii[1] letter ← 'A'
    let u32 code ← letter ↦ u32 via code
    console.out ⇇ "§\n"(code)
    let ascii[1] built ← 65 ↦ ascii[1] via code ⊥ '?'
    console.out ⇇ "§\n"(built)

    let u32 pattern ← 1065353216
    let f32 one ← (pattern ↦ b32) ↦ f32
    console.out ⇇ "§\n"(one)

    let signed via ← 7
    console.out ⇇ "§\n"(via)
}
```

See also: [`↦`](conversion.md), [`⊥`](up-tack.md), [`Bits`](bits-conversion.md), [`list<b8>`](list-b8.md).

Fetch list: https://faberlang.org/agents/index.md
