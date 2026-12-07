+++
title = "Errors and testing"
section = "language"
order = 4
sources = [
  "radix/corpus/iace/",
  "radix/corpus/fac/",
  "radix/corpus/cape/",
  "radix/corpus/proba/",
]
+++

## Error handling

Faber separates four related ideas that many languages collapse into one shape:

| Construct | Meaning |
|---|---|
| `→ T` | Normal success return channel |
| `T ∪ none` | Absence in the success value domain |
| `⇥ E` | Recoverable alternate-exit channel for errors |
| `panic` / `trap` | Fatal runtime abort (never caught by `do`/`catch`) vs capturing `trap { … }` |

### Normal return {#normal-return}

```faber locale=en
fn clamp_positive(int x) → int {
    if x ≺ 0 then return 0
    return x * 2
}
```

### Failable functions {#failable-functions}

Use `⇥` when a function can leave by an error channel:

```faber locale=en
fn divide(int a, int b) → int ⇥ string {
    if b ≡ 0 then throw "division by zero"
    return a / b
}
```

The type after `⇥` is the payload. The value that travels on the channel is
the compiler-owned carrier `error<T>` (Latin `erratum<T>`), which has one field,
`payload`. `catch` binds the payload `T` directly, never the carrier.

### Throwing — `throw` {#throwing--iace}

`throw` (Latin `iace`) sends a value on the error channel; using `throw` in a
function without `⇥` is `E0889`:

```faber locale=en
fn require_positive(int value) ⇥ string {
    if value ≺ 0 then throw "negative value"
}
```

### Guards — `require` / `reject` {#guards--requirit--reice}

Guard statements pair a condition with a throw in one line. `require` (Latin
`requirit`) throws when the condition **fails** — it demands that the condition
hold:

```faber locale=en
fn divide(int a, int b) → int ⇥ string {
    require b ≢ 0 throw "division by zero"
    return a / b
}
```

`reject` (Latin `reice`) is its boolean opposite: it throws when the condition
**holds**:

```faber locale=en
fn require_positive(int value) → int ⇥ string {
    reject value ≺ 0 throw "negative value"
    return value
}
```

Both require the enclosing function to declare a `⇥` channel.

### Recovery — `do` / `catch` and inline `⊥` {#recovery--fac--cape}

Outside `main`, every call to a `→ T ⇥ E` function must be handled — either by
a `do` / `catch` block, an inline `⊥ default` fallback, a `trap { … }` capture,
or propagation through an enclosing `⇥` channel (`E1137`):

```faber locale=en
import from "norma:console"

fn divide(int a, int b) → int ⇥ string {
    require b ≢ 0 throw "division by zero"
    return a / b
}

fn safe_divide(int a, int b) → int {
    do {
        return divide(a, b)
    }
    catch err {
        let string ? ← err
        return 0
    }
}

main {
    let int a ← safe_divide(10, 2)
    let int b ← divide(10, 0) ⊥ -1
    console.out ⇇ "§ §\n"(a, b)
}
```

Inside a `do` block, every handled failable call must agree on its error type
(`E0879`) or convert to one shared error type via `@ conversion`.

### Inline defaults — `⊥` {#inline-conversion-recovery}

`⊥` supplies a typed fallback value on **both** failable calls (`divide(a, b) ⊥ 0`)
and failable conversions (`raw ↦ int ⊥ 0`, or conversion-directed assignment
`let int n ↤ raw ⊥ 0`). `⇥` only ever names an error type; it never carries a
default value:

```faber locale=en
import from "norma:console"

fn parse_port(string raw) → int {
    let int port ↤ raw ⊥ 8080
    return port
}

main {
    let int p1 ← parse_port("443")
    let int p2 ← "not-a-number" ↦ int ⊥ 80
    console.out ⇇ "§ §\n"(p1, p2)
}
```

An unhandled failable conversion without `⊥`, `do`/`catch`, `trap`, or an
enclosing `⇥` channel reports `E1138`.

### Capturing — `trap { … }` {#capturing--trap}

`trap { … }` (Latin `capta`) runs its block and turns the error channel into a
tagged value of type `trapped<R, T>`, with variants `returned` and `thrown`,
matched with `match`. Because `R` and `T` occupy separate variant slots, a
`string` success and a `string` error remain distinct:

