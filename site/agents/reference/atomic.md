# atomic

atomic<i32> operations are storage-sensitive compiler-owned methods.

**Term** `atomic` · **Kind** `type` · **Category** `device`

## Syntax

```
atomic<i32> | atomic<u32>
```

## Model

`atomic<T>` is a storage type, not a value type: a cell whose every
access is one indivisible step, the interface of a linearizable register. It
has no value-level reading or copying. The only operations are
`load`, `store`, `exchange` and `compare_exchange`.
The checker fixes their types: `load` and `exchange` give the
element, `store` gives nothing, and `compare_exchange(old, new)`
gives a `bool`. In this version `T` is `i32` or
`u32`. The exemplum is check-only: it shows the surface the type
checker accepts and is not run.

## Recommended Patterns

- Take the cell as a `mut atomic<i32>` parameter and go through
  its four methods only.
- Keep `T` to `i32` or `u32`.
- Express parallel accumulation in a kernel with a `thread` loop
  or a built-in reduction; a kernel may not name an atomic.

## Common Mistakes

- **Another element type (`E0589`):**
  `atomic<i64>` and `atomic<f32>` are refused.
- **Using the cell as its element:** `cell + 1`
  (`E1208`), `let i32 x ← cell` (`E0877`) and
  `cell ← v` (`E0829`) are all refused; use the methods.
- **Mutating through an immutable receiver
  (`E1503`), or an operation that does not exist
  (`E1300`):** `store` needs a `mut` cell, and
  `fetch_add` is not one of the four.
- **Naming an atomic in a kernel (`E0697`):** workgroup
  state is compiler-internal.

## Grammar

```ebnf
base_type ::= hole_type | function_type | param_int_type | param_float_type | param_decimal_type | param_bits_type | bounded_text_type | width_type_sugar | ratio_type | punctum_type | 'size' | 'stream' '<' type_annotation alternate_exit_clause? '>' | failable_promissum_type | qualified_type type_arguments?
type_arguments ::= '<' type_argument (',' type_argument)* '>'
```

## Example

```fab
@ public
fn atomic_ops(mut atomic<i32> cell, i32 value) → bool {
    let i32 loaded ← cell.load()
    cell.store(value)
    let i32 old ← cell.exchange(loaded)
    return cell.compare_exchange(old, value)
}
```

See also: [`numerus`](numerus.md).

Fetch list: https://faberlang.org/agents/index.md
