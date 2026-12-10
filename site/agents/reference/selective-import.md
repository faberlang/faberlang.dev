# selective_import

Selective imports bind exported members by name with a braced object pattern.

**Term** `selective_import` · **Kind** `keyword` · **Category** `package` · **Also** `selective imports`, `import let`, `importa sit`

## Syntax

```
import from <source> [public] let { <member> [as <alias>], … }
```

## Model

A module is a table of exported names, and `let { a as b }` is a
projection: it picks the named members out of that table and binds each one to
a local name. The name before `as` is the name exported by the imported
module; the name after `as` is the local binding. Without `as`
the name stays the same. Public functions and constants are bound as values;
an exported type is bound as a type, and in type positions it is used the same
way as the qualified path `module.Type`. The bindings are ordinary
locals: duplicates, shadowing and warnings behave as usual, and they are never
re-exported unless `public` is written before `let`. (Latin
`importa ex "…" sit { … }`.)

The example imports `write_partial as output` and
`write_bytes as output_bytes` from `"norma:console"`; an
imported function is bound as a callable value that another function can take
as a parameter, just as `emit` here takes a function `sink`.

## Recommended Patterns

  - Import a few members by name,
        `import from "./lib" let { greet as hello, SIDES }`, where an
        exported name has to give way to another name.
  - Pass a bound function around as a value, or call it like any other
        function.
  - Write `public` before `let` only when the bindings are
        meant to be re-exported.

## Common Mistakes

  - **A member that is not exported (`E0578`):**
        `let { missing }` names something the module does not export;
        the same holds for a private member.
  - **An empty list or a trailing comma (`E1686`,
        `E1688`):** the pattern must be non-empty and have no trailing
        comma.
  - **Reusing an alias (`E0563`):**
        `let { a as x, b as x }` binds two members to the same name.
  - **Mixing in the Latin spelling (`W0001`,
        `E0411`):** one file uses one locale; the Latin words of this
        form in an English file are refused, so write `import from` and
        `let`.
  - **Taking a type for a value:** an imported type is bound as a
        type; where `⊨` is used, the type is the right operand, not a
        value.

## Grammar

```ebnf
selective_import ::= 'let' object_pattern | 'const' import_value_binding (',' import_value_binding)*
pattern_property ::= 'rest'? IDENTIFIER ('as' IDENTIFIER)?
```

## Example

```fab
import from "norma:console" let { write_partial as output, write_bytes as output_bytes }

import from "norma:fault"

fn emit((string) → void ⇥ fault.IoFault sink, string name) → void ⇥ fault.IoFault {
    sink(name)
}

main {
    let list<b8> newline ← [10]
    emit(output, "salve")
    output_bytes(newline)
}
```

See also: [`import`](import.md), [`from`](from.md).

Fetch list: https://faberlang.dev/agents/index.md
