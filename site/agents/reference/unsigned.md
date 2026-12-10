# unsigned

The markers `signed` and `unsigned` constrain generic type parameters to fixed signed and unsigned integer widths.

**Term** `unsigned` · **Kind** `concept` · **Category** `generic`

## Syntax

```
fn keep_signed<signed I>(I value) → I
```

## Model

`signed I` (Latin `signatus`) confines a type parameter to the
fixed-width signed integers, and `unsigned U` (Latin
`insignatus`) to the fixed-width unsigned ones. A signed
value of width W ranges over [-2^{W-1},  2^{W-1}-1] and an unsigned one
over [0,  2^{W}-1], so the parameter is an index into those families, such as
`i8`, `i16`, `i32`, `i64` and
`u8`, `u16`, `u32`, `u64`:

```text

  `keep_signed`⟨ I⟩ : I → I,
     I ∈ {`i8`,  `i16`,  `i32`,  `i64`,  …}.

```

The call fixes the width from its argument (`keep_signed(small)` with an
`i16`), and the body is valid at every admitted width. Operations that
are exact on all of them, such as `a + 1`, are allowed. True division is
not: its result is a float rather than an integer, so `÷` on values of
these parameters is refused.

## Recommended Patterns

  - Use `signed` or `unsigned` when a function must keep
        the exact integer width of its argument:
        `fn keep_signed<signed I>(I value) → I`.
  - Give an unsigned parameter an unsigned default,
        `unsigned U = u32`.
  - Take a plain `int` instead when the width does not matter.

## Common Mistakes

  - **Passing the wrong signedness (`E1252`,
        `E1299`):** a `u8` (or a bare `int`) for a
        `signed` parameter is `E1252`; an `i16` for an
        `unsigned` one is `E1299`.
  - **A default of the wrong signedness (`E1297`):**
        `unsigned U = i32`; the signed counterpart is
        `E1251`.
  - **Dividing with `÷` (`E1175`):** convert both
        operands to a float first.

## Grammar

```ebnf
signed_param ::= 'signed' IDENTIFIER generic_type_default?
unsigned_param ::= 'unsigned' IDENTIFIER generic_type_default?
```

## Example

```fab
import from "norma:console"

fn keep_signed<signed I>(I value) → I {
    return value
}

fn keep_unsigned<unsigned U = u32>(U value) → U {
    return value
}

main {
    let i16 small ← -12
    let u8 byte_value ← 200
    console.out ⇇ "§\n"(keep_signed(small))
    console.out ⇇ "§\n"(keep_unsigned(byte_value))
}
```

Fetch list: https://faberlang.org/agents/index.md
