# ↤

Conversion-directed assignment: evaluate the right side, convert it to the statically known type of the left place through the ↦ route, then assign.

**Term** `↤` · **Kind** `operator` · **Category** `binding` · **Also** `conversion-directed-assignment`, `conversio assign`

## Syntax

```
<place> ↤ <expression> [⊥ <recovery>]
```

## Model

Write T_p for the statically known type of the place p. Conversion-directed
assignment is the composite

```text

  p  `↤`  e  ≡  p  `←`  (e  `↦`  T_p),

```

evaluated once: the right side is converted through the same route as
`↦`, and the result is stored. The destination supplies the target
type, so it is never repeated. A conversion that can fail (text to integer)
may carry a recovery, `p ↤ e ⊥ fallback`, which attaches to the nearest
`↤` and stores the fallback only when the conversion fails. Chains
associate to the right, so `a ↤ (b ↤ "42")` converts into `b`'s
type and stores it, then converts that value into `a`'s type and stores
that too. In declarations the same arrow initializes a typed binding:
`let int n ↤ "7"` (Latin `sit numerus n ↤ "7"`).

## Recommended Patterns

  - Prefer `let int n ↤ "42"` over `let int n ← "42" ↦ int`
        whenever the destination already fixes the type.
  - Attach a default with `count ↤ text ⊥ 0`; the fallback is
        stored only on failure.
  - Keep `↦` for places that carry no type: an argument, a
        sub-expression, or `let _`.

## Common Mistakes

  - **Inferring the destination (`E0268`):**
        `let _ x ↤ "42"` has no concrete conversion target; write the
        type.
  - **Putting `⊥` after a plain store (`E0394`):**
        `n ← "x" ⊥ 0` is not a conversion; the default follows
        `↦` or `↤`.
  - **Leaving a failable `↤` unhandled outside
        `main` (`E1138`):** supply `⊥ default`, a local
        handler, or a `⇥` clause; in `main` a failed conversion
        without a fallback faults at run time.

## Grammar

```ebnf
assignment ::= transfer ('←' ('copy'? assignment | await_rhs) | ('↤' | '↞') (assignment | await_rhs) via_clause? inline_default?)?
varia_decl ::= 'mut' type_annotation IDENTIFIER (('←' (value_marker? expression | await_rhs)) | (('↤' | '↞') (assignment | await_rhs) via_clause? inline_default?) | ('↢' expression))?
sit_decl ::= ('let' 'size' name_slot '←' expression) | ('let' type_annotation name_slot (('←' (value_marker? expression | await_rhs)) | (('↤' | '↞') (assignment | await_rhs) via_clause? inline_default?) | ('↢' expression))?)
```

## Example

```fab
import from "norma:console"

main {
    mut int count ← 0
    count ↤ "42"
    console.out ⇇ "§\n"(count)

    let int typed ↤ "7"
    console.out ⇇ "§\n"(typed)

    mut int recovered ← 0
    recovered ↤ "x" ⊥ 0
    console.out ⇇ "§\n"(recovered)

    mut int a ← 0
    mut int b ← 0
    a ↤ (b ↤ "42")
    console.out ⇇ "§\n"(a)
    console.out ⇇ "§\n"(b)
}
```

See also: [`←`](assign.md), [`↦`](conversion.md), [`⊥`](up-tack.md), [`const`](const.md), [`mut`](mut.md).

Fetch list: https://faberlang.dev/agents/index.md
