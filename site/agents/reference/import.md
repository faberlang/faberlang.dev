# import

Imports names from another module or package source, including the `norma:*` stdlib.

**Term** `import` · **Kind** `keyword` · **Category** `package` · **Also** `fs`, `read_file`, `norma`, `console`, `process`

## Syntax

```
import from <source> [public] [let <name> | let { <member> [as <alias>], … }]
```

## Model

A module is a record of the names it exports, and `import` is the
operation that brings part of that record into scope. A file's top-level
declarations are private unless marked `@ public`, so an import can only
reach the exported fields; the importer names what it takes and nothing else
leaks. The source string says where the record comes from:
`"norma:console"` is the standard library embedded in the compiler,
`"./auxilium"` is a sibling module relative to the importing file, and
`"provider:module"` is a module of a library package.

`import from "./auxilium"` binds the whole module under its default
name, the file name, so `auxilium.saluta("Marcus")` reads the exported
function `saluta`. `let name` chooses another binding name, and
`let { a, b as c }` binds members directly (the selective form has its
own exemplum).

## Recommended Patterns

  - Import the console with `import from "norma:console"` and write
        through `console.out`; the `print` statement this
        exemplum uses is deprecated (`W0064`).
  - Mark what other files may use `@ public`; keep the rest private
        and the compiler will report an unused private function.
  - Find standard-library modules with `faber doc norma` and read one
        with `faber doc norma:console`. Module names are English in every
        locale.

## Common Mistakes

  - **Reaching for a member that is not exported
        (`E0568`, `E0538`, `E0578`):** a private member
        through a namespace is `E0568`, a name the module does not have
        is `E0538`, and either one in a selective import is
        `E0578`.
  - **Using a Latin module name (`E1739`):**
        `norma:solum` is not a module; the name is `norma:fs`.
        `norma:math` is retired (`E1873`); scalar math is in the
        language.
  - **Using the old wildcard** `* as name`: it is retired
        (`W0059`); write `import from "..." let name`.
  - **Treating `fs`, `read_file`, `console` or
        `process` as language terms:** they are standard-library modules
        and functions, imported from `norma:*`.

## Grammar

```ebnf
importa_sugar ::= 'import' 'from' STRING publica? (named_import | wildcard_import | selective_import)? | 'import' import_target STRING publica? (named_import | wildcard_import | selective_import)?
```

## Example

```fab
import from "norma:console"

import from "./auxilium"

main {
    console.out ⇇ "§\n"( auxilium.saluta("Marcus"))
}
```

See also: [`from`](from.md), [`public`](public.md), [`as`](as.md).

Fetch list: https://faberlang.org/agents/index.md
