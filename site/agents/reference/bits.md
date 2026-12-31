# bits

Constrains a type parameter to the family of fixed-width bit strings.

**Term** `bits` · **Kind** `concept` · **Category** `generic`

## Syntax

```
fn keep<bits B>(B value) → B
```

## Usage

The type parameter `B` can stand for a fixed-width bit string, including `b8`, `b32` and `b128`. The width belongs to the type. Use bitwise operators on these values and convert explicitly at a numeric boundary.

## Grammar

```ebnf
bits_param ::= 'bits' IDENTIFIER generic_type_default?
```

## Example

```fab
fn keep<bits B>(B value) → B {
    return value
}

main {
    let b128 mask ← 0xff
    assert keep<b128>(mask) ≡ mask
}
```

Fetch list: https://faberlang.org/agents/index.md
