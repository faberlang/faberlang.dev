# →

Success return type and recoverable alternate-exit type in function signatures.

**Term** `→` · **Kind** `operator` · **Category** `function`

## Syntax

```
fn <name>(<params>) → <type> | fn <name>(<params>) → <success> ⇥ <error>
```

## Model

A signature separates two exits. The normal return, written
`→ R`, hands a value of type $`R`$ to the caller. The recoverable exit,
written `⇥ T`, diverts control with a value of type $`T`$ and hands
nothing to the call site. A declaration `fn f(A) → R ⇥ T` therefore
draws its outcomes from two disjoint channels:
``` math
A \;\longrightarrow\;
  \{\, \texttt{→}\ R \,\} \;\sqcup\; \{\, \texttt{⇥}\ T \,\}.
```
The call expression itself has type $`R`$; the $`T`$ side is not part of the value
and must be discharged where the call is written. Either clause may be left
out, and the same pair appears in function types such as
`(signed) → signed ⇥ string`.

## Recommended Patterns

- Put the error channel in the signature (`→ signed ⇥ string`) and
  leave the body to `throw` a value of that type.
- Discharge a failable call with the lightest handler that fits:
  `f(x) ⊥ default` for an inline fallback,
  `do { ... } catch err { ... }` for recovery, or a `⇥`
  clause on the caller to pass the failure outward. In `main` an
  unhandled failure ends the run with the thrown value.
- Write function-typed parameters with the same arrow,
  `fn apply((signed) → signed f, signed x) → signed`.

## Common Mistakes

- **Throwing without a `⇥` clause (`E0889`):**
  `throw` needs an enclosing function that declares the channel.
- **Throwing the wrong type (`E0890`):** the thrown value
  must have the type written after `⇥`.
- **Calling a failable function unhandled outside `main`
  (`E1137`):** use `⊥ default`, a `do`/`catch`
  block, or a `⇥` clause on the caller.
- **Writing the ASCII arrow (`E0327`):**
  `fn f(signed a) -> signed { ... }` is read as a function with no
  body; the return arrow is the single glyph `→`.

## Grammar

```ebnf
return_clause ::= '→' type_annotation
alternate_exit_clause ::= '⇥' type_annotation
function_type ::= '(' type_list? ')' callable_purity? '→' type_annotation alternate_exit_clause?
```

## Example

```fab
import from "norma:console"

fn saluta() → string {
    return "salve"
}

fn divide(signed a, signed b) → signed ⇥ string {
    if b ≡ 0 {
        throw "division by zero"
    }

    return a / b
}

fn tutum(signed a, signed b) → signed {
    do {
        return divide(a, b)
    }
    catch err {
        console.err ⇇ "§\n"(err)
        return 0
    }
}

main {
    console.out ⇇ "§\n"(saluta())
    console.out ⇇ "§\n"(tutum(10, 2))
    console.out ⇇ "§\n"(tutum(10, 0))
}
```

See also: [`⇥`](exit-arrow.md), [`fn`](fn.md), [`return`](return.md), [`throw`](throw.md), [`catch`](catch.md).

Fetch list: https://faberlang.org/agents/index.md
