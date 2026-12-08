# range

Built-in range type: exclusive `‥`, inclusive `…`, stepped ranges, printing and iteration.

**Term** `range` · **Section** TYPES

## Syntax

```
range<T> | <a> ‥ <b> | <a> … <b> | <a> … <b> step <n>
```

## What this teaches

- `print r` on a `range<int>` shows the range as it was written, bounds and glyph
- The exclusive glyph `‥` and the inclusive glyph `…` print differently, so two ranges with the same bounds differ in their output
- A stepped range prints its step after `step`: `0…9 step 3` prints as `0…9 step 3`
- Usage — iterate with a `for` statement over the range (`for range r let i`, see `faber explain for`), test membership with `n ∈ r`, and index a list with `xs[r]`

## Common mistakes

- Expecting `print r` to list the members: iterate with `for range r let i` for that
- Expecting the inclusive and exclusive forms to print alike: the glyph is part of the value
- Calling `r.length()` on a range — it is not a collection; iterate it or use `∈`

## Example

```fab
main {
    let range<int> exclusive ← 2 ‥ 5
    let range<int> inclusive ← 2 … 5
    print exclusive
    print inclusive
    let range<int> empty_run ← 3 ‥ 3
    print empty_run
    let range<int, 3> stepped ← 0 … 9 step 3
    print stepped
}
```

See also: [`‥`](‥.md), [`…`](….md), [`for`](for.md), [`∈`](∈.md).

Fetch list: https://faberlang.dev/agents/index.md
