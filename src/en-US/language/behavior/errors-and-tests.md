+++
title = "Errors as values, tests as declarations"
section = "language"
order = 15
sources = [
  "radix/corpus/iace/",
  "radix/corpus/fac/",
  "radix/corpus/proba/",
]
+++

Faber keeps recoverable failure in the type system and separates it cleanly from
absence and fatal bugs:

| Construct | Meaning |
|---|---|
| `→ T` | the normal success channel |
| `T ∪ none` | absence inside the success value domain |
| `⇥ E` | a recoverable alternate exit — the typed error channel |
| `⊥ default` | inline fallback value on a failable call or conversion |
| `trap` / `panic` | fatal runtime abort for bugs or broken invariants (never caught by `do`/`catch`) |

A function that can fail declares its error type after `⇥`. It returns its
success value on `→` and exits with an error on `⇥` using `throw` — or the
one-line guards `require cond throw err` (throws when `cond` is false) and
`reject cond throw err` (throws when `cond` is true). Outside `main`, every
call to a `⇥` function must be handled locally with `do` / `catch`, defaulted
inline with `⊥`, or propagated through an enclosing `⇥` signature (`E1137`).

## What it looks like {#shape}

A fallible division handled three ways — caught with `do`/`catch`, defaulted
inline with `⊥`, and succeeding cleanly:

```faber locale=en
import from "norma:console"

fn divide(int a, int b) → int ⇥ string {
    require b ≢ 0 throw "division by zero"
    return a / b
}

fn describe_divide(int a, int b) → string {
    do {
        return "§"(divide(a, b))
    }
    catch err {
        return err
    }
}

main {
    console.print(describe_divide(10, 2))
    console.print(describe_divide(1, 0))
    let int safe ← divide(1, 0) ⊥ -1
    console.print("§"(safe))
}
```

```text
$ faber run
5
division by zero
-1
```

Nothing unwinds invisibly past an unprepared caller: `err` binds locally in
`catch`, or `⊥` supplies a typed fallback expression in place. By contrast,
`trap` and `panic` (and unchecked out-of-bounds indexing `xs[i]`) are fatal
aborts for programmer errors, not recoverable channel values.

## Tests are declarations {#testing}

The same explicit posture applies to tests. There is no separate test framework
and no Cargo or `rustc` build required to run your suite. Put tests in a
`+++ faber test` section at the bottom of a `.fab` file — or in inline
`describe`/`test`/`assert` blocks — and `faber test` runs every case in its own
isolated process on the **Cranelift JIT (`clif-jit`)**:

| Construct | Role |
|---|---|
| `+++ faber test` | dedicated test section inside a `.fab` file (excluded from production builds) |
| `describe` | a named test suite, nestable |
| `test` | one test case |
| `assert` | an assertion that must hold |

```faber locale=en
fn saturate(int x) → int {
    if x ≺ 0 then return 0
    if x ≻ 255 then return 255
    return x
}

+++ faber test
describe "saturate" {
    test "clamps low" {
        assert saturate(-1) ≡ 0
    }
    test "clamps high" {
        assert saturate(300) ≡ 255
    }
}
```

```text
$ faber test .
ok   src/main.fab::saturate/clamps low (0 ms)
ok   src/main.fab::saturate/clamps high (0 ms)
test result: ok. 2 passed; 0 failed; 0 blocked; 0 skipped
```

Tests are type-checked by the same front end as production code and omitted from
production builds. Because every case executes on `clif-jit`, the same test
suite runs fast and target-independently regardless of which backend the package
ultimately targets.

The full treatment — async error channels, `@ conversion` seam laws, fatal
traps, and `faber test` flags — is in [Errors and testing](/language/errors.html).
