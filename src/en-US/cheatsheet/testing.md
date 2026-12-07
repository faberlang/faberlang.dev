+++
title = "Testing"
section = "cheatsheet"
order = 40
sources = []
+++

Tests are ordinary Faber source — no separate test language and no external
runner to configure. `faber test` runs every case on the Cranelift JIT
(`clif-jit`) in its own isolated process.

## A single test {#proba}

`proba` (`test`) declares one test. `adfirma` (`assert`) asserts any boolean
expression, and may carry `mori "<msg>"` (`panic "<msg>"`) for a custom failure
message.

```faber locale-tabs
proba "additio" {
    adfirma 1 + 1 ≡ 2
    adfirma 3 ≻ 2 mori "three must exceed two"
}
```

## Grouping tests and lifecycle hooks {#probandum}

`probandum` (`describe`) groups related tests under one name. Inside a suite,
`praepara` (`setup`, before-each) and `postpara` (`teardown`, after-each)
register lifecycle hooks (with async variants `praeparabit` / `postparabit`,
English `async_setup` / `async_teardown`):

```faber locale-tabs mode=pinned
probandum "arithmetica" {
    praepara {
        sit _ ? ← 1
    }

    postpara {
        sit _ ? ← 0
    }

    proba "additio" {
        adfirma 1 + 1 ≡ 2
    }

    proba "multiplicatio" {
        adfirma 2 * 3 ≡ 6
    }
}
```

## Tagging and modifiers {#modifiers}

Modifiers follow the test name. Notice that `omitte` (`skip`) and `futurum`
(`todo`) require a string reason (`E0149` if omitted):

```faber locale-tabs mode=pinned
probandum "modifiers" {
    proba "stable" tag "fast" {
        adfirma verum
    }

    proba "every run" repete 3 {
        adfirma verum
    }

    proba "not written yet" futurum "waiting on parser" {
        adfirma verum
    }

    proba "deferred" omitte "covered by integration suite" {
        adfirma verum
    }

    proba "known failure" erratur {
        adfirma falsum mori "expected fail"
    }

    proba "focused" solum {
        adfirma verum
    }

    proba "bounded time" temporis 5000 {
        adfirma verum
    }

    proba "benchmark" metior {
        adfirma 1 + 1 ≡ 2
    }

    proba "ci only" solum_in "ci" {
        adfirma verum
    }
}
```

| Latin | English | Meaning |
|---|---|---|
| `tag "<name>"` | `tag "<name>"` | Label for selection and filtering |
| `repete <n>` | `repeat <n>` | Run the test *n* times; passes only if every run passes |
| `fragilis <n>` | `flaky <n>` | Refused by `faber test`: flaky retries are not executed |
| `futurum "<reason>"` | `todo "<reason>"` | Expected-pending; documents why it does not run yet |
| `omitte "<reason>"` | `skip "<reason>"` | Skip with a required reason (`E0149` without one) |
| `erratur` | `expect_failure` | Passes only when the test body fails |
| `solum` | `only` | Focus marker (run with `--focused`; rejected by `--forbid-only`) |
| `temporis <ms>` | `timeout <ms>` | Per-test timeout |
| `metior` | `bench` | Marks a benchmark case |
| `solum_in "<env>"` | `only_in "<env>"` | Runs only when `--only-in <env>` matches |

`repete` is a test modifier, not a loop, and never retries until a run passes.

## Tests in the program's own file {#sections}

A source file can carry its tests — and expected stream sections — right after
the program. Each section starts with a whole-line marker: `+++ toml`, `+++
faber`, `+++ faber test`, and `+++ text stdout` (or `stdin`, `stderr`; also
`json`, `jsonl`, `base64`).

```text
+++ toml
locale = "en"

+++ faber
import from "norma:console"

@ public
fn double(int x) → int {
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

The test section sees the program's `@ public` items, as a sibling file would.
`check`, `run`, and `build` compile only the program section; `faber test` runs
the test section; `faber corpus` checks output against the stream sections. A
file containing only `+++ faber test` is a test-only file.

## Running tests {#running}

`faber test` compiles and executes each case on `clif-jit` in an isolated child
process (a case the JIT declines is reported as blocked by name, never passed):

```bash
faber test .                                  # run all tests in package
faber test path/to/file.fab                   # run tests in a single file
faber test --list                             # list cases without running
faber test --name additio                     # filter by case name
faber test --suite arithmetica                # filter by suite path
faber test --tag fast                         # filter by tag
faber test --json                             # machine-readable JSON report
faber test --forbid-only                      # fail if any `only` test is present
faber test --only-in ci                       # enable `only_in "ci"` cases
faber test --test-timeout 10                  # kill cases exceeding 10 seconds
faber test --device cpu --threads 4           # run kernel tests on CPU workers
```

Related: [Commands](/cheatsheet/commands.html) ·
[Errors and catching](/cheatsheet/errors.html)
