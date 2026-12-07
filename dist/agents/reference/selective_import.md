# selective_import

Selective imports bind exported members by name with a braced object pattern.

**Term** `selective_import` · **Section** KEYWORDS · **Also resolves** `selective imports`, `importa sit`

## Syntax

```
import from <source> [public] let { <member> [as <alias>], … }
```

## What this teaches

- Value bindings — `import from "norma:console" let { write_partial as output, write_bytes as output_bytes }` imports one exported value member per local; the pre-`as` identifier names an exported value in the imported file, the post-`as` identifier is the caller-owned local binding
- Values and types — functions and exported `const` constants bind as values; a type export binds the type itself, usable in type positions exactly like its qualified `module.Type` path (it is not a value, and `is` against it is rejected until cross-file type tests are designed)
- Ordinary locals — the bindings obey ordinary local-binding rules (duplicates, shadowing, lints), are locale-resolved through the imported module, and are never re-exports
- Member patterns use an object pattern; `public` before `let` re-exports each binding
- The member pattern is nonempty and has no trailing comma.
- Callable values — an imported function binds as an ordinary callable local, so it can be passed or called like any other function value

## Common mistakes

- expecting a type binding to be a value — `print Type` or `x is Type` on an imported type is an error
- expecting the bindings to re-export — only `public` bindings do

## Example

```fab
+++ toml
locale = "la"
+++ faber
import from "norma:console" let { write_partial as output, write_bytes as output_bytes }

fn write((string) → void sink, string name) → void {
    sink(name)
}

main {
    let string name ← "salve"
    print name
}
```

See also: [`import`](import.md), [`from`](from.md).

Fetch list: https://faberlang.dev/agents/index.md