```faber locale=en
import from "norma:console"

fn half(int n) → int ⇥ string {
    if n % 2 ≢ 0 {
        throw "odd"
    }
    return n / 2
}

main {
    let _ missed ← trap { half(7) }
    match missed {
        case returned let value {
            console.print("returned §"(value))
        }
        case thrown let err {
            console.print("thrown §"(err))
        }
    }
}
```

This prints `thrown odd`. `trap { … }` captures only the `⇥` channel: `panic`
and unchecked fatal bounds traps stay fatal. A `trap` boundary around code that
cannot fail warns `W0057` / `W0058`.

### Automatic error conversion — `@ conversion` {#error-conversion-seam}

When a function declaring `⇥ Outer` calls a helper declaring `⇥ Inner`, the
compiler does not silently coerce `Inner` to `Outer` (`E1136`). Instead,
declare a `@ conversion` function `fn convert(Inner e) → Outer` (in the same
module or imported) to bridge the seam cleanly:

```faber locale=en
class AppError {
    let string detail
}

@ conversion
fn to_app_error(string msg) → AppError {
    return AppError { detail ← msg }
}

fn parse_positive(string raw) → int ⇥ string {
    let int n ↤ raw
    require n ≻ 0 throw "must be positive"
    return n
}

fn load_count(string raw) → int ⇥ AppError {
    return parse_positive(raw)
}
```

`@ conversion` functions are host functions (putting `@ conversion` on a
`kernel` head is `E0343`) and cannot shadow a built-in conversion (`E0555`).

### The alternate channel in async surfaces {#async-alternate}

The same `⇥ E` channel rides *inside* Faber's async types. An `async` function
returns `promise<T>` — infallible shorthand for `promise<T ⇥ never>` — and
`promise<T ⇥ E>` preserves the delayed error channel alongside the eventual
value. Awaiting a failable promise (`let T x ↢ fut` or `let T x ← await fut`)
is itself failable and requires a `do`/`catch`, `⊥`, or enclosing `⇥ E`
(discarding a failable promise is `E1820`).

