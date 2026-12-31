# protected

Reserved visibility annotation rejected by semantic analysis.

**Term** `protected` · **Kind** `keyword` · **Category** `class`

## Syntax

```
@ protected
```

## Model

The visibility tiers are the chain
$`\mathrm{module} \subseteq \mathrm{package} \subseteq \mathrm{everyone}`$, spelled
`@ private`, `@ internal` and `@ public`. A
`protected` tier would mean access for subclasses, and Faber classes have
no inheritance, so there is nothing for it to name. The word is reserved: it
parses as an annotation and is refused with a diagnostic of its own. This
exemplum is a rejection test and is expected to fail.

## Recommended Patterns

- Choose among the three live tiers; use `@ internal` for access
  that spans the package but not beyond it.
- Share behaviour between types with an interface and with composition,
  not through a parent class.

## Common Mistakes

- **Writing `@ protected` (`E1483`):** the
  annotation is reserved and has no active visibility meaning.
- **Expecting subclass access:** there are no subclasses to grant
  it to.
- **Stacking visibility words (`E1495`):** one declaration
  takes one tier.

## Grammar

```ebnf
annotation_sugar ::= '@' annotation_name (NEWLINE | NON_NEWLINE_TOKEN+ NEWLINE?)
```

## Example

Expected rejection E1483. This visibility annotation is reserved.

```fab
import from "norma:console"

@ protected
fn protectum() → string {
    return "protecta"
}

main {
    console.out ⇇ "§\n"(protectum())
}
```

See also: [`public`](public.md), [`private`](private.md).

Fetch list: https://faberlang.org/agents/index.md
