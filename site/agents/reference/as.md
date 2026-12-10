# as

Introduces an alias name.

**Term** `as` · **Kind** `keyword` · **Category** `package`

## Syntax

```
<name> as <alias>
```

## Model

`as` (la `ut`) is renaming: it binds a new local name to an
existing one without changing what is named, the substitution
[ new/old ] of α-conversion. It appears in three
slots that share one shape, `name as alias`: a member of a selective
import (`import from "./lib" let { saluta as hello }`), a field in a
destructuring pattern (`let { x as a } ← p`), and a function
parameter (`string loc as place`). After the rename only the alias is
bound in the scope; the original name is not.

The exemplum's body declares a plain parameter and calls it by position; the
alias is the optional tail of that same parameter rule.

## Recommended Patterns

  - Rename an imported member to avoid a clash or to shorten it:
        `let { saluta as hello }`.
  - Bind a destructured field under a clearer local name:
        `let { x as a, y as b } ← p`.
  - Leave `as` out when the name is already right.

## Common Mistakes

  - **Using the original name after renaming
        (`E0510`):** with `string loc as place`, the body must
        read `place`; `loc` is unknown.
  - **Using one alias twice (`E0563`, `E0559`):** in an
        import list or a pattern, two members cannot take the same new name.
  - **Writing the Latin word in an English file
        (`E0174`):** `string loc ut place` reads `ut` as a
        name and the list loses its separator; English writes `as`.
  - **Calling with labels (`E0191`):** an alias does not make
        the parameter nameable at the call; `greet(loc: "Roma")` is
        refused because labels belong to template calls.

## Grammar

```ebnf
parameter ::= 'rest'? 'axis'? type_annotation name_slot ('as' IDENTIFIER)? ('coalesce' expression)?
```

## Example

```fab
import from "norma:console"

fn greet(string loc) → string {
    return loc
}

main {
    console.out ⇇ "§\n"(greet("Roma"))
}
```

See also: [`from`](from.md), [`args`](args.md).

Fetch list: https://faberlang.dev/agents/index.md
