# Modules

A second source file is imported by its relative path. `greet.fab` marks
`greet` with `@ public`. `main.fab` imports that file and calls it.

`faber.toml`:

```toml
[package]
name = "hello"
version = "0.1.0"
edition = "balbus"

[paths]
source = "src"
entry = "main.fab"

[build]
kind = "bin"
```

`src/greet.fab`:

```faber locale=en
@ public
fn greet(string name) → string {
    return "Hello, §!"(name)
}
```

`src/main.fab`:

```faber locale=en mode=package
import from "./greet"
import from "norma:console"

main {
    console.print("§"(greet.greet("world")))
}
```

`faber check .` exits 0. `faber run .` prints `Hello, world!`.

## Import forms

The canonical namespace import binds the module's last path segment
automatically (`import from "./greet"` binds `greet`; `import from "norma:text"`
binds `text`). Explicit forms rename or select members:

- `import from "./greet" let g` — bind the namespace as `g`.
- `import from "./greet" let { greet, format_name as fmt }` — selective member import.
- `import from "./greet" public let { greet }` — re-export from the current module.
- `import from "@owner/pkg:mod"` — portable scoped library import (resolved from `~/.faber/libraries/@owner/pkg`, or aliased via `[dependencies]` in `faber.toml`).

The older trailing-name form (`import from "./greet" greet` without `let`) is
retired (`W0059`).

## Target imports

A target word in place of `from` imports a module of that target language, with
an explicit binding (`E0444` if omitted): `import python "math" let math`. The
program then builds only for that target (`faber build -t python`); `faber check`,
`faber run` and every other target refuse it with `E1438`. A value from such a
module enters a scalar cell (`f64`, `string`) directly; storing it in a list,
map, or other structural cell requires an explicit conversion (`↦` or `↤`;
`E0897` otherwise).

An import of a library or Norma module that does not exist is `E1739` on every
target, before any code is emitted.

Fetch list: https://faberlang.org/agents/index.md
