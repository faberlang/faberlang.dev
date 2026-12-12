# private

Marks a declaration as module-private (the default tier).

**Term** `private` · **Kind** `keyword` · **Category** `class`

## Syntax

```
@ private <declaration>
```

## Model

A module exposes only what it marks. The module-private tier is the default for
top-level declarations: an unmarked function, class or constant belongs to its
module alone, and `@ private` spells that default out. It states intent
and changes nothing, so it draws no warning. The importing side checks the same
fact: a name whose visibility is the module cannot be reached from another
module.

## Recommended Patterns

  - Leave helpers unmarked, or write `@ private` where the intent
        deserves to be explicit.
  - Mark only the entry points that consumers use
        (`@ public`); everything else stays private by default.
  - Hide class state with `@ private` on the member; members, unlike
        top-level declarations, are public unless marked.

## Common Mistakes

  - **Using a private name from another module
        (`E0568`):** `lib.hidden()` is refused because
        `hidden` is module-private; a selective import of it is
        `E0578`.
  - **Combining tiers on one declaration (`E1495`):**
        `@ public` together with `@ private` conflicts.
  - **Expecting `@ private` to mean more than the default:**
        it does not add a stronger boundary than the module.

## Grammar

```ebnf
annotation_sugar ::= '@' annotation_name (NEWLINE | NON_NEWLINE_TOKEN+ NEWLINE?)
```

## Example

```fab
import from "norma:console"

@ private
fn privatum() → string {
    return "privata"
}

main {
    console.out ⇇ "§\n"(privatum())
}
```

See also: [`public`](public.md), [`import`](import.md).

Fetch list: https://faberlang.org/agents/index.md
