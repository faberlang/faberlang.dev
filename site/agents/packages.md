# Packages

A package is `faber.toml` plus the source under `src/`. `faber init hello`
writes `faber.toml`, a starter `src/main.fab` using `faber:console`, and a
starter `src/main.proba` test file.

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

```faber locale=en
import from "faber:console"

fn greet(string name) → string {
    let string msg ← "Hello, §!"(name)
    return msg
}

main {
    let string m ← greet("world")
    console.print(m)
}
```

`faber check .` exits 0. `faber run .` compiles and runs on the Cranelift JIT
(`clif-jit`) and prints `Hello, world!`.

## Libraries and `--library-home`

`faber:*` standard-library modules resolve from Norma, with an embedded fallback in
the `faber` binary (an unknown library module reports `E1739`). Sibling
libraries such as `Triga` and `Tela` resolve from a local library
home directory passed with `--library-home <DIR>` (or configured via
`[paths] library_home = "..."` in `faber.toml`), where `<DIR>` is the parent
directory containing `<lib>/src`. `faber doctor` prints the resolved library
home and per-library availability.

## Common package commands

- `faber check .` — front-end check (no native binary link); add `--device cpu|metal|cuda|amd` to check device lowering.
- `faber run .` — compile and run on Cranelift JIT (`clif-jit`), or add `--target go|swift|python|isa` to build and run via a backend.
- `faber build . -t clif` — compile a native binary with Cranelift (other targets depend on the installed emitter and toolchain; inspect `faber targets`).
- `faber test .` — run test suites (`src/*.proba` and `+++ faber test` sections) on Cranelift JIT (`--json` for machine output).
- `faber format .` — report files that would change; `--write` applies.
- `faber migrate .` — check or apply (`--write`) edition and deprecation rewrites (`faber migrate --list`).
- `faber explain E0877` — explain any diagnostic code, keyword, type, or glyph.

A second source file is https://faberlang.org/agents/modules.md.

Fetch list: https://faberlang.org/agents/index.md
