# unstable

Marks an interface method as planned but unavailable for a target.

**Term** `unstable` · **Kind** `annotation` · **Category** `annotation`

## Syntax

```
@ unstable [target] [reason]
```

## Model

An interface fixes the methods a type must offer. Availability is a second,
per-target relation avail(m, t) ∈ {⊤, ⊥}, and
`@ unstable` records ⊥ for a method or function that is declared
but not implemented yet. With a `target` field the gate holds only when
compiling for that target; without one it holds everywhere. The compiler keeps
the declaration, so the interface and its callers can be written now, and
refuses a call instead: `E1439` for a function, `E1440` for a
method, quoting the reason from the `ratio` field. A gate with a
`target` is checked when a target is known, as in
`faber check --target rust`. Here the method is never called, so the
program still runs.

## Recommended Patterns

  - Declare the planned method in the interface with
        `@ unstable { target = rs, ratio = "..." }` so the other
        targets keep working, and delete the annotation when the method lands.
  - Always give the reason: it is quoted back in the diagnostic.
  - A top-level function under `@ unstable` may omit its body:
        `fn planned(int n) → int`.

## Common Mistakes

  - **Calling a gated declaration (`E1439`,
        `E1440`):** the call is refused for the gated targets.
  - **Leaving a body out without the annotation
        (`E0327`):** only a declaration marked `@ unstable` may
        be signature-only.
  - **Naming the wrong target:** the gate matches only the named
        target, so `target = go` does not stop a call when building for
        `rust`.

## Grammar

```ebnf
nondum_annotation ::= '@' 'unstable' (NEWLINE | NON_NEWLINE_TOKEN+ NEWLINE?) | '@' 'unstable' '{' annotation_field_list? '}'
braced_annotation ::= '@' annotation_name '{' annotation_field_list? '}'
```

## Example

```fab
import from "norma:console"

interface tempus {
    @ unstable { target = rs, ratio = "timer handles are not implemented yet" }
    fn siste(int handle) → void
}

main {
    console.out ⇇ "§\n"("nondum implendum declared")
}
```

See also: [`interface`](interface.md), [`@`](annotation.md).

Fetch list: https://faberlang.org/agents/index.md
