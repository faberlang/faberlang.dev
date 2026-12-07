+++
title = "Glyphs and Latin"
section = "language"
order = 5
sources = [
  "radix/corpus/operatores/",
  "radix/corpus/assignatio/",
]
+++

## Glyphs and operators

Faber uses universal mathematical and structural glyphs wherever a symbol
carries grammar or operator meaning. Glyphs never localise — they stay
identical across all thirteen reader locales so every Faber program keeps the
same visual skeleton.

### Flow, binding, and transfer {#value-flow}

| Glyph | Meaning |
|---|---|
| `←` | Runtime bind, store, reassignment, and struct-field construction (`Point { x ← 10 }`) |
| `↤` | Conversion-directed assignment into a typed destination (`let f64 f ↤ n`, `count ↤ s ⊥ 0`) |
| `↢` | Await-directed declaration initializer (`let T x ↢ future`, `let T ? ↢ future`) |
| `⇇` | Copy-into writable tensor storage or push one typed item into a `Sink<T>` (`console.out ⇇ "…\n"`) |
| `↑` `↓` | Postfix increment and decrement statements (`count ↑`, `count ↓`) |
| `=` | Compile-time fact — constants, type aliases, enum values, field defaults, annotations |
| `→` | Function return type and function type arrow |
| `⇥` | Alternate exit — typed error channel (`→ T ⇥ E`) |
| `⊥` | Fallback — inline default on a failable call or conversion (`divide(a, b) ⊥ 0`, `raw ↦ int ⊥ 0`) |
| `∴` | Valued single-expression return body or closure joint (`(int n) → int ∴ n * 2`) |
| `✓` `✗` | Value conditional (`cond ✓ when_true ✗ when_false`; also `when cond then when_true else when_false`) |
| `?` | Name hole in binding/parameter/loop slots (`let int ? ← expr`); optional chaining in expressions (`?.`, `?[`, `?(`) |
| `!` | Non-null assertion (`!.`, `![`, `!(`) |
| `¶` | Display-format operator (`value ¶ "spec"`) |

### Type shape and conversion {#type-shape}

| Glyph | Meaning |
|---|---|
| `∷` | Static type ascription (compile-time fact; refuses narrowing/cross-family `E1392`) |
| `↦` | Explicit runtime conversion (`x ↦ f64`, `x ↦ int via floor`) |
| `∪` | Union type (`T ∪ none`, `int ∪ string`) |
| `∩` | Intersection type |

### Comparison, inclusion, and lattice {#comparison}

| Glyph | Meaning |
|---|---|
| `≡` `≢` | Exact equality and inequality (same types required) |
| `≅` `≇` | Promoted exact equality (widens compatible numeric widths) |
| `≈` `≉` | Fuzzy equality — tolerance match (`isclose` defaults) on floats and shaped numeric containers |
| `≺` `≼` `≻` `≽` | Ordering comparisons (`<` and `>` are generic delimiters only) |
| `∈` `∉` | Membership / range containment and generic policy domains (`<via P ∈ [a, b]>`) |
| `⊂` `⊆` `⊃` `⊇` | Strict/non-strict inclusion on `set<T>` and unit-step `range<T>` (methods `.subset`/`.subseteq`/`.supset`/`.supseteq`) |
| `⊏` `⊑` `⊐` `⊒` | Shaped all-element scalar-`bool` comparisons on `tensor`/`vector`/`matrix` (methods `.below`/`.beloweq`/`.above`/`.aboveeq`) |

### Arithmetic, roots, rounding, and constants {#roots}

