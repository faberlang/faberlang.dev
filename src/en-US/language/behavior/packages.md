+++
title = "Packages and modules"
section = "language"
order = 14
sources = []
+++

Faber scales cleanly from a single `.fab` file or executable `fsh` script up to
a multi-module **package** described by `faber.toml`. Single files check, run,
test, and build directly with `faber check`, `faber run`, `faber test`,
`faber build`, and `fsh`; once a project spans multiple modules or declares
build/device settings, a `faber.toml` manifest turns the directory into one
analyzed package.

In a package, the compiler sees the whole module graph at once. Relative imports
resolve against sibling files, and names are brought in explicitly:

- `import from "./math"` binds the module namespace `math` (`math.double(21)`).
- `import from "./math" let m` binds the module namespace under an alias `m`.
- `import from "./math" let { double }` imports the named item `double` directly.
- `@ public` exports a declaration from its module.

Standard-library imports use the same form with embedded English module names:
`import from "norma:console"`, `import from "norma:fs"`, `import from "norma:json"`.

## Module scope is compile-time {#module-scope}

A top-level binding is a compile-time constant. `const int LIMIT = 255` at
module scope is settled while compiling; **module-level mutable state does not
exist**. Runtime state starts at `main` and lives inside functions. This is the
glyph law extended to the module: `=` at the top level is a compile-time fact,
and `←` at module scope is refused (`E1642`). Because top-level modules hold no
hidden startup code, a package can be analyzed, checked, emitted, or tested
without running arbitrary static initializers.

```toml
# faber.toml
[package]
name = "demo"
version = "0.1.0"

[paths]
source = "src"
entry = "main.fab"

[build]
kind = "bin"
target = "clif"

[locale]
locale = "en"
```

`faber init` scaffolds `[package]`, `[paths]`, and `[build] kind = "bin"`; the
`target` key (defaulting to native Cranelift `clif`) and `[locale]` table
(defaulting to `en`) are optional.

```faber locale=en
import from "norma:console"

fn double(int n) → int {
    return n * 2
}

main {
    console.print("§"(double(21)))
}
```

```text
$ faber run
42
```

A mutable binding at module scope is rejected because there is no runtime frame
for it to belong to:

```faber locale=en outcome=rejects
mut int counter ← 0
```

See [Packages](/toolchain/packages.html) for manifest keys and module
resolution, and [Command line](/toolchain/cli.html) for `faber init`,
`faber check`, `faber run`, `faber build`, `faber test`, and `fsh`.
