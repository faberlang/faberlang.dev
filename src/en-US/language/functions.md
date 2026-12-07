+++
title = "Functions and control flow"
section = "language"
order = 3
sources = [
  "radix/corpus/functio/",
  "radix/corpus/fiet/",
  "radix/corpus/fiunt/",
  "radix/corpus/cede/",
  "radix/corpus/promissum/",
  "radix/corpus/si/",
  "radix/corpus/itera/",
  "radix/corpus/dum/",
  "radix/corpus/custodi/",
  "radix/corpus/discerne/",
  "radix/corpus/elige/",
  "radix/corpus/generic/",
]
+++

## Functions

Functions in Faber are declared with `fn` (Latin `functio`), using type-first
parameter syntax and `→` for the return type.

### Basic syntax {#basic-syntax}

```faber locale=en
fn double(int n) → int {
    return n * 2
}

fn add(int a, int b) → int {
    return a + b
}

fn parse_positive(string raw) → int ⇥ string {
    let int n ↤ raw
    require n ≻ 0 throw "must be positive"
    return n
}
```

Single-expression return bodies can use `∴` instead of braces:

```faber locale=en
fn square(int n) → int ∴ n * n
```

### Return values {#return-values}

Use `return` for normal returns; a compact branch writes `then return expr` (or
`then return` for `void`):

```faber locale=en
fn clamp_positive(int x) → int {
    if x ≺ 0 then return 0
    return x * 2
}

fn noop() → void {
    return
}
```

### Closures {#closures}

Closures are **capture-free by default**: a closure reads only its own
parameters and module constants unless it explicitly opts in with postfix
`capture` (`(int x) capture → int ∴ x + k`; reading an outer local without
`capture` is `E0887`). Parenthesized anonymous functions accept block,
statement, and expression bodies. A statement body that returns a value has
its return contract inferred and must not fall through. Use `static` for a
closure guaranteed to capture nothing:

```faber locale=en
import from "norma:console"

fn apply_pure(int x, (int) → int f) → int {
    return f(x)
}

fn apply_cap(int x, (int) capture → int f) → int {
    return f(x)
}

main {
    let int factor ← 3
    let (int) → int doubled ← (int n) → int ∴ n * 2
    let (int) capture → int scaled ← (int n) capture → int ∴ n * factor
    console.out ⇇ "§ §\n"(apply_pure(5, doubled), apply_cap(5, scaled))
}
```

A closure cannot capture a bounded buffer from an outer named place (`E1664`);
pass it as a parameter instead.

### Async and streams {#async-and-streams}

Callable posture is a signature slot after parameters and before `→` / `⇥`:

| Posture (English / Latin) | Meaning | Return type |
|---|---|---|
| *(none)* | Synchronous finite | `T` |
| `async` (`fiet`) | Asynchronous finite | `promise<T>` or `promise<T ⇥ E>` |
| `generator` (`fiunt`) | Synchronous stream (yields via `yield`) | `cursor<T>`, optionally `⇥ E` |
| `async generator` (`fiet fiunt`) | Asynchronous stream (yields via `yield`) | async `cursor<T>`, optionally `⇥ E` |

The old `@ future` / `@ async` and `@ cursor` / `@ generator` annotations are
retired (`E0297` and `E0293`); always write the postfix posture words.

```faber locale=en
fn answer() async → int {
    return 42
}

fn count_two() generator → int {
    yield 1
    yield 2
}
```

Await forms consume `promise<T>` (or `promise<T ⇥ E>`) inside `main async`,
`async` functions, and `async generator` bodies (`await` is not a nested
expression operator — bind or lift it instead of nesting inside arguments or
operators, `E1850`):

| Form | Role |
|---|---|
| `let T x ↢ future` / `mut T x ↢ future` | Await-directed declaration initializer |
| `let T ? ↢ future` | Await, type-check, and discard |
| `let T x ← await future` / `let [a, b] ← await future` | Declaration or destructuring await |
| `return await future` | Await and return (`async` bodies) |
| `yield await future` | Await and yield (`async generator` bodies) |
| `await future` | Await and discard (infallible promises; discarding a failable promise is `E1820`) |