| Glyph | Meaning |
|---|---|
| `+` `-` `*` `/` `%` | Arithmetic (`/` floors integers: `-7 / 2 ≡ -4`; `%` takes divisor's sign) |
| `÷` | True floating division (`7 ÷ 2` is `3.5`) |
| `⊓` `⊔` | Binary minimum and maximum |
| `⌊x⌋` `⌈x⌉` `⌊x⌉` | Floor, ceiling, and round-to-nearest |
| `√` `∛` `∜` | Square root (floats, float tensors, and `d64`), real cube root (`∛ -8.0 ≡ -2.0`), fourth root |
| `∞` | Floating infinity (and unbounded host loops `for ∞`) |
| `π` | Exact real pi, rounded once into the destination width (`f64`, `f32`, `d64`) |
| `ⅈ` | Imaginary unit for complex numbers (`3.0 + 4.0 ⅈ`) |

The radicals (`√`, `∛`, `∜`) and **seventeen untranslated math prefix words**
(`sin`, `cos`, `tan`, `asin`, `acos`, `atan`, `sinh`, `cosh`, `tanh`, `asinh`,
`acosh`, `atanh`, `exp`, `ln`, `abs`, `sigmoid`, `rsqrt`) bind at prefix
precedence: `sin x`, `cos x * y` is `(cos x) * y`, `√ x + 1` is `(√ x) + 1`.
On `d64`, `√ x` returns the half-even square root at the operand's scale and
faults on negative inputs.

```faber locale=en
import from "norma:console"

main {
    let f64 x ← 16.0
    let f64 r ← sin(π ÷ 2.0)
    let d64 d ← 9.00
    console.out ⇇ "§ § § § §\n"(√ x, ∛ -8.0, ∜ x, r, √ d)
}
```

This prints `4.0 -2.0 2.0 1.0 3.00000000`.

### Tensor algebra and reduction glyphs {#tensor-glyphs}

| Glyph | Meaning |
|---|---|
| `⋅` | Rank-dispatched inner product / matrix multiplication (`vector ⋅ vector`, `matrix ⋅ matrix`, `tensor ⋅ tensor`) |
| `⊗` | Outer product |
| `⊙` `⊘` | Elementwise Hadamard product and division |
| `×` | 3D cross product |
| `⊺` | Postfix rank-2 transpose (`m ⊺`) |
| `∑` `∏` `∀` `∃` | Mathematical reduction glyphs (`sum`, `product`, `all`, `any`) |

### Logical and bitwise {#logical-and-bitwise}

| Glyph | Meaning |
|---|---|
| `∧` `∨` `⊻` `¬` | Bitwise and, or, xor, not (fixed-width on `bits[W]`; two's-complement on integers) |
| `⇐` `⇒` | Left and right bit shift (unmasked on numbers; width-clamped on `bits[W]`) |

Boolean logic uses words: `and`, `or`, `not` (Latin `et`, `aut`, `non`).

### Ranges, delimiters, and punctuation {#ranges}

| Glyph | Type / Role |
|---|---|
| `‥` `…` | Exclusive (`0 ‥ 5`) and inclusive (`0 … 5`) range endpoints |
| `'` | `ascii` literal (`'solum:lege'`) |
| `"` | Line `string` literal; `§` is the template hole (`"n=§"(3)`) |
| `«` `»` | Guillemet `string` literal (multiline, no quote escapes needed; `W0055` nudges `\"` to `«…»`) |
| `` ` `` | Captured `forma` template |
| `\|` | Hex `list<b8>` literal (`\|00ff\|`) |
| `/…/` | Inline `regex` literal (`regex /a+b/`, `_ /a+b/`) |
| `#` | Line comment |
| `@` | Annotation marker (`@ public`, `@ conversion`, `@ option`, `@ answer`) |
| `( )` `[ ]` `{ }` | Grouping/call, list/capacity/index, block/construction/JSON |

## The binding convention matters {#the-binding-convention-matters}

| Glyph | Role | Use for |
|---|---|---|
| `←` / `↤` | **Runtime flow** | Bindings, reassignments, mutations, and runtime struct construction (`Point { x ← 10 }`) |
| `=` | **Compile-time fact** | Module/class constants (`const int N = 10`), field defaults, `type` aliases, enum members, annotations |

```faber locale=en
import from "norma:console"

const int STEP = 1

class Point {
    let int x = 0
    let int y = 0
}

main {
    mut int count ← 0
    count ← count + STEP
    count ↑

    let Point p ← Point { x ← 10, y ← 20 }
    console.out ⇇ "§ §\n"(p.x, count)
}
```

## Vocabulary and structural glyphs

Faber pairs **type-first declarations** (`string name`), **locale-bound
behavioural words** (`fn`, `class`, `let`, `mut`, `if`, `return`), and
**universal glyphs** (`← ↤ → ⇥ ≡ ∪`). Pack files are keyed by canonical Latin
identities; every surface renders the same AST and HIR.

### Core keywords {#latin}

| Category | Keywords (English) | Role |
|---|---|---|
| Declarations | `fn`, `kernel`, `class`, `interface`, `implements`, `type`, `union`, `enum` | Named code and type definitions |
| Bindings & transfer | `let`, `mut`, `ref`, `const`, `return`, `throw`, `yield`, `panic` | Bindings, channel returns, fatal runtime abort (`panic` aborts at runtime — never a TODO stub; use `@ unstable "reason"` for unimplemented stubs) |
| Control flow | `if`, `elif`, `else`, `while`, `for`, `do`, `catch`, `guard`, `switch`, `match`, `trap` | Branching, iteration, closed-set matching, error recovery |

Most keywords are contextual and parsed by grammar position.

### Compared to mainstream languages {#compare}

| Semantic job | Mainstream habit | Faber |
|---|---|---|
| Local declaration | `int count = 0;` | `let int count ← 0` |
| Parameter declaration | `name: String` | `string name` |
| Return type | `-> String`, `: String` | `→ string` |
| Runtime assignment | `x = value` | `x ← value` (or `x ↤ value` with conversion) |
| Equality & ordering | `==`, `!=`, `<=`, `>=` | `≡`, `≢`, `≼`, `≽` |
| Nullability | `T?`, `Option<T>` | `T ∪ none` |
| Value conditional | `c ? a : b` | `when c then a else b` or `c ✓ a ✗ b` |
| Branch + single return | `if (cond) return x` | `if cond then return x` |
| Static ascription vs conversion | `(T)v`, `v.try_into()` | `v ∷ T` (static), `v ↦ T` (runtime) |

## Canonical vs sugar surfaces

Multiple surfaces parse to the same AST/HIR node. `faber format` preserves
some authored sugar, but rewrites the value-conditional glyph form `c ✓ a ✗ b`
to `when c then a else b`.

### Numeric and container type sugar {#numeric-type-sugar}

| Sugar | Canonical form | Domain |
|---|---|---|
| `i8`..`i512`, `u8`..`u512`, `b8`..`b512` | `signed[W]`, `unsigned[W]`, `bits[W]` (`W ∈ 1..=65535`) | Power-of-two integer and raw-bit shorthands |
| `f16`, `bf16`, `f32`, `f64` | `float[5, 10]`, `float[8, 7]`, `float[8, 23]`, `float[11, 52]` | Standard IEEE / bfloat binary floats (`float[S, E, M]` for custom/OCP) |
| `d64` | `decimal[64, 8]` | Fixed-point decimal (`decimal[W, S]` / `decimal[S]`) |
| `cf32`, `cf64` | `complex<f32>`, `complex<f64>` | Complex numbers |
| `tf32[4]`, `ti64[2, 3]` | `tensor<f32, [4]>`, `tensor<i64, [2, 3]>` | Dense tensor |
| `sf32[2, 3]`, `si64[N]` | `sparse<f32, [2, 3]>`, `sparse<i64, [N]>` | Sparse tensor |
| `vf32[4]`, `mf32[4, 4]` | `vector<f32, [4]>`, `matrix<f32, [4, 4]>` | Register vector and matrix |
| `lf32`, `lu32`, `lb8` | `list<f32>`, `list<u32>`, `list<b8>` | Typed list / byte buffer |

```faber locale=en
# Canonical long form
fn canonical_demo() → int {
    let list<f32> values ← empty
    let tensor<f32, [2, 3]> grid ← empty
    let list<b8> bytes ← |00ff|
    return values.length() + grid.length() + bytes.length()
}

# Numeric sugar form (identical AST/HIR)
fn sugar_demo() → int {
    let lf32 values ← empty
    let tf32[2, 3] grid ← empty
    let lb8 bytes ← |00ff|
    return values.length() + grid.length() + bytes.length()
}
```

### Annotation sugar {#annotation-sugar}

Annotations accept either a canonical braced record or concise positional sugar;
both produce the same annotation node:

```faber locale=en
@ option {
    binding = verbose,
    short = "v",
    long = "verbose",
    type = bool,
    global = true,
    description = "Enable verbose output"
}
main {}
```

```faber locale=en
@ option verbose short "v" long "verbose" type bool global description "Enable verbose output"
main {}
```

### Formatting — `faber format` {#author-vs-canonical-formatting}

`faber format` re-emits checked source at the file's own reader locale, keeping
comments and supported authored sugar, except that value-conditional glyphs
are emitted in prefix form. By default it is report-only (exiting
`1` on drift); pass `--write` to apply or `--stdout` to print one file, and
`--width N` (or `[format] width = N` in `faber.toml`) for opt-in line wrapping.

Key layout rules:

- Four-space indentation and Stroustrup braces (`{` on the header line).
- Adds one empty line before and after block statements and nested function
  declarations, while keeping `else`/`elif`, `catch`, and do-`while` attached.
- Collapses runs of multiple empty lines to one and removes blank lines right
  after `{` or directly before `}`.
