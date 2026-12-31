# ref

Binds a read-only view or introduces iteration over keys.

**Term** `ref` · **Kind** `keyword` · **Category** `loop`

## Syntax

```
ref T view ← source | fn f(ref T x) | for ref xs let k { … }
```

## Model

A collection $`c`$ carries a key set $`K(c)`$ next to its values: the indices
$`\{0, \dots, n-1\}`$ of a list, the keys of a map. The `ref` loop mode
walks $`K(c)`$, not the values, and it only reads: `for ref c let k`
binds each $`k \in K(c)`$ and leaves $`c`$ unchanged. The value at a key is read
back through $`c[k]`$. The walk order of a map’s keys is unspecified, which is
why the exemplum checks but does not pin its output.

## Recommended Patterns

- Use `for ref xs let i` when the loop needs positions or keys,
  then read `xs[i]` (or `m[k]`) inside the body.
- Use `for from xs let x` when only the values matter, and
  `for from xs at [i] let x` when both position and value are
  needed.

## Common Mistakes

- **Expecting values from `for ref`
  (`E0877`):** the binder is an index or key, so using it where
  an element is required is a type mismatch.
- **Changing the walked collection (`E1192`):**
  `xs.append(i)` inside `for ref xs let i` is rejected,
  because it would change the shape of the collection being walked.
- **Using `for k in m` (`E0181`):** the mode word
  comes right after `for`: `from`, `ref` or
  `range`.

## Grammar

```ebnf
itera_stmt ::= 'for' (itera_clause (',' itera_clause)* | 'ref' expression) apud_clause? filum_clause? (('mut' | 'let') itera_binding)? (('while' | 'until') expression)? ('if' expression)? statement_body cape_clause?
```

## Example

```fab
import from "norma:console"

main {
    let map<string, signed> persona ← { "nomen": 1, "aetas": 30 }

    for ref persona let clavis {
        console.out ⇇ "§\n"(clavis)
    }

    let list<signed, [3]> numeri ← [10, 20, 30]

    for ref numeri let index {
        console.out ⇇ "§\n"(index)
    }
}
```

See also: [`from`](from.md), [`mut (function)`](mut-function.md).

Fetch list: https://faberlang.org/agents/index.md
