# targets

Compilation backends listed by faber targets.

**Term** `targets` · **Kind** `concept` · **Category** `package` · **Also** `target compatibility`, `backends`

## Syntax

```
faber targets
```

## Model

One front end checks a program once; a target is a lowering of the checked
program into some output language or runtime. A target is a partial function:
it is defined on the programs whose constructs and host features (its
*leaves*, such as `stdio`, `fs`, `process`,
`tcp`) it supports, and it refuses the rest by name instead of
emitting something that fails later:

```text

  lower_t : Program ⇀ Artifact_t .

```

`faber targets` prints the live table, one row per target, with what
each can check, build and run, whether it builds packages, and which leaves it
has. The default build target is `clif` (a native executable for the
host); `faber run` executes in memory on `clif-jit`. The
exemplum body is the portable core, a function and an entry that print one
word, which lowers wherever a `stdio` leaf exists.

## Recommended Patterns

  - Read `faber targets` instead of a remembered list: the matrix
        changes between releases.
  - Run `faber check --target T` before
        `faber build --target T`; it applies the same refusal logic as
        the build, so what passes there cannot be refused later.
  - Keep a portable program to console output and pure code, and reach for
        a host feature only for a target whose row lists that leaf.

## Common Mistakes

  - **Assuming every target supports every host feature
        (`E1741`):** `faber check --target wasm` on a program that
        imports `norma:process` is refused, and the message names the
        unsupported process leaf and its route.
  - **Assuming every target can run:** `faber run` accepts only
        `python`, `c`, `swift`, `ts`, `go`
        and `clif-jit`; `faber run --target rust` is a usage
        error (exit status 64) because the row says `run=no`.
  - **Misspelling a target name:** `--target nosuch` is a usage
        error (exit status 64) that lists the valid names.

## Grammar

```ebnf
incipit_stmt ::= 'main' entry_header block_stmt
```

## Example

```fab
import from "norma:console"

fn salve() → string {
    return "salve"
}

main {
    console.out ⇇ "§\n"(salve())
}
```

See also: [`manifest`](manifest.md), [`cli`](cli.md), [`∷`](ascription.md), [`↦`](conversion.md).

Fetch list: https://faberlang.org/agents/index.md
