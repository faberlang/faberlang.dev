# Grammar

These are the forms the other pages check.

- A type stands before the name: `string name`, `int n`.
- A runtime store is `←`; a convert-assign into a typed destination is `↤` (`let int n ↤ "42" ⊥ 0`); in-place tensor copy or sink delivery is `⇇`.
- A name is bound with `let`, `mut`, or `ref`, and always writes its type slot (`_` infers it): `let int n ← 0`, `let _ n ← 0`. `?` is the discard name hole (`let int ? ← expr`). `let` is write-once, `mut` is reassignable, `ref` is a read-only view/name.
- `const int LIMIT = 3` is a compile-time constant set with `=`. `const size N = 64` is a static size; `let size N ← n` is a runtime size witness. `var` is refused (`E0324`).
- A function is `fn name(int a) → int { return a }` (single-expression shorthand `∴ expr`; single-statement shorthand `then stmt`). A `void` function uses a bare `return`.
- Entry points are `main { }`, `main async { }`, `main exit N { }`, and `main args argv { }`.
- Branches are `if`, `elif`, and `else`; value conditionals are `when c then a else b` or `c ✓ a ✗ b`; closed-set dispatch is `match`; open-value dispatch is `switch`.
- Loops are `for from xs let x { }`, `for exclusive n let i { }`, `for inclusive n let i { }`, `for range lo ‥ hi let i { }`, `for ∞ let i { }`, `while cond { }`, and `until cond { }`. Lockstep sources join with `with`; nested clauses join with `,`; loops accept `while`/`until` and `if` guards.
- Comparisons are `≺`, `≼`, `≻`, `≽`, `≡`, `≢`, `≅`, `≇`, `≈`, `≉`; shaped all-element comparisons are `⊏`, `⊑`, `⊐`, `⊒`; set/range inclusions are `⊂`, `⊆`, `⊃`, `⊇`.
- Optional types are `T ∪ none`; the missing value is `null`; optional access is `?` / `!` (`x?field`, `x!field`); coalescing is `coalesce` (`⁇`).
- Bounded capacities use brackets: `list<T, [N]>`, `list<T, [lo … hi]>`, `string[N]`, `ascii[N]`, `queue<T, [N]>`, `stack<T, [N]>`. Empty collections take `empty` in a typed slot.
- Numeric widths include `signed[W]` / `unsigned[W]` / `bits[W]` up to 65535 (`i8`..`i512`, `u8`..`u512`, `b8`..`b512`), `float[S, E, M]` (`f16`, `bf16`, `f32`, `f64`), `decimal[W, S]` (`d64`), `complex<T>` (`cf32`, `cf64`, `ⅈ`), `inf`, and ranged `trapping` / `saturating` / `wrapping` cells.
- A conversion is `↦` (or `↤` into a typed place). A float or decimal to an integer names its rounding: `x ↦ int via floor|ceil|trunc|half_even`.
- Strings containing quotes use guillemets `«she said "hi"»` (backslash-raw, balanced nesting, `↵` newline glyph); formatting uses `"Hello, §!"(name)`.
- A recoverable error channel is `→ T ⇥ E`, thrown with `throw`, guarded with `require` / `reject`, handled with `do` / `catch`, `trap { }`, or inline `⊥ default`. Unrecoverable faults use `panic` and `assert`.
- Parameter markers `ref`, `mut`, `own`, and `copy` sit before the type; calls repeat `mut`, `own`, and `copy` (`E1550`). Copying a non-duplicable channel or `Closable` value is `E1663`; acquiring a bounded buffer from a named place without `copy`/`own`/`ref` is `E1666`.
- Closures use `fn (T x) capture → R` (capturing) or `fn (T x) static → R` (allocation-free).
- Async functions write `async` before `→`. Call from `main async` or another `async` function and bind with `let T x ↢ fut`, `let T x ← await fut`, `return await fut`, or `yield await fut`.
- Imports are `import from "./greet"`, `import from "norma:text"`, and scoped `@<owner>/<pkg>:<module>` (or `let alias` / `let { member }`). Exported declarations carry `@ public`.
- Generic parameters include `<T>`, `<size N>`, `<via P ∈ […]>`, `<float F>`, `<signed S>`, `<unsigned U>`, `<bits B>`, and `<decimal D>`.
- Kernels are `kernel name(...) [relaxed|unsafe] → R { … }` (`fragment` is retired: `E0350`).
- A comment is a `#` line by itself, or a `#` after a complete statement or an opening `{` on the same line.
- A file may label its parts with whole-line markers: `+++ toml` (header), `+++ license <type>`, `+++ faber` (program), `+++ faber test` (tests), `+++ text stdout` (expected output), and `+++ sexp hir|air|mir|kir|lir` (IR sections). A file with no markers is all program.

Do not write `name: T`. Do not write `int?`. Do not write `//`. Do not put `#` inside an unfinished expression.

```faber locale=en
import from "norma:console"

# English source.
fn greet(string name) → string {
    let string msg ← "Hello, §!"(name)
    return msg
}

main {
    let string m ← greet("world")
    console.print(m)
}
```

```faber locale=en outcome=rejects
import from "norma:console"

main {
    // no
    console.print("en")
}
```

```faber locale=en outcome=rejects
import from "norma:console"

main {
    let int x ← 1 + # no
        2
    console.print("§"(x))
}
```

Detail pages:

- https://faberlang.org/agents/grammar/productions.md — every grammar rule, in EBNF, for tools that need the formal grammar.

Fetch list: https://faberlang.org/agents/index.md
