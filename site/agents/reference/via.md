# via

A convert hint is a via clause on the conversion: `x ↦ u32 via hex`. The clause binds tighter than the ⊥ default and chains.

**Term** `via` · **Kind** `conversion` · **Category** `conversion` · **Also** `via clause`, `convert hint`

## Syntax

```
<expr> ↦ <type> via hex|bin|oct|be|le|code [⊥ <default>]
```

## Model

A conversion `x ↦ T` is a partial map; a `via` hint selects which
row of the conversion table computes it, so the hint modifies the conversion and
not the target type:

```text

  `x ↦ T via h`  =  c_{h}(x),
    
  h ∈ {`hex`,  `bin`,  `oct`,  `be`, 
          `le`,  `code`}.

```

Text hints (`hex`, `bin`, `oct`) parse at a radix,
`be` and `le` read a byte window in that order, and `code`
moves between a `char` and its code point. The hint words are the same in
every locale. The clause binds tighter than the default, so
`x ↦ i32 via hex ⊥ -1` is (c_{`hex`}(x)) `⊥` -1:
the default catches a failed parse. Conversions chain, each hop with its own
clause.

`via` is contextual and has other jobs: it declares and supplies policy
parameters (`<via P>`, `f<via half>(x)`) and names the operator of
`reduce`, `scan` and `sort` heads. Where no clause can
start it is an ordinary name, as in `let int via ← 7`.

## Recommended Patterns

  - Decode a window with an explicit order:
        `raw[0 ‥ 2] ↦ u16 via le`.
  - Parse with the radix and the fallback in one expression:
        `"ff" ↦ i32 via hex ⊥ -1`.
  - With a typed destination, convert in the declaration:
        `let u16 x ↤ raw[0 ‥ 2] via le`.

## Common Mistakes

  - **A hint on a target that takes none (`E1361`):**
        `n ↦ string via hex`. An unknown word is `E1362`.
  - **Using the retired type-argument form (`E0429`):**
        `int<u32, be>`; write `u32 via be`.
  - **Writing the default first:** in
        `s ↦ i32 ⊥ -1 via hex` the `via` cannot start a clause
        and reads as a name (`E0510`).
  - **Leaving a parse unhandled (`E1138`):**
        `s ↦ i32 via hex` in a function needs a `⊥` default or a
        `⇥` channel. A byte window without `via le` or
        `via be` has no default order (`E1397`).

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

    let char letter ← 'A'
    let u32 code ← letter ↦ u32 via code
    console.out ⇇ "§\n"(code)
    let char built ← 65 ↦ char via code ⊥ '?'
    console.out ⇇ "§\n"(built)

    let u32 pattern ← 1065353216
    let f32 one ← (pattern ↦ b32) ↦ f32
    console.out ⇇ "§\n"(one)

    let int via ← 7
    console.out ⇇ "§\n"(via)
}
```

See also: [`↦`](conversion.md), [`⊥`](up-tack.md), [`Bits`](bits-conversion.md), [`list<b8>`](list-b8.md).

Fetch list: https://faberlang.org/agents/index.md
