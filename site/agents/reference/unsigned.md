# unsigned

The sign domain determines whether a value may be negative.

**Term** `unsigned` · **Kind** `concept` · **Category** `type`

## Syntax

```
signed | unsigned | signed[W] | unsigned[W]
```

## Usage

Choose `signed` when negative values are possible and `unsigned` for nonnegative counts or extents. The bare types use `i64` and `u64` on the host. Unsigned values do not wrap implicitly. Width and overflow policy belong to the destination. Faber 1.45.0 rejects the retired `int` and `numerus` spellings with E1980.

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
    let signed balance ← -12
    let unsigned count ← 200
    let saturating<u8, 0 … 10> capped ← 12
    let trapping<u8, 0 ‥ 8> slot ← 7
    let wrapping<u8, 0 ‥ 8> cycle ← 12
    let i16 small_signed ← balance
    let u8 small_unsigned ← count
    console.out ⇇ "§ § § § § § §\n"(balance, count, keep_signed(small_signed), keep_unsigned(small_unsigned), capped, slot, cycle)
}
```

See also: [`numerus`](numerus.md), [`float`](float.md).

Fetch list: https://faberlang.org/agents/index.md
