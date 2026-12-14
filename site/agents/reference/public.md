# public

Marks an import as re-exported from the current module.

**Term** `public` · **Kind** `keyword` · **Category** `class`

## Syntax

```
import from <source> public <name>
```

## Model

The importable surface of a module is the set of its declarations that are
marked public: exports(M) = {  d ∈ M  |  vis(d) ≠
private  }. `@ public` puts a top-level function or class on that
surface, and an importer sees exactly that set. Unmarked top-level declarations are module-private, so `@ public`
is the one marker a module needs to share something.

## Recommended Patterns

  - Mark the few declarations that consumers call and leave the rest
        unmarked: `@ public fn publicum() → string`.
  - Use `@ internal` instead when the declaration should be
        reachable inside the package only.
  - Do not mark class members `@ public`; members are public
        already.

## Common Mistakes

  - **Expecting an unmarked declaration to be importable
        (`E0568` / `E0578`):** the importer is refused, and a
        selective import of it names a member the module does not export.
  - **Marking a member (`W0047`):** `@ public` on a
        class member is a redundant-annotation warning.
  - **Combining it with another tier (`E1495`):**
        `@ public` together with `@ private` on one declaration
        conflicts.

## Grammar

```ebnf
publica ::= 'public'
annotation_sugar ::= '@' annotation_name (NEWLINE | NON_NEWLINE_TOKEN+ NEWLINE?)
```

## Example

```fab
import from "norma:console"

@ public
fn publicum() → string {
    return "publica"
}

main {
    console.out ⇇ "§\n"(publicum())
}
```

See also: [`private`](private.md), [`import`](import.md).

Fetch list: https://faberlang.org/agents/index.md