Async and sync streams carry the channel too: `async generator → T ⇥ E` (Latin
`fiet fiunt`) makes every pull a promise that yields, ends, or fails, while
`generator → T ⇥ E` (Latin `fiunt`) makes the stream call failable. See
[Functions — two-channel promises](/language/functions.html#two-channel-promises).

### Effect-only failable {#effectonly-failable}

For functions that can error without returning a success value, omit `→ T` (or
write `→ void ⇥ E`):

```faber locale=en
fn require_positive(int value) ⇥ string {
    if value ≺ 0 then throw "negative value"
}
```

### Fault unions {#fault-unions}

The type after `⇥` is not limited to `string`. Norma's I/O functions fail with
the `fault.IoFault` union (`NotFound`, `Permission`, `IsADirectory`, and more),
matched exhaustively with `match`:

```faber locale=en
import from "norma:console"
import from "norma:fs"

fn read_or_empty(string path) → string {
    do {
        return fs.read_file<string>(path)
    }
    catch err {
        match err {
            case NotFound let missing {
                return "no such file: §"(missing)
            }
            case Permission let denied {
                return "not allowed: §"(denied)
            }
            default {
                return "I/O failure"
            }
        }
    }
}

main {
    console.print(read_or_empty("/no/such/file.txt"))
}
```

### Reader diagnostics {#reader-diagnostics}

Diagnostics follow the reader locale. Keyword suggestions stay within one edit
of the written spelling and never offer a retired word, so a misspelled
keyword is not "corrected" into a form the language no longer accepts. A null
type spelling in value position suggests the localized null value (`nul` in an
English package draws `W0001`: use `null` if you meant that keyword; the
spelling stays a valid name as written). Conflicting mutable declaration
introducers are identified as written (`let mut mut` is `E1858`: write `mut T x`
for a writable declaration). Annotation payloads and availability targets and
reasons reject foreign boolean and null words, localized CLI modifiers and
lane annotations are checked in their owning slots, and generic type names stay
scoped through bounds, defaults, and locale checks.

The deprecated `output` keyword warns with an explicit console sink
replacement in the reader locale (`print` with a `nota`, `vide`, or `mone`
severity from `norma:console`). Unbraced selective imports receive localized
guidance, and `||` in expression position is recovered as the localized logical
disjunction (`or` in English) without changing empty byte literals.

### Target support {#current-status}

`→`, `return`, `⇥`, `throw`, `require`/`reject`, `⊥`, `trap { … }`, and
`do` / `catch` execute on the default **Cranelift JIT (`clif-jit`)** and native
`clif`, lower to `Result<T, E>` on Rust, and lower across C, Go, TypeScript,
Swift, and Python (unsupported shapes on any backend fail closed by name).

## Testing

Faber has first-class testing built directly into the language and toolchain.
The preferred home for tests beside your code is a **`+++ faber test` section**
at the bottom of a `.fab` file (or a colocated `*.proba` test file for larger
suites). `faber test` runs every test case in its own isolated process on the
**Cranelift JIT (`clif-jit`)** — no Cargo or `rustc` build is required.

### The three keywords {#keywords}

| Keyword (English / Latin) | Role | Approximate equivalent |
|---|---|---|
| `describe` (`probandum`) | Declares a named, nestable test suite | `describe`, `#[cfg(test)] mod` |
| `test` (`proba`) | Declares one test case (optionally `tag "..."`) | `it`, `#[test]` |
| `assert` (`adfirma`) | Asserts a boolean condition (`assert cond` or `assert cond panic "msg"`) | `assert!` |

### `+++ faber test` sections {#probandum-test-suite}

Place test suites in a `+++ faber test` section inside any `.fab` file so
production code and tests stay together while builds strip the test section
automatically:

```faber locale=en
fn add(int a, int b) → int {
    return a + b
}

+++ faber test
describe "arithmetic" {
    test "addition" {
        assert add(1, 1) ≡ 2
    }

    test "tags work" tag "smoke" {
        let int x ← add(3, 4)
        assert x ≡ 7 panic "expected 7"
    }

    describe "nested" {
        test "comparison" {
            let int n ← 10
            assert n ≽ 10
        }
    }
}
```

### `assert` in ordinary code {#adfirma-assertion}

`assert` also works in regular functions and `main` to enforce invariants (a
failing `assert` aborts the run):

```faber locale=en
main {
    let int x ← 10
    assert x ≻ 0
    assert x ≡ 10 panic "x must be 10"

    let string name ← "Marcus"
    assert name ≡ "Marcus"
    assert name ≢ "" panic "name cannot be empty"
}
```

### Running tests — `faber test` {#workflow}

`faber test` compiles and executes every test case on the **Cranelift JIT
(`clif-jit`)** in its own child process. Any case that `clif-jit` cannot lower
is reported as `blocked` by name, never silently passed.

```bash
faber test                                 # run all tests in the current package
faber test path/to/file.fab                # run tests in a single file or package
faber test . --json                        # machine-readable JSON test report
faber test . --fail-fast                   # stop on the first failing case
faber test . --filter smoke                # substring filter on case path or title
faber test . --name addition               # select by test case name
faber test . --suite arithmetic/nested     # select by describe suite path
faber test . --tag smoke                   # select by tag modifier
faber test . --include math                # load only *.proba sources matching pattern
faber test . --exclude 'nested/*'          # skip *.proba sources matching pattern
faber test . --device cpu --partitions 2   # run kernel tests on a CPU device session
faber test . --safe --deterministic        # pin kernels to default tier and deterministic floats
faber test . --test-timeout 10             # kill an overrun case after 10 seconds
faber test . --only-in ci                  # filter cases guarded by environment
faber test . --deny-warnings               # promote warnings to errors (`--deny <CODE>` for one)
```

### Design notes {#design}

- **No separate test framework.** Put tests directly in `+++ faber test`
  sections (or colocated `*.proba` files) without extra build targets.
- **Process-isolated `clif-jit` execution.** Every test case runs on
  Cranelift JIT with no Cargo or Rust toolchain required; a panic or trap in
  one case cannot corrupt sibling cases.
- **Full compiler pipeline.** Tests are type-checked, analysed, and
  locale-aware under the exact same rules as production code.
- **Tags and filters.** Organise suites with `describe` nesting and `tag`
  markers, then filter by `--filter`, `--suite`, `--name`, `--tag`, or `--json`.