```faber locale=en
import from "norma:console"

fn answer() async → int {
    return 42
}

fn forwarded() async → int {
    return await answer()
}

main async {
    let int a ↢ answer()
    let int b ← await forwarded()
    let int ? ↢ answer()
    console.out ⇇ "§ §\n"(a, b)
}
```

#### Two-channel promises {#two-channel-promises}

`promise<T>` is infallible shorthand for `promise<T ⇥ never>`, while
`promise<T ⇥ E>` preserves the error channel alongside the eventual value
(using `→` instead of `⇥` in `promise<…>` is `E0432`). Awaiting a failable
promise is a failable operation handled with `do`/`catch`, `⊥`, or an enclosing
`⇥ E`. Pending failable promises must be handled before an overwrite or a
callable exit; the checker follows obligations through branches, loops,
handlers, and short-circuit paths. Closures track their own obligations:

```faber locale=en
import from "norma:console"

fn compute(int density) async → int ⇥ string {
    require density ≽ 0 throw "invalid input"
    return density * 7
}

fn run_compute(int d) async → string {
    do {
        let int val ↢ compute(d)
        return "§"(val)
    }
    catch err {
        return err
    }
}

main async {
    let string msg ↢ run_compute(3)
    console.print(msg)
}
```

#### Promises in streams {#promises-in-streams}

An asynchronous stream declares `async generator → T ⇥ E` and can `yield await`
promises; a synchronous stream may also declare `generator → T ⇥ E`:

```faber locale=en
import from "norma:console"

fn fetch_one() async → int {
    return 10
}

fn poll() async generator → int ⇥ string {
    yield await fetch_one()
    throw "link lost"
}

fn drain_poll() async → list<int> {
    mut list<int> seen ← empty
    do {
        for from poll() let reading {
            seen.append(reading)
        }
    }
    catch err {
        let _ ? ← err
    }
    return seen
}

main async {
    let list<int> items ↢ drain_poll()
    console.print("§"(items))
}
```

### Borrowing, ownership, and parameter modes {#borrowing-and-mutability}

Faber marks parameter passing with explicit prepositions, governed by the
three-kind type model:

| Parameter marker | Intent | Call-site marker |
|---|---|---|
| *(none)* | Read-only (scalars/vectors/matrices copy; containers & classes borrow read-only) | none |
| `ref` (`de`) | Shared read-only reference/view (containers, bounded buffers, classes; refused on scalars with `E0739`) | none |
| `mut` (`varia`) | Mutable borrow — callee may modify caller's binding/storage | `mut arg` (`E1550` if omitted) |
| `own` (`penes`) | Consume — moves ownership into callee | `own arg` (`E1550` if omitted) |
| `copy` (`exemplum`) | Deep independent copy (refused on scalars `E0739` and non-duplicable resources `E1663`) | `copy arg` when acquiring bounded buffers (`E1666`) |

```faber locale=en
import from "norma:console"

fn show_first(ref list<int> xs) → int {
    return xs[0]
}

fn double_in_place(mut int value) → void {
    value ← value * 2
}

fn take_list(own list<int> buf) → int {
    return buf.length()
}

main {
    mut int n ← 4
    let list<int> xs ← [10, 20]
    let int head ← show_first(xs)
    double_in_place(mut n)
    let int len ← take_list(own xs)
    console.out ⇇ "§ § §\n"(head, n, len)
}
```

An unmarked parameter is deeply read-only: storing a read-only container
parameter into a writable `mut` cell without `copy` or `own` is `E1662`.
Passing a `mut` or `own` argument without repeating the call-site marker is
`E1550`.

### Optional parameters — `optional` and `coalesce` {#passing-mode-sponte}

`optional` (Latin `sponte`) marks a parameter that callers may omit (making it
`T ∪ none` inside the body); `coalesce <expr>` gives a default value directly:

```faber locale=en
fn connect(string host, int port optional, int retries coalesce 3) → string {
    let int p ← port coalesce 443
    return "§:§ (retries=§)"(host, p, retries)
}
```

### Entry points {#entry-point}

- `main { … }` — synchronous entry point
- `main async { … }` — asynchronous entry point (permits `↢` and `await`)
- `main args args { … }` — entry point receiving raw command-line arguments, or
  parsed CLI arguments when annotated with `@ cli` / `@ option` / `@ operand`

