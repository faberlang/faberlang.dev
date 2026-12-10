# Entry

`main { … }` is the standard program entry (see
https://faberlang.org/agents/program.md). For raw command-line arguments, write
`main args args { … }`: `args` is a `list<string>` where **`args[0]` is the
first user argument**, not the executable name:

```faber locale=en
import from "norma:console"

main args args {
    console.print("count: §"(args.length()))
}
```

For structured CLI parsing with flags and operands, annotate `main args argv`
with `@ cli`, `@ option`, and `@ operand`:

```faber locale=en
import from "norma:console"

@ cli { name = "echo" }
@ description "Prints text"
@ operand { rest = true, type = string, binding = words }
main args argv {
    for from argv.words let word {
        console.print(word)
    }
}
```

## Exit codes

`exit N` after `main` sets the process exit code. The body runs first and
keeps its output; `exit 2` does not stop it early. `faber run` and every
executable target (`clif`, `rust`, `c`, `go`, `ts`, `swift`, `python`) end
with that code; a plain `main` exits `0`. The code must be in `0..=255`: a
constant outside that range is `E0948`, and a runtime value outside it traps.

```faber locale=en
import from "norma:console"

main exit 2 {
    console.print("done")
}
```

## Scripts (`#!` and `fsh`) and device entries (`kernel`)

Executable Faber scripts can begin with a line-1 `#!` shebang before `+++ toml`
and run directly on the Cranelift JIT via `fsh` (`faber shell`):

```text
#!/usr/bin/env fsh
+++ toml
locale = "en"

+++ faber
import from "norma:console"
import from "norma:process"

main {
    console.print("args: §"(process.argv().length()))
}
```

For inline snippets on release binaries, use `fsh -c '<statements>'` or
`fsh -e '<program>'`.

Device compute entry points are declared with the `kernel` head (marked
`@ public` when called from host code) rather than `main`; see
https://faberlang.org/agents/device.md.

Parent: https://faberlang.org/agents/functions.md
