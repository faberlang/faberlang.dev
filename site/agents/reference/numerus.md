# numerus

The integer type names `int` and `numerus` are retired (E1980).

**Term** `numerus` · **Kind** `keyword` · **Category** `type` · **Also** `integer`, `int`

## Syntax

```
signed | unsigned
```

## Usage

Choose `signed` when negative values are possible and `unsigned` for nonnegative counts or extents. The bare types use `i64` and `u64` on the host. Unsigned values do not wrap implicitly. Width and overflow policy belong to the destination. Faber 1.45.0 rejects the retired `int` and `numerus` spellings with E1980.

## Grammar

```ebnf
base_type ::= hole_type | function_type | param_int_type | param_float_type | param_decimal_type | param_bits_type | bounded_text_type | width_type_sugar | ratio_type | punctum_type | 'size' | 'stream' '<' type_annotation alternate_exit_clause? '>' | failable_promissum_type | qualified_type type_arguments?
```

## Example

```fab
import from "norma:console"

main {
    let signed delta ← -3
    let unsigned count ← 7
    let saturating<u8, 0 … 8> capped ← 12
    let trapping<u8, 0 ‥ 4> slot ← 3
    let wrapping<u8, 0 ‥ 8> cycle ← 12
    console.out ⇇ "§ § § § §\n"(delta, count, capped, slot, cycle)
}
```

See also: [`signed`](signed.md), [`unsigned`](unsigned.md), [`↦`](conversion.md).

Fetch list: https://faberlang.org/agents/index.md