```faber locale=en
import from "norma:console"

@ cli "echo"
@ description "Prints text"
@ operand rest string words
main args args {
    for from args.words let word {
        console.print(word)
    }
}
```

## Control flow

### Conditional branching — `if` / `elif` / `else` {#conditional-branching}

For a value, `when condition then value else value` is an alternative to the
`condition ✓ value ✗ value` glyph spelling. `when` remains an ordinary name
when it does not form a conditional, including in compact calls.

No parentheses around conditions. Single-statement arms use `then`; valued
returns use `∴` or `then return`:

```faber locale=en
fn grade(int score) → string {
    if score ≽ 90 {
        return "A"
    }
    elif score ≽ 80 {
        return "B"
    }
    else {
        return "C"
    }
}

fn classify(int b, bool ready, int value) → int ∪ none {
    if b ≡ 0 then return null
    if ready then return value
    return null
}
```

### Iteration — `for` {#iteration}

Every written `for` binder opens with `let` or `mut` (never `ref`, `E0304`);
omit binders altogether (`for from xs { … }`) or write `let ?` to discard an
unused slot:

| Form | Meaning |
|---|---|
| `for from xs let x { … }` | Iterate collection or cursor values |
| `for ref table let k { … }` | Iterate map keys |
| `for range 0 ‥ 10 let i { … }` | Iterate an explicit two-bound range (bidirectional: `5 ‥ 0` counts down) |
| `for exclusive 5 let i { … }` | Zero-start ascending `0, 1, 2, 3, 4` (negative or 0 runs zero times) |
| `for inclusive 5 let i { … }` | Zero-start ascending `0, 1, 2, 3, 4, 5` (inclusive 0 yields `0`) |
| `for ∞ [step k] let i { … }` | Unbounded host loop (`for range start ‥ ±∞` also supported; banned in kernels `E0695`) |
| `… with b let x with y` | Lockstep iteration over multiple sources |
| `… at [i, j]` | Bind coordinates (outer-first) |
| `… let j ↦ f32` | Per-iteration conversion tail on a loop binder |
| `… while cond` / `… until cond` | Termination guard (checked every iteration before `if` and body) |
| `… if cond` | Filter guard (skips non-matching elements like `continue`) |

```faber locale=en
import from "norma:console"

main {
    let list<int> xs ← [10, 20, 30, 40]
    let list<int> ys ← [1, 2, 3, 4]
    mut f32 total ← 0.0

    for from xs with ys let x with y ↦ f32 while x ≺ 35 if x ≻ 10 {
        total ← total + (x ↦ f32) + y
    }

    mut int sum ← 0
    for exclusive 5 let i {
        sum ← sum + i
    }

    console.out ⇇ "§ §\n"(total, sum)
}
```

### `while` and `do … while` loops {#while-loops}

```faber locale=en
fn count_down(int start) → int {
    mut int n ← start
    mut int steps ← 0
    while n ≻ 0 {
        n ↓
        steps ↑
    }

    mut int passes ← 0
    do {
        passes ↑
    } while passes ≺ 2

    return steps + passes
}
```

### Guard sections — `guard` {#guard-sections-custodi}

`guard` (Latin `custodi`) groups early-exit checks before a function's main
body:

```faber locale=en
fn safe_ratio(int a, int b) → int {
    guard {
        if b ≡ 0 {
            return 0
        }
    }
    return a / b
}
```

### Open branching — `switch` {#pattern-matching-elige}

`switch` (Latin `elige`) tests open scrutinees such as numbers or strings:

```faber locale=en
fn describe(int value) → string {
    switch value {
        case 1 { return "one" }
        case 2 { return "two" }
        default { return "many" }
    }
}
```

### Exhaustive closed-set matching — `match` {#tagged-union-matching-discerne}

`match` (Latin `discerne`) matches **closed sets only** (unions, enums, `bool`;
open scrutinees are `E0870`). It supports variant payloads, `?` name holes, OR
patterns (`case A or B`), family patterns (`case record as r`, `case tensor as t`),
wildcard `case _`, and multi-subject matching:

