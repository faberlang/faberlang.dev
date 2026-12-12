# internal

Member privacy: `@ private` is module-scoped, `@ internal` is package-scoped, and construction literals require every instance field to be visible.

**Term** `internal` · **Kind** `keyword` · **Category** `class`

## Syntax

```
class <Name> { @ internal <modifier> <type> <field> … }
```

## Model

Visibility is an access scope, and the scopes nest:
module ⊆ package ⊆ everyone. A
class member is public unless it is marked `@ private` (the defining
module) or `@ internal` (the defining package). An access is legal when
the site making it lies inside the member's scope. A construction literal
`Class { ... }` and an update `Class { ... } from source`
touch every field, so they are legal only where every instance field is
visible.

## Recommended Patterns

  - Keep state `@ private` and expose behaviour through public
        methods, with a same-file constructor function such as
        `create` for outside callers.
  - Use `@ internal` for members that the whole package shares but
        that must not leave it.
  - Test the hidden state from a co-located `+++ faber test`
        section, which sees the same private members as the module.

## Common Mistakes

  - **Reaching a private member from another module
        (`E1649` / `E1650` / `E1647`):** reading,
        writing and calling are each refused; from another package an
        `@ internal` member is refused the same way
        (`E1643`--`E1646`).
  - **Constructing a class with a hidden field
        (`E1648`):** the literal is rejected outside the defining
        module; export a constructor function instead.
  - **Writing `@ public` on a member (`W0047`):**
        members are already public, so the marker is a redundant-annotation
        warning.
  - **Mixing tiers on one declaration (`E1495`):**
        `@ public` together with `@ private` conflicts.

## Grammar

```ebnf
annotation_sugar ::= '@' annotation_name (NEWLINE | NON_NEWLINE_TOKEN+ NEWLINE?)
genus_member ::= annotation* (genus_field_decl | functio_method_decl) | kernel_decl | nondum_method_decl
```

## Example

```fab
import from "norma:console"

@ public
class Table {
    @ private
    mut int total
    @ private
    mut int count
    @ internal
    mut string name

    fn add(int value) → void {
        self.total ← self.total + value
        self.count ← self.count + 1
    }

    fn sum() → int {
        return self.total
    }

    fn size() → int {
        return self.tally()
    }

    @ private
    fn tally() → int {
        return self.count
    }
}

@ public
fn create(string name) → Table {
    return Table { total ← 0, count ← 0, name ← name }
}

main {
    mut Table t ← create("step")
    t.add(4)
    t.add(8)
    console.out ⇇ "§\n"(t.sum())
    console.out ⇇ "§\n"(t.size())
    console.out ⇇ "§\n"(t.name)

    let Table copied ← Table { name ← "copy" } from t
    console.out ⇇ "§\n"(copied.sum())
    console.out ⇇ "§\n"(copied.size())
    console.out ⇇ "§\n"(copied.name)
}
```

See also: [`class`](class.md), [`private`](private.md), [`internal`](internal.md).

Fetch list: https://faberlang.org/agents/index.md
