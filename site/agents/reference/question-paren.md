# ?(

A `?(` call runs only when the function value is present, and gives `none` when it is absent.

**Term** `?(` · **Kind** `operator` · **Category** `type`

## Syntax

```
<expression>?(<args>)
```

## Model

`f?(x)` applies an optional function value. If `f` is present
the call runs and its result is carried into the option; if `f` is
`none` the call does not run and the result is `none`:
``` math
f\,\texttt{?(x)} \;=\;
  \begin{cases}
    f(x), & f \text{ present},\\
    \texttt{none}, & f = \texttt{none}.
  \end{cases}
```
The result type is therefore $`T \cup \texttt{none}`$ even when `f` returns
a plain $`T`$, and absence stays visible in the type instead of becoming a
default value.

## Recommended Patterns

- Declare the callback as an optional function type,
  `let Op ∪ none f`, and call it with `f?(x)`.
- Supply the default for the absent case with `coalesce`:
  `absent?(5) coalesce (-1)`.
- Name the function type once with `type Op = (signed) → signed`.

## Common Mistakes

- **Calling the optional value directly (`E1314`):**
  `g(5)` on a `Op ∪ none` is refused; the callee may be
  absent.
- **Expecting an absent function to give a default value:** it gives
  `none`; `coalesce` supplies the default.
- **Storing the result in a plain slot (`E0974`):** the result
  is `signed ∪ none`, so the slot must be optional or the result
  defaulted.

## Grammar

```ebnf
optional_suffix ::= '?' NO_NEWLINE IDENTIFIER | '?[' expression ']' | '?(' argument_list ')'
```

## Example

```fab
import from "norma:console"

type Op = (signed) → signed

main {
    let Op ∪ none present ← fn (signed x) → signed ∴ x * 2
    let Op ∪ none absent ← null
    console.out ⇇ "§\n"(present?(5))
    console.out ⇇ "§\n"(absent?(5))
    console.out ⇇ "§\n"(absent?(5) coalesce (-1))
    let signed ∪ none found ← present?(1)
    console.out ⇇ "§\n"(found)
}
```

See also: [`?`](question.md), [`?[`](question-bracket.md).

Fetch list: https://faberlang.org/agents/index.md
