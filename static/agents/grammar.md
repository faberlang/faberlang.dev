# Grammar

These are the forms the other pages check.

- A type stands before the name: `string name`, `int n`.
- A runtime store is `←`. A name is bound with `let`, `mut`, or `ref`, and the binding writes its type: `let int n ← 0`, or `let _ n ← 0` to infer it. There is no short form. `let` does not change. `mut` does. `ref` reads.
- `const int LIMIT = 3` is a compile-time fact, set with `=`. A run-time `const int n ← 0` is an error, and so is `var`.
- A run-time size is `let size N ← n`; the static form is `const size N = 64`.
- A function is `fn name(int a) → int { return a }`. A `void` function uses a bare `return`.
- The entry is `main { }` or `main args argv { }`.
- Branches are `if`, `elif`, and `else`.
- A list walk is `for from nums let item { }`. Lists walked together join with `with`: `for from xs with ys let x with y { }`. A condition loop is `while n ≺ 2 { }`.
- Comparisons in these programs are `≺`, `≽`, `≡`, and `≢`.
- A missing `int` is `int ∪ none`. The missing value is `null`.
- A list is `list<int>`. An empty list is `empty`.
- A width is a bare marker, `i32` or `f32`, ascribed with `∷`. `b8` to `b64` are raw bits.
- A conversion is `↦`. A float to an integer names its rounding: `x ↦ int via floor`.
- A recoverable error is `→ int ⇥ string`, sent with `throw`, caught with `do` / `catch`.
- `require b ≢ 0 throw "..."` throws when the condition fails. `reject value ≺ 0 throw "..."` throws when it holds.
- `ref`, `mut`, and `own` sit before the parameter type. A call repeats `mut` and `own`: `duplica(mut n)`.
- A `mut` made from a read-only value is `mut list<int> ys ← copy xs`. `copy` of a value holding a channel or a `Closable` class is `SEM066`.
- An async function writes `async` before `→`. The caller is `async_main` and binds with `await_const`.
- A module import is `import from "./greet" greet`. An exported function is marked `@ public`.
- A library import is `import from "norma:text" text`.
- A generic function is `fn identitas<T>(T valor) → T`.
- A kernel is `kernel scale(f32 x) → f32 { return x }`. A mode word, `relaxed`, `unsafe`, or `fragment`, follows the parameter list.
- A comment is a `#` line by itself, or a `#` after a complete statement or an opening `{` on the same line.
- A file may label its parts with whole-line markers: `+++ toml` (header), `+++ faber` (program), `+++ faber test` (tests), `+++ text stdout` (expected output). A file with no markers is all program.

Do not write `name: T`. Do not write `int?`. Do not write `//`. Do not put `#` inside an unfinished expression.

```faber locale=en
# English source.
fn salve(string nomen) → string {
    let string msg ← "Salve, §!"(nomen)
    return msg
}

main {
    let string m ← salve("munde")
    print m
}
```

```faber locale=en outcome=rejects
main {
    // no
    print "en"
}
```

```faber locale=en outcome=rejects
main {
    let int x ← 1 + # no
        2
    print x
}
```

Detail pages:

- https://faberlang.dev/agents/grammar/productions.md — every grammar rule, in EBNF, for tools that need the formal grammar.

Fetch list: https://faberlang.dev/agents/index.md
