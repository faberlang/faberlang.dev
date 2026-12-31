# never

Primitive never type for code paths that do not return normally.

**Term** `never` · **Kind** `keyword` · **Category** `type`

## Syntax

```
never
```

## Model

`never` is the empty type $`\bot`$: it has no values, so a function that
returns it cannot return at all, and every control path of its body must
diverge. Because the empty set maps into every set, a call to such a function
satisfies any expected type: after `fail("a")` the path has ended, and
`let never x ← fail("a")` and `→ signed` functions that end in such a
call are accepted. The type exists for panics and aborts such as
`panic message`.

## Recommended Patterns

- Declare a helper that always aborts as `fn fail(string message) → never`.
- Call it in the failing branch so the other branch continues, as in
  `if bad { fail("...") }`.

## Common Mistakes

- **Returning a value (`E1040`):** `return 1` in a
  `never` function does not match its signature.
- **Diverging on only some paths (`E1512`):** a function
  whose `if` calls `panic` but falls through otherwise
  does not diverge on every path, and a `signed` function that calls
  `fail` in one branch still needs a `return` on the other.
- **Using `throw` for divergence (`E0889`):**
  `throw` needs an enclosing function with a `⇥` error
  channel; `never` is not that channel.

## Grammar

```ebnf
base_type ::= hole_type | function_type | param_int_type | param_float_type | param_decimal_type | param_bits_type | bounded_text_type | width_type_sugar | ratio_type | punctum_type | 'size' | 'stream' '<' type_annotation alternate_exit_clause? '>' | failable_promissum_type | qualified_type type_arguments?
```

## Example

```fab
@ public
fn fail(string message) → never {
    panic message
}
```

See also: [`panic`](panic.md), [`exit`](exit.md).

Fetch list: https://faberlang.org/agents/index.md