```faber locale=en
union Outcome {
    Ok { string message },
    Fail { string reason },
    Skipped
}

fn report(Outcome ev) → string {
    match ev {
        case Ok let message { return message }
        case Fail let reason { return "Error: §"(reason) }
        case Skipped { return "skipped" }
    }
}

fn describe_pair(bool a, bool b) → string {
    match a with b {
        case true with true { return "both" }
        case _ with _ { return "not both" }
    }
}

fn classify_union(int ∪ record<x: int> ∪ string v) → string {
    match v {
        case record as r { return "record x=§"(r.x) }
        case int or string { return "scalar" }
    }
}
```

### Try blocks — `do` / `catch` {#try-blocks-fac-cape}

`do` opens a block for failable calls and `catch` handles errors from the `⇥`
channel:

```faber locale=en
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
```

## Generics

Functions, classes, interfaces, and type aliases accept generic parameter lists
in `<>`, ordered as **type parameters**, then **`size` parameters**, then
**`via` policy parameters**:

```text
fn name<T, float F, signed I, unsigned U, bits B, decimal D, size N, via P ∈ Domain = default>(…)
```

### Type and constrained numeric parameters {#generic-functions}

- Unconstrained `<T>` (optionally bounded with `implements Contract`)
- Constrained numeric family parameters: `<float F = f32>`, `<signed I>`,
  `<unsigned U>`, `<bits B>`, `<decimal D>`, `<word W>`, `<page P>`

```faber locale=en
fn identity<T>(T value) → T {
    return value
}

fn keep_float<float F>(F value) → F {
    return value
}

fn widen_twice<signed I>(I x) → I {
    return x + x
}

class Pair<T> {
    let T first
    let T second
}
```

Call sites infer type and size parameters from arguments whenever unambiguous,
or pass explicit arguments (`identity<int>(7)`).

### `implements` and associated `const size` {#associated-sizes}

An interface may declare associated `const size N` requirements alongside its
methods. An implementing class supplies each associated size with a literal or
one of its own `size` parameters (missing an associated size is `E0894`):

```faber locale=en
interface Block {
    const size WIDTH
    fn lane_count() → int
}

class Tile implements Block {
    const size WIDTH = 8

    fn lane_count() → int {
        return Tile.WIDTH
    }
}
```

Checked associated size supplies are preserved across imports and re-exports,
including size-only contracts and unavailable supplies: a module that re-exports
an implementing class keeps its `const size` supply visible to generic call
checks in the importing module, so a class accepted where it is declared is
still accepted where it is used.

### Size parameters and runtime witnesses {#size-parameters}

`size N` declares a compile-time size parameter used in bracketed capacities
and tensor shapes (`list<T, [N]>`, `tensor<f32, [N]>`). Explicit call-site size
arguments carry the `size` marker (`len<int, size 4>(xs)`); omitting the marker
is `E1570`:

```faber locale=en
fn fixed_len<T, size N>(list<T, [N]> xs) → int {
    return xs.length()
}
```

A runtime integer becomes a type-usable size through the write-once witness
`let size N ← n` (non-negative checked and snapshotted once; `const size N = 64`
is the static form, while runtime `const size N ← n` is `E0310`):

```faber locale=en
import from "norma:console"

fn runtime_extent(int value) → int {
    return value
}

main {
    mut int n ← runtime_extent(3)
    let size N ← n
    n ← n + 10
    console.out ⇇ "§ § §\n"(N, n, N + 1)
}
```

This prints `3 13 4`: updating `n` later leaves the snapshotted witness `N`
unchanged.

### Policy parameters — `<via P ∈ …>` and `via _` {#policy-parameters}

A `via` generic parameter threads a compile-time mode or operator through
generic functions and kernels, optionally scoped to an enum or inline domain
with a default (`<via P ∈ [asc, desc] = asc>`):

```faber locale=en
fn order_list<via Dir ∈ [asc, desc] = asc>(list<int> xs) → list<int> {
    return sort via Dir from xs
}

fn dispatch_mode<via M ∈ [fast, exact]>(int x) → int {
    match M {
        case fast { return x }
        case exact { return x * 2 }
    }
}
```

Inside a generic body, `match P` and `P ≡ member` fold at specialization time
with zero runtime branch overhead. Policy parameters also forward directly into
`reduce via V`, `scan via V`, `sort via Dir`, and conversion `via V` clauses.
At call sites or type positions where a policy can be inferred, write the
policy hole `via _` (bare `_` there is `E0705`).
