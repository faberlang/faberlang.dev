# Reference

One page per `faber explain` entry, generated from the compiler registry so
it cannot drift from it. Fetch a page, or run the same lookup locally:

```bash
faber explain fn
faber explain fn --json
```

Each page names its registry term, its section, and any alternate spelling.
Latin spellings are accepted lookups; the documented spelling is English.

## Keywords

- [<](<.md) — Declares a type alias.
- [>](>.md) — Declares a type alias.
- [all](all.md) — Marks a test hook as applying to every case.
- [args](args.md) — Binds command-line arguments for an entry point.
- [as](as.md) — Introduces an alias name.
- [assert](assert.md) — Asserts that a condition is true at runtime.
- [async](async.md) — Callable posture for asynchronous finite functions.
- [async_setup](async_setup.md) — Registers an async before-each test hook.
- [async_teardown](async_teardown.md) — Registers an async after-each test hook.
- [at](at.md) — One shared at [i] coordinate on a lockstep list walk.
- [await](await.md) — Awaits a `promise` and discards the success value.
- [axis](axis.md) — A size-generic kernel reduces along an axis of a tensor whose extents are fixed per instantiation.
- [batch](batch.md) — do batch defers recoverable kernel errors to its owning catch.
- [bool](bool.md) — Primitive types `bool`, `void`, and `unknown`.
- [break](break.md) — Breaks out of the innermost loop.
- [call](call.md) — `call` opens a `channel` endpoint and materializes the stream with an explicit `conversion` target.
- [case](case.md) — Introduces a branch inside a `switch` or `match` statement.
- [catch](catch.md) — Starts a catch block.
- [class](class.md) — Declares a concrete type with fields and methods.
- [column](column.md) — Declares one typed column inside a schema body (experimental).
- [comptime](comptime.md) — Computes a module constant's value at build time.
- [const](const.md) — Declares a compile-time constant.
- [continue](continue.md) — Continues with the next loop iteration.
- [cursor](cursor.md) — The generator posture word marks a synchronous stream function.
- [debug](debug.md) — Writes a debug value to standard error.
- [default](default.md) — Starts the default branch of a `switch` or `match` statement.
- [describe](describe.md) — Groups related test cases into a named suite.
- [description](description.md) — Attaches a description string to CLI metadata.
- [device](device.md) — A checked device region: `do device { … } catch e { … }` holds kernel launches that stay on the device, with one fault report at the block exit.
- [do](do.md) — Starts a scoped do-while style loop.
- [elif](elif.md) — Adds an else-if branch after a previous si branch.
- [eligible](eligible.md) — Eligible blocks retain regular do control flow while marking active placement permission.
- [else](else.md) — Runs the fallback branch when preceding conditional branches do not match.
- [embed](embed.md) — Embeds a package file into a module constant at build time.
- [enum](enum.md) — Declares an enumeration.
- [errors](errors.md) — Marks a function parameter or binding as carrying an error value.
- [exclusive](exclusive.md) — Creates an implied zero-start exclusive range with the English `exclusive` keyword.
- [exit](exit.md) — Sets the exit code or exit expression for an entry point.
- [expect_failure](expect_failure.md) — Defines a single test case and its modifiers.
- [false](false.md) — Represents the false boolean value and can prefix a falsity check.
- [flaky](flaky.md) — Rejected by faber test because flaky retries are not executed.
- [float](float.md) — Primitive floating-point number type.
- [fn](fn.md) — Declares a named function or method.
- [for](for.md) — Starts a for-each iteration statement.
- [format](format.md) — Creates a formatted string with `§` placeholders.
- [from](from.md) — Extracts fields from a value into local bindings.
- [generator](generator.md) — Callable posture for synchronous stream (generator) functions.
- [global](global.md) — Marks an option or operand as global.
- [guard](guard.md) — Groups early-exit guard checks before the main body of a function.
- [if](if.md) — Starts a conditional branch that runs when its condition is true.
- [implements](implements.md) — Declares that a type implements one or more `interface` contracts.
- [import](import.md) — Imports names from another module or package source, including the `norma:*` stdlib.
- [inclusive](inclusive.md) — Creates an implied zero-start inclusive range with the English `inclusive` keyword.
- [instant](instant.md) — Absolute point-in-time primitive with precision contract.
- [int](int.md) — Primitive integer number type.
- [interface](interface.md) — Declares a behavioral contract with method signatures.
- [internal](internal.md) — Member privacy: `@ private` is module-scoped, `@ internal` is package-scoped, and construction literals require every instance field to be visible.
- [is](is.md) — Tests whether a value's runtime type is a given type.
- [lambda](lambda.md) — Anonymous functions use a lexical block, a single then statement, or an expression body.
- [let](let.md) — Declares an inferred immutable local.
- [line](line.md) — Reads one line of input.
- [list](list.md) — Built-in ordered list type: literals, indexed access, and the collection method surface.
- [list<b8>](list<b8>.md) — A byte buffer is a list<b8>; hex literals like |de ad be ef| write one.
- [main](main.md) — Declares the synchronous program entry point.
- [map](map.md) — Built-in key/value map type: literals, bracket access, and the map method surface.
- [match](match.md) — Starts an exhaustive pattern match over a value or values.
- [mut](mut.md) — Declares a mutable binding.
- [mut (function)](mut (function).md) — Marks a mutable borrowed parameter.
- [never](never.md) — Primitive never type for code paths that do not return normally.
- [not](not.md) — Negates a boolean expression.
- [object](object.md) — Declares a type alias.
- [only](only.md) — Marks a test as the only test to run.
- [only_in](only_in.md) — Restricts a test to a named environment or target.
- [operand](operand.md) — Declares a CLI operand annotation.
- [option](option.md) — Declares a CLI option annotation.
- [optional](optional.md) — Marks a named declaration slot (parameter or `class` field) as voluntary — the caller or provider may omit the value.
- [options](options.md) — Binds CLI options metadata to a function declaration.
- [page](page.md) — `page` marks a page-aligned buffer generic type parameter; it cannot be combined with a `@ radix type` bound.
- [panic](panic.md) — Raises a fatal error or panic.
- [pass](pass.md) — Marks an explicit no-op statement.
- [print](print.md) — Diagnostic output severities: nota, vide, and mone.
- [private](private.md) — Marks a declaration as module-private (the default tier).
- [promise](promise.md) — Promise-like result type associated with async finite functions.
- [protected](protected.md) — Reserved visibility annotation rejected by semantic analysis.
- [public](public.md) — Marks an import as re-exported from the current module.
- [range (loop)](range (loop).md) — Selects numeric range iteration in a `for` loop.
- [ratio](ratio.md) — Labeled ad-hoc record type: construction, .name access, objectPattern, and holes.
- [read](read.md) — Reads input from the active input stream.
- [readonly](readonly.md) — Constrains a function not to mutate its receiver or parameters.
- [ref](ref.md) — Introduces borrowed iteration or borrowed parameters.
- [reject](reject.md) — Reject a condition or throw a recoverable error.
- [repeat](repeat.md) — Runs a test N times and passes only if every run passes.
- [require](require.md) — Require a condition or throw a recoverable error.
- [rest](rest.md) — Collects remaining parameters, operands, or extracted fields.
- [return](return.md) — Returns a value from a function.
- [schema](schema.md) — Declares an application-owned relational heading (experimental).
- [selective_import](selective_import.md) — Selective imports bind exported members by name with a braced object pattern.
- [self](self.md) — Refers to the current instance inside a method.
- [set](set.md) — Built-in set collection type: membership and the set algebra method surface.
- [setup](setup.md) — Registers a before-each test hook.
- [skip](skip.md) — Marks a test case as skipped with a reason.
- [spread](spread.md) — Spreads an array or collection literal into its surrounding expression.
- [step](step.md) — Sets the step for a range.
- [string (type)](string (type).md) — Primitive string/text type.
- [switch](switch.md) — Starts a value-based branch statement.
- [tag](tag.md) — Attaches a test tag string.
- [teardown](teardown.md) — Registers an after-each test hook.
- [test](test.md) — Defines a single test case and its modifiers.
- [throw](throw.md) — Throws a recoverable error.
- [timeout](timeout.md) — Sets a wall-clock timeout in seconds for a test modifier.
- [todo](todo.md) — Marks a test case as pending future work with a reason.
- [true](true.md) — Represents the true boolean value and can prefix a truthiness check.
- [tuple](tuple.md) — Labeled `tuple` elements: type args, construction, member access, objectPattern, and holes.
- [type](type.md) — Declares a type alias.
- [union](union.md) — Declares a tagged union with variant payloads.
- [unknown](unknown.md) — Primitive types `bool`, `void`, and `unknown`.
- [until](until.md) — Stop guard (`until` / `until`) on a `for` loop head that breaks when true before optional `if` filtering and body entry.
- [variant](variant.md) — Constructs a tagged union variant.
- [void](void.md) — Primitive no-value return type.
- [warn](warn.md) — Writes a warning message.
- [while](while.md) — Repeats a block while a condition remains true.
- [word](word.md) — `word` marks a word-aligned generic type parameter; it cannot be combined with a `@ radix type` bound.
- [write](write.md) — Writes a value to standard output.
- [yield](yield.md) — Yields one value from a generator.
- [∩](∩.md) — Bounds a type parameter by the intersection of two contracts.
- [∪](∪.md) — Declares a type alias.

