# modulus<u8>

Unsigned 8-bit modular-word arithmetic and bit-pattern edges.

**Term** `modulus<u8>` · **Section** OPERATORS

## Syntax

```
wrapping_ty<u8>
```

## What this teaches

- Modular word contract — `wrapping_ty<u8>` wraps on 8-bit overflow; edge cases wrap predictably.
- Bit-pattern edges — Shifting 1 ⇐ 8 wraps to 0; negating 1 wraps to 255.

## Common mistakes

- Expecting division or remainder by zero to produce a value rather than fail.

## MODULAR WORD CONTRACT

wrapping_ty<u8> is an unsigned 8-bit modular word. Addition, subtraction,
multiplication, negation, bitwise operations, and shifts use u8 wrapping.
Division and remainder by zero fail.

## Example

```fab
main {
    mut wrapping<u8> max ← 255
    let wrapping<u8> one ← 1
    mut wrapping<u8> zero ← 0
    let u8 converted ↤ one
    let wrapping<u8> ring1 ← max + one
    print ring1
    let wrapping<u8> ring2 ← zero - one
    print ring2
    let wrapping<u8> ring3 ← max * 2
    print ring3
    let wrapping<u8> ring4 ← -one
    print ring4
    let wrapping<u8> ring5 ← ¬ zero
    print ring5
    let wrapping<u8> ring6 ← one ⇐ 8
    print ring6
    print max ⇒ 8
    print max ≻ zero
    max ↑
    zero ↓
    print max
    print zero
    let wrapping<u8> methodSum ← max.added(one)
    let wrapping<u8> methodShift ← max.shifted_left(8)
    mut wrapping<u8> methodAcc ← 0
    methodAcc.add(one)
    methodAcc.shift_left(8)
    print converted
    print methodSum
    print methodShift
    print methodAcc
    let list<wrapping<u8>> words ← [one, max]
    print words.get(1) coalesce 0 ∷ wrapping<u8>
}
```

See also: [`int`](int.md), [`¬`](¬.md), [`⇐`](⇐.md), [`⇒`](⇒.md).

Fetch list: https://faberlang.dev/agents/index.md
