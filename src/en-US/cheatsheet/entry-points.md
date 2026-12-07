+++
title = "Entry points"
section = "cheatsheet"
order = 31
sources = []
+++

Where a Faber program, script, or device kernel starts.

## The ordinary entry point {#incipit}

`incipit` (`main`) — no parameters, no return type.

```faber locale-tabs
importa ex "norma:console"

incipit {
    console.print("Salve, munde!")
}
```

## Async entry point {#async}

`incipit fiet` (`main async`) — use it when the entry block awaits any
`promissum` (`promise`).

```faber locale-tabs
importa ex "norma:console"

incipit fiet {
    console.print("async ready")
}
```

A program declares one entry point (`incipit` or `incipit fiet`), not both.

## Exit code {#exit}

`exitus` (`exit`) after the entry header sets the process exit code. The body
runs to its end first and keeps its output; the code is only the status the
process returns, so `exitus 2` does not stop the body early. `faber run` and
every executable target (`clif`, `c`, `rust`, `go`, `ts`, `swift`, `python`)
return that status. A plain entry exits with `0`.

The code must be in the POSIX range `0` to `255`. A constant outside that range
is refused at check time (`E0948`), and a run-time value outside it traps.

```faber locale-tabs
importa ex "norma:console"

incipit exitus 2 {
    console.print("done")
}
```

## Command-line arguments {#arguments}

There are three ways to read arguments:

1. **Plain `incipit argumenta args`** (`main args args`): binds `args` as raw
   `lista<textus>` (`list<string>`).
2. **Structured `@ cli` + `@ optio`** (`@ option`): binds `args` as a typed
   parsed options object.
3. **`norma:process.argv()`**: returns `lista<textus>` (`list<string>`) from
   anywhere in the program (useful in `fsh` scripts and helper functions).

```faber locale-tabs
importa ex "norma:console"
importa ex "norma:process"

incipit argumenta args {
    console.print("§ §"(args.longitudo(), process.argv().longitudo()))
}
```

### Combining clauses {#combined}

When combining entry clauses, write them in this fixed order:
`argumenta <name>`, then `fiet` (`async`), then `exitus <code>` (`exit <code>`):

```faber locale-tabs
importa ex "norma:console"

incipit argumenta args fiet exitus 0 {
    console.print("§"(args.longitudo()))
}
```

## Naming the command and declaring options {#options}

The `@ cli` annotation names the binary, and repeated `@ optio` (`@ option`)
annotations declare typed command-line flags. With `@ cli`, `argumenta args`
binds the parsed options record rather than raw `lista<textus>`.

```faber locale-tabs
importa ex "norma:console"

@ cli "salve"
@ optio nomen brevis "n" longum "nomen" typus textus descriptio "who to greet"
@ optio quotiens longum "quotiens" typus numerus descriptio "how many times"
incipit argumenta args {
    console.print("§ §"(args.nomen, args.quotiens))
}
```

| Field (`la` / `en`) | Purpose |
|---|---|
| *(first word)* | The field name on `args` |
| `brevis` / `short` | Short flag, as in `-n` |
| `longum` / `long` | Long flag, as in `--nomen` |
| `typus` / `type` | The option's type |
| `descriptio` / `description` | Help text |
| `ubique` / `global` | Accept the option on every subcommand |

An option can declare `longum` (`long`) without `brevis` (`short`), as
`quotiens` does above.

## Executable scripts with `#!` and `fsh` {#shebang}

A `.fab` or extensionless script can start with a line-1 `#!` shebang directly
before `+++ toml` and run directly on the Cranelift JIT via `fsh` (`faber shell`):

```faber locale=en
#!/usr/bin/env fsh
+++ toml
locale = "en"

+++ faber
import from "norma:console"
import from "norma:process"

main {
    let list<string> argv ← process.argv()
    console.print("args: §"(argv.length()))
}
```

Arguments after the script path pass verbatim to `process.argv()` without `--`.
`faber format` and `faber convert` preserve the line-1 `#!` shebang.

## Kernel entry points (`nucleum` / `kernel`) {#kernel}

Device-dispatchable compute kernels use the `nucleum` (`kernel`) declaration
head rather than `functio` (`fn`). An optional safety tier — `laxus` (`relaxed`)
or `intutus` (`unsafe`) — follows the parameter list, before `→` and `⇥`:

```faber locale=en
@ public
kernel scale<size N>(tf32[N] src, mut tf32[N] dst, f32 factor) → void {
    for from src at [i] thread lane let v {
        dst[i] ← v * factor
    }
}
```

Related: [Commands](/cheatsheet/commands.html) for running and device dispatch ·
[A program is a package](/language/behavior/packages.html) for the surrounding
package layout.
