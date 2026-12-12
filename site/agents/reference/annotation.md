# @

Introduces an annotation for the following declaration or statement.

**Term** `@` · **Kind** `annotation` · **Category** `annotation` · **Also** `annotation`

## Syntax

```
@ <name>
```

## Model

An annotation is metadata about a declaration, not a statement that runs. A
stack of annotations a_1 … a_n written directly above a declaration d
pairs them, d ↦ (d, {a_1, …, a_n}), and the compiler and the
tools read that pair: visibility, command-line shape, deprecation,
availability. `@ name` starts one and binds to the *next*
declaration only. The line form, `@ name value`, runs to the end of the
line; the braced form, `@ name { field = value }`, carries named
fields. A name is either a compiler-owned family (`public`,
`cli`, `unstable`, `faber`, ...) or a contract class the
program declares itself with `@ annotation`.

The program in this exemplum carries no annotation: it shows only the file
shape, a frontmatter header followed by a plain program. The related entries
show annotated code.

## Recommended Patterns

  - Put each annotation on its own line directly above the declaration it
        describes, as in `@ public` followed by
        `fn ping() → string`.
  - Use the line form for one positional value
        (`@ version "0.1.0"`) and the braced form for named fields
        (`@ command { name = "greet" }`).
  - Declare your own marker with `@ annotation { target = fn }`
        on a class, then apply it as `@ marker { name = "x" }`.

## Common Mistakes

  - **Writing the declaration on the annotation's line
        (`E0353`):** `@ public fn f() → int { ... }` is refused
        because the line form ends at the newline.
  - **Inventing an annotation name (`E1451`):** a name that is
        neither a compiler family nor a declared `@ annotation`
        contract is an unknown annotation contract.
  - **Stacking tiers that disagree (`E1495`):**
        `@ public` and `@ internal` on one declaration conflict.
  - **Annotating the wrong declaration (`E0787`):** the stack
        binds to whatever follows it, so a `@ cli` written above a
        `@ command` function annotates that function, not the entry
        point.

## Grammar

```ebnf
annotation ::= nucleum_annotation | faber_annotation | radix_annotation | braced_annotation | annotation_sugar
annotation_sugar ::= '@' annotation_name (NEWLINE | NON_NEWLINE_TOKEN+ NEWLINE?)
braced_annotation ::= '@' annotation_name '{' annotation_field_list? '}'
```

## Example

```fab
import from "norma:console"

fn ping() → string {
    return "pong"
}

main {
    console.out ⇇ "§\n"(ping())
}
```

See also: [`unstable`](unstable.md), [`cli`](cli.md), [`futura`](async.md).

Fetch list: https://faberlang.org/agents/index.md