## Operators

- [!(](!(.md) — Asserted member, index, and call access on known-present values.
- [!.](!..md) — Asserted member, index, and call access on known-present values.
- [![](![.md) — Asserted member, index, and call access on known-present values.
- [+](+.md) — `+` adds two numbers and concatenates two strings.
- [=](=.md) — Assigns a value; `↞` is planned shaped conversion into the destination shape and is not yet implemented.
- [?(](?(.md) — A `?(` call runs only when the function value is present, and gives `none` when it is absent.
- [?.](?..md) — Null-safe member, index, and call access.
- [?[](?[.md) — Null-safe member, index, and call access.
- [and](and.md) — Combines boolean expressions with logical and.
- [coalesce](coalesce.md) — Provides a default when the left side holds `null`.
- [list<T, size lo ‥ hi>](list<T, size lo ‥ hi>.md) — A length range on a list: growing past the maximum or shrinking below the minimum reports on the error channel, and a range of at least one element is never empty.
- [modulus<u16>](modulus<u16>.md) — Unsigned 16-bit modular-word arithmetic and bit-pattern edges.
- [modulus<u32>](modulus<u32>.md) — Unsigned 32-bit modular-word arithmetic and bit-pattern edges.
- [modulus<u64>](modulus<u64>.md) — Unsigned 64-bit modular-word arithmetic and bit-pattern edges.
- [modulus<u8>](modulus<u8>.md) — Unsigned 8-bit modular-word arithmetic and bit-pattern edges.
- [non est](non est.md) — Bitwise or and est-negation operators.
- [or](or.md) — Combines boolean expressions with logical or.
- [saturating<W, 0 ‥ ROWS>](saturating<W, 0 ‥ ROWS>.md) — A module-scope static size ends a ranged policy's range; an affine size term writes an interior, and a size witness may end it at run time.
- [saturating<W, lo ‥ hi>](saturating<W, lo ‥ hi>.md) — A range as the second argument of saturating: a store clamps into the range, not only into the width.
- [Sink<T> ⇇ T](Sink<T> ⇇ T.md) — Sink-into writes one exactly typed item with ⇇, the operator form of sink.sink(item).
- [then](then.md) — Introduces a compact statement consequent.
- [trapping<W, 0 ‥ ROWS>](trapping<W, 0 ‥ ROWS>.md) — A module-scope static size ends a ranged policy's range; an affine size term writes an interior, and a size witness may end it at run time.
- [trapping<W, lo ‥ hi>](trapping<W, lo ‥ hi>.md) — A range as the second argument of trapping: a store inside the range keeps its value, a store outside it traps.
- [when](when.md) — The value conditional: when c then a else b, one level only.
- [whole-width range](whole-width range.md) — The existing store-policy spellings are the whole-width range: saturating<u8> is saturating<u8, 0 … 255>, u8 is trapping<u8, 0 … 255>.
- [wrapping](wrapping.md) — Unsigned 32-bit modular-word arithmetic and bit-pattern edges.
- [wrapping<W, 0 ‥ ROWS>](wrapping<W, 0 ‥ ROWS>.md) — A module-scope static size ends a ranged policy's range; an affine size term writes an interior, and a size witness may end it at run time.
- [wrapping<W, lo ‥ hi>](wrapping<W, lo ‥ hi>.md) — A range as the second argument of wrapping: a store wraps around the range, offset by its low end.
- [§](§.md) — String-template substitution holes inside quoted literals.
- [¬](¬.md) — Bitwise and, or, xor, not, and shifts on `int` operands.
- [¶](¶.md) — Format operator: value ¶ "spec" renders a number, `string`, or `instant` as `string`.
- [×](×.md) — Glyph cross product: width-3 vectors × multiply into the perpendicular vector.
- [÷](÷.md) — Tensor division semantics: floored integer ⊘, / and %, exact ÷ into float, IEEE float division by zero.
- [π](π.md) — The math constant π: an exact real that rounds once into the width that stores it.
- [‥](‥.md) — Half-open and inclusive range endpoints in `for` `range` and ∈.
- […](….md) — Half-open and inclusive range endpoints in `for` `range` and ∈.
- [ⅈ](ⅈ.md) — Postfix ⅈ rotates a complex value by the imaginary unit.
- [←](←.md) — Assigns a value; `↞` is planned shaped conversion into the destination shape and is not yet implemented.
- [↑](↑.md) — Postfix increment statement for a mutable `int` place.
- [→](→.md) — Success return type and recoverable alternate-exit type in function signatures.
- [↓](↓.md) — Postfix increment statement for a mutable `int` place.
- [↞](↞.md) — Assigns a value; `↞` is planned shaped conversion into the destination shape and is not yet implemented.
- [↠](↠.md) — Converts a value; `↠` is planned element conversion preserving container shape and is not yet implemented.
- [↢](↢.md) — Awaits a `promise` while initializing an ordinary binding.
- [↤](↤.md) — Conversion-directed assignment: evaluate the right side, convert it to the statically known type of the left place through the ↦ route, then assign.
- [↦](↦.md) — Converts a value; `↠` is planned element conversion preserving container shape and is not yet implemented.
- [⇇](⇇.md) — Copy-into: target ⇇ value writes every value of a tensor into the existing storage of another tensor; storage identity is preserved and ← only ever rebinds a name.
- [⇐](⇐.md) — Bitwise and, or, xor, not, and shifts on `int` operands.
- [⇒](⇒.md) — Bitwise and, or, xor, not, and shifts on `int` operands.
- [⇥](⇥.md) — Success return type and recoverable alternate-exit type in function signatures.
- [∇](∇.md) — Postfix ∇ parses a gradient request with optional selected places, but semantic support is not implemented.
- [∈](∈.md) — Checks whether a value appears in a collection.
- [∉](∉.md) — Checks whether a value appears in a collection.
- [√](√.md) — Prefix radicals √ ∛ ∜ on a float: square, cube and fourth root, sugar for .sqrt() and .cbrt().
- [∛](∛.md) — Prefix radicals √ ∛ ∜ on a float: square, cube and fourth root, sugar for .sqrt() and .cbrt().
- [∜](∜.md) — Prefix radicals √ ∛ ∜ on a float: square, cube and fourth root, sugar for .sqrt() and .cbrt().
- [∧](∧.md) — Bitwise and, or, xor, not, and shifts on `int` operands.
- [∨](∨.md) — Bitwise or and est-negation operators.
- [∴](∴.md) — Compact statement bodies via ergo and valued-return bodies via ∴.
- [∷](∷.md) — Converts a value; `↠` is planned element conversion preserving container shape and is not yet implemented.
- [≅](≅.md) — Numeric value equality (≅) after promotion join — exact, not fuzzy float.
- [≇](≇.md) — Numeric value equality (≅) after promotion join — exact, not fuzzy float.
- [≈](≈.md) — `≈` between integers is exact tolerance equality: `10^9 ⋅ |a − b| ≤ max(|a|, |b|)` at every width, with no overflow in the difference, the magnitude or the scaled product.
- [≉](≉.md) — `≈` between integers is exact tolerance equality: `10^9 ⋅ |a − b| ≤ max(|a|, |b|)` at every width, with no overflow in the difference, the magnitude or the scaled product.
- [≡](≡.md) — Equality and ordering comparisons returning `bool`.
- [≢](≢.md) — Equality and ordering comparisons returning `bool`.
- [≺](≺.md) — Whole-string ordering on text compares Unicode code points.
- [≻](≻.md) — Whole-string ordering on text compares Unicode code points.
- [≼](≼.md) — Inclusive less-than-or-equal orders scalars and strings with Orderable dispatch and lifts per element over numeric lists.
- [≽](≽.md) — Inclusive greater-than-or-equal orders scalars and strings with Orderable dispatch and lifts per element over numeric lists.
- [⊂](⊂.md) — Tests strict and inclusive subset and superset relations on sets.
- [⊃](⊃.md) — Tests strict and inclusive subset and superset relations on sets.
- [⊆](⊆.md) — Tests strict and inclusive subset and superset relations on sets.
- [⊇](⊇.md) — Tests strict and inclusive subset and superset relations on sets.
- [⊏](⊏.md) — Fused whole-aggregate square comparison glyphs (⊏, ⊑, ⊐, ⊒) and methods (below, beloweq, above, aboveeq) on tensor, vector, and matrix.
- [⊐](⊐.md) — Fused whole-aggregate square comparison glyphs (⊏, ⊑, ⊐, ⊒) and methods (below, beloweq, above, aboveeq) on tensor, vector, and matrix.
- [⊑](⊑.md) — Fused whole-aggregate square comparison glyphs (⊏, ⊑, ⊐, ⊒) and methods (below, beloweq, above, aboveeq) on tensor, vector, and matrix.
- [⊒](⊒.md) — Fused whole-aggregate square comparison glyphs (⊏, ⊑, ⊐, ⊒) and methods (below, beloweq, above, aboveeq) on tensor, vector, and matrix.
- [⊓](⊓.md) — Maximum/minimum infix operators on scalars, lists, and tensors, including chained clamp syntax.
- [⊔](⊔.md) — Maximum/minimum infix operators on scalars, lists, and tensors, including chained clamp syntax.
- [⊗](⊗.md) — Glyph outer product: vector ⊗ vector yields the rank-summed matrix of pairwise products.
- [⊘](⊘.md) — Assigns a value; `↞` is planned shaped conversion into the destination shape and is not yet implemented.
- [⊙](⊙.md) — Glyph Hadamard: identical-shape elementwise product on vectors, matrices, and tensors.
- [⊚](⊚.md) — Assigns a value; `↞` is planned shaped conversion into the destination shape and is not yet implemented.
- [⊛](⊛.md) — Assigns a value; `↞` is planned shaped conversion into the destination shape and is not yet implemented.
- [⊜](⊜.md) — Assigns a value; `↞` is planned shaped conversion into the destination shape and is not yet implemented.
- [⊥](⊥.md) — Converts a value; `↠` is planned element conversion preserving container shape and is not yet implemented.
- [⊺](⊺.md) — Postfix ⊺ transpose: rank-2 tensor [M,N] becomes [N,M].
- [⊻](⊻.md) — Bitwise and, or, xor, not, and shifts on `int` operands.
- [⋅](⋅.md) — Glyph inner product: vector ⋅ vector reduces to a scalar dot product.
- [⌈](⌈.md) — Rounding glyphs: floor, ceiling, and nearest with ties to the even neighbour.
- [⌉](⌉.md) — Rounding glyphs: floor, ceiling, and nearest with ties to the even neighbour.
- [⌊](⌊.md) — Rounding glyphs: floor, ceiling, and nearest with ties to the even neighbour.
- [⌋](⌋.md) — Rounding glyphs: floor, ceiling, and nearest with ties to the even neighbour.
- [✓](✓.md) — The value conditional: when c then a else b, one level only.

## Annotations

- [@](@.md) — Introduces an annotation for the following declaration or statement.
- [alias](alias.md) — CLI root with options, operands, subcommands, and module mounts.
- [cli](cli.md) — CLI root with options, operands, subcommands, and module mounts.
- [command](command.md) — CLI root with options, operands, subcommands, and module mounts.
- [commands](commands.md) — CLI root with options, operands, subcommands, and module mounts.
- [faber](faber.md) — Marks declarations deprecated and configures scoped diagnostic policy under the reserved @ faber annotation root.
- [unstable](unstable.md) — Marks an interface method as planned but unavailable for a target.
- [version](version.md) — Attaches a version string to a CLI root.

## Literals

- [forma](forma.md) — Captured backtick templates for bound payloads.
- [null](null.md) — Null literal and nullable union bindings.
- [∞](∞.md) — Non-finite floating-point literals with contextual width, unary negation, and fail-closed integer contexts.

## Modifiers

- [capture](capture.md) — Marks a closure or function type as capturing outer bindings.
- [pure](pure.md) — Marks a function, closure, or function type as effect-free.
- [static](static.md) — Marks a function, method, closure, or function type as allocation-free.
- [throws](throws.md) — Marks a function as able to throw along a recoverable channel.

## Types

- [atomic](atomic.md) — atomic<i32> operations are storage-sensitive compiler-owned methods.
- [bench](bench.md) — Marks a test for metered or measured execution.
- [block-string](block-string.md) — Block `string` literals with embedded quotes and newlines.
- [char](char.md) — Built-in one-scalar char type: literals, comparisons, classification predicates and conversions.
- [f16](f16.md) — the bare `f16` type-position width marker.
- [first](first.md) — Marks a test for metered or measured execution.
- [guillemet](guillemet.md) — Guillemet `string` literals: quotes and apostrophes need no escape.
- [matrix](matrix.md) — matrix<T, [R, C]> is a register-class type distinct from tensor.
- [named-holes](named-holes.md) — Named template holes, positional rendering, and forma capture.
- [none](none.md) — The absent-member type: `none` is the type, `null` is its value.
- [range](range.md) — Built-in range type: exclusive `‥`, inclusive `…`, stepped ranges, printing and iteration.
- [string](string.md) — Built-in string type: quoted literals, template application, and the text method surface.
- [take_last](take_last.md) — Marks a test for metered or measured execution.
- [tensor](tensor.md) — tensor<T, Figura> declaration shell with a rank-0 `empty` shape.
- [trap](trap.md) — The result of a capture boundary: trap { ... } reifies the error channel into a value read by match.
- [trapped](trapped.md) — The result of a capture boundary: trap { ... } reifies the error channel into a value read by match.
- [vector](vector.md) — vector type declarations: long form and vf32 sugar.

## Concepts

- [bits-2](bits-2.md) (`bits`) — A raw-bits generic type parameter stays opaque while accepting b8 through b64 witnesses.
- [copy](copy.md) — D-6: a copy parameter receives a deep duplicate at entry; the caller's value is untouched.
- [manifest](manifest.md) — faber.toml package metadata for build, run, and test.
- [own](own.md) — An own parameter is the callee's own value: it is writable by method call, field store, reassignment, and element store.
- [prae](prae.md) — Angle-bracket generic parameters on functions and declarations.
- [reducta-first](reducta-first.md) — First-match reduction: `reduce` via `first` ex <tensor> `let` x { `return` <predicate> } yields the first live element (row-major) whose predicate holds, `none` for no match and empty sources.
- [signed](signed.md) — The Latin markers `signed` and `unsigned` constrain generic type parameters to fixed signed and unsigned integer widths.
- [sum](sum.md) — Sequential sum-reduce expression: `reduce` via `sum` ex <tensor> apud [i] `let` s.
- [targets](targets.md) — Compilation backends listed by faber targets or radix targets.
- [thread](thread.md) — Distributed `reduce` via `sum` ex … `thread` reduction inside an @ `kernel`.
- [unsigned](unsigned.md) — The Latin markers `signed` and `unsigned` constrain generic type parameters to fixed signed and unsigned integer widths.
- [∀](∀.md) — Reduction glyphs compute sums, products, and all-or-any predicates over a source.
- [∃](∃.md) — Reduction glyphs compute sums, products, and all-or-any predicates over a source.
- [∏](∏.md) — Reduction glyphs compute sums, products, and all-or-any predicates over a source.
- [∑](∑.md) — Reduction glyphs compute sums, products, and all-or-any predicates over a source.

## Conversions

- [Bits](Bits.md) — The Bits `conversion` hint is retired: a bit pattern is a b16, b32 or b64 value, and ↦ bN reads or writes it — u16↔f16, u16↔bf16, u32↔f32, u64↔f64 only.
- [finite](finite.md) — finite()-style NaN detection on float payloads via the bN field-read gate (exponent 0xFF, fraction ≠ 0).
- [via](via.md) — A convert hint is a via clause on the conversion: `x ↦ u32 via hex`. The clause binds tighter than the ⊥ default and chains.

Fetch list: https://faberlang.dev/agents/index.md
