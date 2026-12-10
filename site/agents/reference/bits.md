# bits

A raw-bits generic type parameter stays opaque while accepting b8 through b64 witnesses.

**Term** `bits` · **Kind** `concept` · **Category** `generic`

## Syntax

```
fn keep<bits B>(B value) → B — the word `bits` constrains B to b8, b16, b32 or b64
```

## Model

A raw-bits value is an element of {0,1}^W: a word of W positions with no
numeric meaning. `bits B` declares a type parameter B that ranges over
the fixed-width members of that family, the witnesses `b8`,
`b16`, `b32` and `b64`:

```text

  `keep`⟨ B⟩ : B → B,
     B ∈ {`b8`,  `b16`,  `b32`,  `b64`}.

```

Because every witness is the same kind of thing, a generic body may use only
what every bit word offers: copy it, pass it on, and combine it with bitwise
operators such as `∧`. Bit words are not integers, so `+` on a
`B` is refused. A default (`= b32`) must itself be one of the
witnesses.

The word `bits` claims the marker slot only when a parameter name
follows it. `fn named<bits>(bits value)` declares an ordinary type
parameter that happens to be called `bits`, which is why
`named(4)` accepts a plain integer.

## Recommended Patterns

  - Constrain a generic that only moves or masks raw words with
        `fn keep<bits B = b32>(B value) → B`.
  - Make a witness by crossing from a number of the same width:
        `(255 ↦ u8) ↦ b8`, `(1 ↦ u64) ↦ b64`.
  - Pin the width at the call when no argument decides it, as in
        `keep<b16>((513 ↦ u16) ↦ b16)`.

## Common Mistakes

  - **Passing a number (`E1110`):** `keep(n)` with an
        `int`, or the literal `keep(4)`, makes `int` the
        witness, and a number type is not a raw-bits width. Convert with
        `↦` first.
  - **A default that is not a bit width (`E1109`):**
        `<bits B = int>`.
  - **Arithmetic on the parameter (`E1107`):**
        `value + value` reports that bits have no arithmetic; use a
        bitwise operator, or convert to a number of the same width.
  - **Reading `<bits>` as a constraint:** with no name after
        the word it is just a type parameter called `bits`, so nothing
        limits it to bit words.

## Grammar

```ebnf
bits_param ::= 'bits' IDENTIFIER generic_type_default?
```

## Example

```fab
import from "norma:console"

fn keep<bits B = b32>(B value) → B {
    return value
}

fn named<bits>(bits value) → bits {
    return value
}

main {
    let b8 small ← (255 ↦ u8) ↦ b8
    let b64 wide ← (1 ↦ u64) ↦ b64
    console.out ⇇ "§\n"(keep(small))
    console.out ⇇ "§\n"(keep(wide))
    console.out ⇇ "§\n"(keep<b16>((513 ↦ u16) ↦ b16))
    console.out ⇇ "§\n"(named(4))
}
```

Fetch list: https://faberlang.org/agents/index.md
