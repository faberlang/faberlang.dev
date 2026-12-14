# faber

Marks declarations deprecated and configures scoped diagnostic policy under the reserved @ faber annotation root.

**Term** `faber` · **Kind** `annotation` · **Category** `annotation`

## Syntax

```
@ faber deprecated [since] [note] | @ faber allow/warn/deny(target, ...)
```

## Model

`@ faber` is the reserved channel through which source tells the
compiler about its own status. It carries two records.
`@ faber deprecated { ... }` stores a lifecycle
(since, note, replace, retired) on a
declaration, and each use from code that is not itself deprecated gets an
advisory (`I0009`) built from it. `@ faber allow(...)`,
`warn(...)` and `deny(...)` define a severity override
σ : diagnostic → {allow, warn,
deny} that holds inside the annotated declaration only. A target is
a group (`deprecated`, `future-incompat`, `perf`,
`style`, `all`) or a diagnostic code. Compilation applies the
override (`faber run`, `faber build`); `faber check`
prints each diagnostic at its default severity. An error is never downgraded.

## Recommended Patterns

  - Deprecate with a migration path:
        `@ faber deprecated { since = "1.28", replace = "current_value" }`,
        and keep the old function `@ public` until it is retired.
  - Name the edition that removes it with `retired`; until then each
        use is an advisory, from then on a use is an error.
  - Scope an override to the smallest declaration that needs it, as
        `@ faber allow(deprecated)` on the one caller, so the rest of the
        module keeps its default severities.

## Common Mistakes

  - **Writing an unknown directive or edition (`E1792`):**
        `@ faber bogus`, a bare `@ faber`, or
        `retired = "9999"` are refused.
  - **Naming an unknown target (`E1793`):**
        `allow`, `warn` and `deny` accept a group or a
        registered code, so `allow(bogus_group)` is refused.
  - **Declaring a class named `faber` under
        `@ annotation` (`E1445`):** the name is a reserved
        compiler family.
  - **Keeping the old root (`I0010`):**
        `@ radix deprecated "..."` still works but is deprecated in
        favour of `@ faber`.

## Grammar

```ebnf
faber_annotation ::= '@' 'faber' faber_directive NEWLINE?
faber_deprecated_directive ::= 'deprecated' (STRING STRING? | '{' annotation_field_list? '}')?
faber_diagnostic_directive ::= ('allow' | 'warn' | 'deny') '(' faber_diagnostic_target (',' faber_diagnostic_target)* ')'
```

## Example

```fab
import from "norma:console"

@ public
@ faber deprecated { since = "1.28", note = "use current_value", replace = "current_value" }
fn legacy_value() → int {
    return 42
}

@ public
@ faber allow(deprecated)
fn read_legacy() → int {
    return legacy_value()
}

main {
    console.out ⇇ "§\n"(read_legacy())
}
```

See also: `annotation`, [`unstable`](unstable.md).

Fetch list: https://faberlang.org/agents/index.md
