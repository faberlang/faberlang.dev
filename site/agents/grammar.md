# Grammar

These are common forms in Faber 1.45.0. See the [production list](grammar/productions.md) for the full grammar.

- A type stands before the name: `string name`, `signed n`.
- A runtime store is `←`; a convert-assign into a typed destination is `↤` (`let signed n ↤ "42" ⊥ 0`); in-place tensor copy or sink delivery is `⇇`.
- A name is bound with `let`, `mut`, or `ref`, and always writes its type slot (`_` infers it): `let signed n ← 0`, `let _ n ← 0`. `?` is the discard name hole (`let signed ? ← expr`). `let` is write-once, `mut` is reassignable, `ref` is a read-only view/name.
- `const signed LIMIT = 3` is a compile-time constant set with `=`. `const size N = 64` is a static size; `let size N ← n` is a runtime size witness. `var` is refused (`E0324`).
- A function is `fn name(signed a) → signed { return a }` (single-expression shorthand `∴ expr`; single-statement shorthand `then stmt`). A `void` function uses a bare `return`.
- Entry points are `main { }`, `main async { }`, `main exit N { }`, and `main args argv { }`.
- Branches are `if`, `elif`, and `else`; value conditionals are `when c then a else b` or `c ✓ a ✗ b`; closed-set dispatch is `match`; open-value dispatch is `switch`.
- Loops are `for from xs let x { }`, `for exclusive n let i { }`, `for inclusive n let i { }`, `for range lo ‥ hi let i { }`, `for ∞ let i { }`, `for ∞ while cond { }`, and `for ∞ until cond { }`. Lockstep sources join with `with`; nested clauses join with `,`; single-clause and lockstep heads accept `while`/`until` and `if` guards.
- Comparisons are `≺`, `≼`, `≻`, `≽`, `≡`, `≢`, `≅`, `≇`, `≈`, `≉`; shaped all-element comparisons are `⊏`, `⊑`, `⊐`, `⊒`; set/range inclusions are `⊂`, `⊆`, `⊃`, `⊇`.
- Optional types are `T ∪ none`; the missing value is `null`; optional access is `?` / `!` (`x?field`, `x!field`); coalescing is `coalesce` (`⁇`).
- Collection bounds and exact text lengths use brackets: `list<T, [N]>`, `list<T, [lo … hi]>`, `string[N]`, `ascii[N]`, `queue<T, [N]>`, `stack<T, [N]>`. Empty collections take `empty` in a typed slot.
- Numeric widths include `signed[W]` / `unsigned[W]` / `bits[W]` up to 65535 (`i8`..`i512`, `u8`..`u512`, `b8`..`b512`), `float[S, E, M]` (`f16`, `bf16`, `f32`, `f64`), `decimal[W, S]` (`d64`), `complex<T>` (`cf32`, `cf64`, `ⅈ`), `inf`, and ranged `trapping` / `saturating` / `wrapping` cells.
- Host integer expressions can widen for exact results. Kernels reject operations outside the supported 64-bit envelope. The destination policy applies at the store. Bare integer types use `trapping`; `saturating` clamps and `wrapping` wraps.
- A conversion is `↦` (or `↤` into a typed place). A float or decimal to an integer names its rounding: `x ↦ signed via floor|ceil|trunc|half_even`.
- Strings containing quotes use guillemets `«she said "hi"»`; formatting uses `"Hello, §!"(name)`.
- A recoverable error channel is `→ T ⇥ E`, thrown with `throw`, guarded with `require` / `reject`, handled with `do` / `catch`, `trap { }`, or inline `⊥ default`. Unrecoverable faults use `panic` and `assert`.
- Parameter markers `ref`, `mut`, `own`, and `copy` sit before the type; calls repeat `mut`, `own`, and `copy` (`E1550`). Copying a non-duplicable channel or `Closable` value is `E1663`; acquiring a bounded buffer from a named place without `copy`/`own`/`ref` is `E1666`.
- Closures use `fn (T x) capture → R` (capturing) or `fn (T x) static → R` (allocation-free).
- A call to `fn f() async → T` returns `async<T>`. In an asynchronous context, use `let T x ↢ fut`, `let T x ← await fut`, or `return await fut`. A `stream` can also use `yield await fut`.
- An `answer` declaration defines a typed route. Use `call` for a single reply and `open` for a channel. See [route examples](reference/answer.md).
- A [space](reference/space.md) declares a finite domain. A `point<D>` names a member of domain `D`, and `for from D let p` visits its members.
- An eligible synchronous function can use the [arena modifier](reference/arena.md) to release temporary storage on return.
- Imports are `import from "./greet"` and `import from "faber:text"` (or `let alias` / `let { member }`). Exported declarations carry `@ public`.
- Generic parameters include `<T>`, `<size N>`, `<via P ∈ […]>`, `<float F>`, `<signed S>`, `<unsigned U>`, `<bits B>`, `<word W>`, `<page P>`, and `<decimal D>`.
- Kernels are `kernel name(...) [relaxed|unsafe] → R { … }` (`fragment` is retired: `E0350`).
- A comment is a `#` line by itself, or a `#` after a complete statement or an opening `{` on the same line.
- A file may label its parts with whole-line markers: `+++ toml` (header), `+++ faber` (program), `+++ faber test` (tests), `+++ text stdout` (expected output). A file with no markers is all program.

Do not write `name: T`. Do not write `signed?`. Do not write `//`. Do not put `#` inside an unfinished expression.

```faber locale=en
import from "faber:console"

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
import from "faber:console"

main {
    // no
    console.print("en")
}
```

```faber locale=en outcome=rejects
import from "faber:console"

main {
    let signed x ← 1 + # no
        2
    console.print("§"(x))
}
```

Detail pages:

- https://faberlang.org/agents/grammar/productions.md — every grammar rule, in EBNF, for tools that need the formal grammar.

Fetch list: https://faberlang.org/agents/index.md
