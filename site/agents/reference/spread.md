# spread

Spreads an array or collection literal into its surrounding expression.

**Term** `spread` · **Kind** `keyword` · **Category** `list` · **Also** `...`

## Syntax

```
spread <expression>
```

## Model

`spread` (Latin `sparge`) splices the members of a list into the
list literal around it. The literal `[a, spread xs, b]` is the
concatenation
``` math
\langle a \rangle \;\frown\; xs \;\frown\; \langle b \rangle ,
```
a new list whose members are $`a`$, then each member of $`xs`$ in order, then $`b`$.
The result is a fresh list: changing `xs` afterwards does not change it.
Every spliced member must have the literal’s element type.

## Recommended Patterns

- Concatenate with `[spread first, spread second]`.
- Insert around existing members: `[1, spread media, 4]`.
- Take a shallow, independent copy of a list with
  `[spread xs]`.

## Common Mistakes

- **Spreading something that is not a list (`E1096`):**
  `[1, spread n]` with a `signed` is refused.
- **Splicing a different element type (`E0856`):**
  `["x", spread numbers]` mixes `string` and `signed`.
- **Using `...` (`E0397`):** there is no ASCII
  spelling; the word is `spread`.
- **Expecting a call to unpack positional arguments
  (`E1323`):** `f(1, spread xs)` counts the spread as one
  argument, so a function with three parameters is refused.

## Grammar

```ebnf
argument ::= template_argument | (call_marker | 'axis')? 'spread'? expression
template_argument ::= 'spread'? IDENTIFIER ':' expression
array_literal ::= '[' array_element_list? ']'
```

## Example

```fab
import from "norma:console"

main {
    let list<signed> media ← [2, 3]
    let list<signed> numeri ← [1, spread media, 4]

    for from numeri let n {
        console.out ⇇ "§\n"(n)
    }
}
```

See also: [`list`](list.md).

Fetch list: https://faberlang.org/agents/index.md
