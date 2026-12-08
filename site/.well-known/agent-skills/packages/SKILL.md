---
name: "packages"
description: "Scaffold and drive Faber packages with faber init (edition balbus) and faber check, build, run, test, and format."
---

# Faber packages

## Use this skill when

- creating a new Faber package
- running the check loop
- wiring `faber.toml` and `src/`

## Scaffold and prove it

Write the smallest useful program: a package entry point that formats a
string and prints it through `norma:console`.

```bash
faber init hello
```

`faber init` creates `faber.toml`, a starter `src/main.fab` (using
`norma:console`), and a starter `src/main.proba` test file. Replace
`src/main.fab` with this English-spelling program:

```faber locale=en
import from "norma:console"

fn greet(string name) → string {
    let string msg ← "Hello, §!"(name)
    return msg
}

main {
    let string m ← greet("world")
    console.print(m)
}
```

```bash
faber check hello
faber run hello
```

`faber check` runs the front end: lexing, parsing, and type checking, far
enough to catch ordinary package mistakes without building a native binary.
`faber run` compiles and runs the package on the Cranelift JIT (`clif-jit`)
and prints `Hello, world!`. When a check fails, read the diagnostic code first.
Codes are stable search handles (`E####`, `W####`, `I####`):
`faber explain <CODE>` prints the entry.

One file uses one reader locale (thirteen locales are supported; untagged files
default to `en`). See https://faberlang.dev/agents/locales.md before writing
any other.

## Layout

`faber init hello` writes this layout and manifest:

```text
hello/
  faber.toml
  src/
    main.fab
    main.proba
```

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

A second source file is imported by path (`import from "./greet"`). See the
modules page.

`norma:*` resolves from the Norma standard library embedded in the binary
(`faber doc norma` lists all modules). Sibling libraries such as `Gradus`,
`Triga`, and `Tela` resolve via `--library-home <DIR>` (or `[paths] library_home`
in `faber.toml`), where `<DIR>` is the parent directory containing `<lib>/src`.

## Commands

| Command | Purpose |
|---|---|
| `faber check .` | Type-check. Exits 0 on the starter package. |
| `faber run .` | Compile and run on Cranelift JIT (`clif-jit`). Prints `Hello, world!`. |
| `faber build . -t clif` | Build a native binary via Cranelift (also `-t rust`, `-t c`, `-t go`, `-t ts`, `-t wasm`). |
| `faber test .` | Run test suites on Cranelift JIT (`src/*.proba` and `+++ faber test` sections). |
| `faber format .` | Report files that would change; `--write` applies. |
| `faber explain E0877` | Explain a diagnostic (`--json` for machine output). |
| `faber skill read faber-packages` | Read the embedded packages skill. |

## Docs

- https://faberlang.dev/agents/packages.md
- https://faberlang.dev/agents/program.md
- https://faberlang.dev/agents/modules.md
- https://faberlang.dev/agents/check.md

## Related

- skill: `install`
- skill: `language`
- skill: `corpus`
