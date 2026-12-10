# mut (function)

Marks a mutable borrowed parameter.

**Term** `mut (function)` · **Kind** `keyword` · **Category** `function`

## Syntax

```
mut <type> <name>
```

## Model

A `mut` parameter is passed by reference with write-back: the call names
a writable place p, and the callee's writes to the parameter are writes to
p, so the store changes from σ to σ[ p ↦ v' ]. It is the
mutating counterpart of the unmarked parameter, which is read-only, and of
`copy` and `own`, which hand the callee a value of its own. The
marker is spelled `mut` in English and `in` in Latin.

## Recommended Patterns

  - Echo the marker at the call, `summa(mut xs)`, so the writable
        argument is visible at the call site.
  - Use it for an in-place update of a scalar or a container:
        `fn bump(mut int n) → void { n ↑ }`.
  - Return a value instead when the function has a single result; reserve
        `mut` for state the caller already owns.

## Common Mistakes

  - **Leaving out or changing the marker (`E1550` /
        `E1549` / `E1551`):** a `mut` parameter needs
        `mut` at the call, `own` against it is a mismatch, and
        `mut` against an unmarked parameter is refused.
  - **Passing something that is not a writable place
        (`E1504`):** a `let` binding or a literal cannot be
        passed as `mut`.
  - **Passing one place twice (`E1532`):**
        `f(mut x, mut x)` borrows `x` mutably twice.
  - **Declaring `mut` and never writing it
        (`W0020`):** an unmodified `mut` parameter draws a
        warning, and a `readonly` function cannot have one
        (`E0987`).

## Grammar

```ebnf
owned_type ::= ('ref' | 'mut' | 'own' | 'copy')? base_type
call_marker ::= 'ref' | 'mut' | 'own' | 'copy'
```

## Example

```fab
import from "norma:console"

fn summa(mut list<int> values) → int {
    return values.sum()
}

main {
    mut list<int> xs ← [1, 2, 3]
    console.out ⇇ "§\n"(summa(mut xs))
}
```

See also: [`ref`](ref.md), [`from`](from.md).

Fetch list: https://faberlang.org/agents/index.md
