# Program

The smallest package that checks. `faber init hello` writes `faber.toml`,
`src/main.fab` (using `faber:console`), and a starter `src/main.proba` test
file.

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

`src/main.fab`:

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

```bash
faber check .
faber run .
```

`faber check .` exits 0. It runs lexing, parsing, and type checking without
building a native binary. `faber run .` compiles and runs the package on the
Cranelift JIT (`clif-jit`) and prints `Hello, world!`.

Use `faber:console` (`console.print(...)` or `console.out ⇇ "§\n"(...)`) for
program output; the legacy `print` statement is deprecated (`W0064`).

A source file may also carry its own tests and expected output after the
program, each part under a whole-line marker. `check`, `run` and `build` read
only the program section; `faber test .` runs `src/*.proba` files and
`+++ faber test` sections, which see the program's `@ public` items.

```text
+++ toml
locale = "en"

+++ faber
import from "faber:console"

@ public
fn double(signed x) → signed {
    return x * 2
}

main {
    console.print("§"(double(21)))
}

+++ faber test
test "doubles" {
    assert double(21) ≡ 42
}

+++ text stdout
42
```

Next: https://faberlang.org/agents/functions.md
