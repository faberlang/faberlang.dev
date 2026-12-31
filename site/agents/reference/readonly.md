# readonly

Constrains a function not to mutate its receiver or parameters.

**Term** `readonly` · **Kind** `keyword` · **Category** `function`

## Syntax

```
fn <name>(...) readonly → <type>
```

## Model

`readonly` is a contract on writes. If $`W(f)`$ is the set of places a
call to $`f`$ may modify, then `readonly` requires
$`W(f) \subseteq \mathrm{Locals}(f)`$: the body may change bindings it creates
itself, and never its parameters, its receiver, or anything it captures. It
restricts writes only. Output and other host effects are still allowed, so
`readonly` is not purity.

## Recommended Patterns

- Mark inspection functions and methods `readonly` so a caller
  knows the arguments and the receiver are left alone:
  `fn peek() readonly → signed`.
- Compute with fresh locals inside the body, as `inspect` does
  with `mut signed y ← x`.
- On a closure, write the qualifier in the type and on the literal:
  `() capture readonly → signed`.

## Common Mistakes

- **Declaring a `mut` parameter (`E0987`):** a
  writable parameter contradicts the contract.
- **Mutating the receiver, a parameter or an outer binding
  (`E0988`):** `self.n ← 3` in a `readonly`
  method is refused, and so is calling a method that mutates.
- **Reading `readonly` as `pure`:** a
  `readonly` function may still print; use `pure` to
  forbid host effects.

## Grammar

```ebnf
func_modifier ::= 'arena' | 'args' IDENTIFIER | 'errors' IDENTIFIER | 'exit' (IDENTIFIER | NATURAL) | 'static' | 'readonly' | 'throws' | 'options' IDENTIFIER | 'pure'
callable_purity ::= ('capture' | 'static' | 'readonly' | 'pure')+
```

## Example

```fab
@ public
fn inspect(signed x) readonly → signed {
    mut signed y ← x
    y ↑
    return y
}

@ public
fn run(signed x) → signed {
    let () readonly capture → signed step ← fn () readonly capture → signed {
        mut signed t ← x
        t ↑
        return t
    }
    return step()
}
```

See also: [`throws`](throws.md).

Fetch list: https://faberlang.org/agents/index.md
