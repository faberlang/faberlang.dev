+++
title = "Compiler internals: source to output"
section = "compiler"
order = 0
sources = [
  "faberlang/faber 1.32.0",
]
+++

This is a source-guided manual of the **Faber 1.32.0** compiler and runtimes.
It is not a language specification or a promise of full support on every
target. The implementation and the Cargo features of the binary being used
determine what is available.

## Reading map

| Page | Purpose |
| --- | --- |
| [Documentation standard](/compiler/documentation-standard.html) | What file headers, public items, and implementation comments must explain. |
| [HIR](/compiler/hir.html) | The source-structured representation, analysis state, and companion facts. |
| [MIR](/compiler/mir.html) | Execution-shaped control flow, storage, validation, and consumers. |
| [Adding a target](/compiler/adding-a-target.html) | Static backend integration, traced through the C emitter. |

Source links point into the public
[faberlang/faber](https://github.com/faberlang/faber) repository on `main`
(aligned with Faber 1.32.0). Some shared enums and feature-gated branches
mention targets or device runtimes whose implementations are gated behind
Cargo features or private crates. Their presence in an enum is not evidence
that a backend is compiled into a given binary. For grammar and source
examples, use [the grammar](/reference/grammar.html),
[the corpus](/libraries/corpus.html), and
[the authoring skill](https://github.com/faberlang/faber/blob/main/skills/faber/SKILL.md).

## The four-IR compiler spine {#four-ir-spine}

Radix lowers Faber source through four distinct intermediate representations,
each with its own crate boundary and invariants:

1. **HIR** (`radix-hir`): source-structured semantic tree with resolved
   `DefId`s, `TypeId`s, and a separate serializable `HirPresentation` sidecar.
   Drives diagnostics, formatting/locale re-emission (`radix-hir-faber`),
   portable analyzed-HIR envelopes (`radix-hir-fhir`), and HIR source emitters
   (such as `radix-hir-c`).
2. **AIR** (`radix-air-nodes`, `radix-air`, `radix-air-bridge`,
   `radix-air-stablehlo`): array and differentiable IR for reverse-mode
   automatic differentiation (`@ radix backward`), tensor-graph transforms, and
   StableHLO emission.
3. **MIR** (`radix-mir`, `radix-mir-lower`): execution-shaped control-flow
   graph with explicit storage, temporaries, and terminators, guarded by the
   `ValidatedMir` proof token. Feeds Cranelift native/JIT execution
   (`radix-mir-clif`), portable MIR images (`radix-mir-fmir`), MIR emitters,
   and the opt-in MIR interpreter (`radix-mir-interpreter` +
   `radix-mir-values`).
4. **KIR** (`radix-kir`, `radix-kir-lower`, `radix-kir-msl`, `radix-kir-ptx`,
   `radix-kir-llvm`, `radix-kir-clif`): kernel IR for device lowering into
   Apple Metal MSL, NVIDIA PTX, AMDGCN LLVM IR, and multicore CPU Cranelift
   kernels.

```text
UTF-8 source + reader locale + explicit import context
  -> tokens + interner                         radix-lexer        (Latin Zone)
  -> English AST nodes                         radix-parser / radix-syntax  (Seam 2)
  -> collect -> resolve -> HIR lowering        radix-semantic
  -> typecheck + post-typecheck analyses       radix-semantic
  -> coherent analyzed module                  radix-module driver
       |
       +-> HIR source emission                 radix-hir-c / radix-hir-faber / ...
       +-> analyzed-HIR artifact               radix-hir-fhir + driver assembly
       +-> AIR differentiable tensor lane      radix-air / radix-air-stablehlo
       +-> HIR-to-MIR lowering + validation    radix-mir-lower / radix-mir
             +-> native object or JIT (default)  radix-mir-clif + runtime/clif
             +-> device kernel lowering (KIR)    radix-kir-lower -> msl / ptx / llvm / clif
             +-> portable MIR image              radix-mir-fmir + package assembly
             +-> opt-in MIR interpretation       radix-mir-interpreter + radix-mir-values
```

The diagram describes data flow, not a promise that every command visits every
box. `radix-module` sequences module compilation; `radix-program` composes
module analyses into package graphs and artifacts; `faber` owns user-facing
policy, output writing, external tool invocation, and execution orchestration.
There is no second package-specific parser or typechecker.

## Seam 2: Latin/English compartmentalization {#seam-2}

Faber separates its multi-locale reader surface from uniform English compiler
internals across a strict boundary known as **Seam 2**:

- **Latin Zone:** canonical Latin keys and token identities stay confined to
  `locale/*/pack.toml`, `radix-lexer`, `radix-semantic::locale`, and static
  `*_SPECS` lookup tables.
- **Parser translation:** `radix-parser` translates reader tokens into
  strongly-typed English AST nodes (`radix-syntax`).
- **Uniform English downstream:** semantic passes, HIR/AIR/MIR/KIR nodes,
  emitters, and runtimes operate on uniform English names rather than per-locale
  spellings.
- **Projection back to the reader locale:** `radix-hir-faber` (for formatting
  and locale conversion) and diagnostic rendering project canonical identities
  back through the active locale pack. `radix-hygiene` ratchets naming
  compliance across the workspace.

### 1. Establish source context before lexing

The product resolves reader packs in
[faber's locale policy](https://github.com/faberlang/faber/blob/main/crates/faber/src/package/locale.rs).
Package per-file selection lives in
[source_files.rs](https://github.com/faberlang/faber/blob/main/crates/radix-program/src/source_files.rs).
The intended precedence is an explicit reader override, file frontmatter,
package locale, then the product default (`en`). Diagnostic locale selection is
separate: changing message rendering must not change the reader language.
The module layer receives that policy via `Config` and `Session` in
[session.rs](https://github.com/faberlang/faber/blob/main/crates/radix-module/src/driver/session.rs).

[Source preparation](https://github.com/faberlang/faber/blob/main/crates/radix-module/src/driver/source.rs)
and
[frontmatter handling](https://github.com/faberlang/faber/blob/main/crates/radix-module/src/driver/file_frontmatter.rs)
keep the body and its source offsets available. Import contracts are explicit
inputs to `driver::compile`; they are not guessed by the code generator.

### 2. Lex and parse

[radix-lexer](https://github.com/faberlang/faber/blob/main/crates/radix-lexer/src/lib.rs)
produces tokens and an `Interner`. Symbols belong to that interner. Spans use
byte offsets, not character positions; identifier normalization does not
rewrite literal payloads. Keywords are lexed as identifiers with
reader-keyword identity information that the parser claims.

[radix-parser](https://github.com/faberlang/faber/blob/main/crates/radix-parser/src/lib.rs)
builds the untyped syntax model in
[radix-syntax](https://github.com/faberlang/faber/blob/main/crates/radix-syntax/src/lib.rs),
allocating phase-local node IDs and recovering at syntax boundaries. Lexical
errors stop the driver front end; recovered parse diagnostics can be retained
while semantic analysis finds additional errors. The final error-bearing
analysis must not become emitted output. See the actual continuation checks in
[the module driver](https://github.com/faberlang/faber/blob/main/crates/radix-module/src/driver/mod.rs).

### 3. Analyze and qualify

[radix-semantic](https://github.com/faberlang/faber/blob/main/crates/radix-semantic/src/lib.rs)
owns collection, resolution, AST-to-HIR lowering, typechecking, and
post-typecheck analyses.
[The pass registry](https://github.com/faberlang/faber/blob/main/crates/radix-semantic/src/passes/mod.rs)
is the navigation map; `analyze_with_cli` in the semantic crate is the
execution coordinator. Collection, resolution, and HIR-lowering hard errors
stop this front half. Later analyses accumulate diagnostics; warnings alone are
not failure. Pass configuration and target qualification matter, so not every
analysis runs with identical policy on every route.

The driver packages a successful analysis as `AnalyzedModule`: HIR, type and
symbol arenas, resolver metadata, presentation, effect and provenance facts,
import identities, and diagnostics from the same run. `analyze_source` returns
this without emitting code. `compile_analyzed` applies warning policy,
qualifies the unit for the selected target, handles CLI entry programs, and
dispatches to output generation. `compile` joins those two operations. See
[HIR](/compiler/hir.html) for the boundary contract.

### 4. Select an output family

- **Source output:**
  [HIR dispatch](https://github.com/faberlang/faber/blob/main/crates/radix-module/src/codegen/mod.rs)
  reads `CodegenAnalysis`, runs shared rejection gates, and invokes a
  feature-enabled leaf. C emits one translation unit per module; the Faber
  re-emitter also uses the presentation sidecar and output locale.
- **HIR artifact:**
  [driver artifact assembly](https://github.com/faberlang/faber/blob/main/crates/radix-module/src/hir/artifact.rs)
  bridges analyzed state to
  [the FHIR format](https://github.com/faberlang/faber/blob/main/crates/radix-hir-fhir/src/lib.rs).
  This is a codec and integrity boundary, not a source-emitter trait
  implementation.
- **Execution-shaped output:**
  [MIR lowering](https://github.com/faberlang/faber/blob/main/crates/radix-mir-lower/src/lower.rs)
  consumes `AnalyzedModuleApplicationView` and returns `LoweredMirUnit`, whose
  `ValidatedMir` token carries the program and validation context. The
  [MIR chapter](/compiler/mir.html) follows this into Cranelift, FMIR, and the
  opt-in interpreter.

`Target` in [radix-target](https://github.com/faberlang/faber/blob/main/crates/radix-target/src/lib.rs)
owns identity, canonical spellings, and feature availability. The
[service capability table](https://github.com/faberlang/faber/blob/main/crates/radix-module/src/services/targets.rs)
separately describes check/build/run/package support. An enum variant can exist
while its backend feature is absent. Use `faber targets` for the current
binary's reported surface; do not infer it from the workspace member list.

### 5. Write, build, or execute at the product boundary

[Emit commands](https://github.com/faberlang/faber/blob/main/crates/faber/src/commands/emit.rs)
resolve product locale policy, request compiler output, report diagnostics, and
hand the artifact to
[postprocessing](https://github.com/faberlang/faber/blob/main/crates/faber/src/postprocess.rs).
Compiler leaf emitters do not run target toolchains.

Execution is not synonymous with source emission. In
[the run command](https://github.com/faberlang/faber/blob/main/crates/faber/src/commands/run.rs),
an unqualified `faber run` executes on the **Cranelift JIT (`clif-jit`)** by
default (with kernels dispatched to the device session selected by `--device`,
`--threads`, and `--partitions`). **There is no silent fallback to the MIR
interpreter:** any host JIT compile decline or interpreter-only route fails
closed with `E0051` (exit code 69) before any program code runs, and an
execution failure is never retried.

To run on the MIR interpreter, pass `--device interpreter` explicitly — and
note that `radix-mir-interpreter` is opt-in, compiled only in source builds
with `--features interpreter` (excluded from both `default` and
`full-targets`). There is no `--target runner` flag.

## A concrete program to follow

The C fixture
[c_edges.fab](https://github.com/faberlang/faber/blob/main/crates/radix-hir-c/tests/fixtures/run/c_edges.fab)
has English frontmatter (`+++ toml` / `+++ faber`), 64-bit integer boundary
arithmetic, UTF-8 string escaping, and C-keyword locals (`char`, `goto`,
`stdout`, `size_t`, `INT64_MAX`, `printf`):

1. The front end reads its `en` pack, interns names, and parses its `main`
   entry block into English AST nodes across Seam 2.
2. Semantic lowering builds `HirModule::entry` and HIR expressions. Analysis
   establishes types, constant folds, and store facts before backend dispatch.
3. On the C path, `Target::HirC` reaches `CCodegen` through
   [generate_c_from_analyzed](https://github.com/faberlang/faber/blob/main/crates/radix-module/src/codegen/mod.rs).
   The fixture's emitted shape is pinned by `c_edges_program_is_pinned` in
   [emit_test.rs](https://github.com/faberlang/faber/blob/main/crates/radix-hir-c/src/emit_test.rs).
   [c_edges.c](https://github.com/faberlang/faber/blob/main/crates/radix-hir-c/tests/fixtures/run/c_edges.c)
   shows the `l_` local prefix avoiding C keyword collisions (`l_char`,
   `l_goto`, `l_printf`), `INT64_MIN` and `INT64_C(...)` literals, UTF-8
   `FABER_TEXT_LITERAL` entries, and `#include "faber.h"`.
4. On the MIR/Cranelift path, HIR becomes `ValidatedMir`. Computation and
   output are explicit operations executed by `radix-mir-clif` against
   `runtime/clif` (or, in an `--features interpreter` build, by
   [radix-mir-interpreter](https://github.com/faberlang/faber/blob/main/crates/radix-mir-interpreter/src/lib.rs)
   through the shared
   [Host](https://github.com/faberlang/faber/blob/main/crates/radix-mir-values/src/host.rs)
   boundary in `radix-mir-values`).

Compiler inspection probes live under `faber debug`:

```bash
faber debug lex crates/radix-hir-c/tests/fixtures/run/c_edges.fab
faber debug parse crates/radix-hir-c/tests/fixtures/run/c_edges.fab
faber debug hir crates/radix-hir-c/tests/fixtures/run/c_edges.fab
faber debug mir crates/radix-hir-c/tests/fixtures/run/c_edges.fab
faber emit -t c crates/radix-hir-c/tests/fixtures/run/c_edges.fab
faber run crates/radix-hir-c/tests/fixtures/run/c_edges.fab
```

(`faber debug` also exposes `cli-ir`, `abi`, and `device-kernels`.)

**Inspection caveat:** `faber debug hir` uses
[the HIR inspection service](https://github.com/faberlang/faber/blob/main/crates/radix-module/src/services/inspect.rs):
collect/resolve prerequisites followed by HIR lowering, not the full typecheck
pipeline. Missing expression types in that dump are not evidence that emitted
code received untyped input. `faber debug mir` takes the full analyzed route.

## Packages add a graph, not another language front end

[Discovery](https://github.com/faberlang/faber/blob/main/crates/radix-program/src/discovery.rs),
[manifest loading](https://github.com/faberlang/faber/blob/main/crates/radix-program/src/manifest.rs),
and
[package analysis](https://github.com/faberlang/faber/blob/main/crates/radix-program/src/analyze.rs)
establish the source units and import graph in `AnalyzedProgram`.
`AnalysisSeams` supplies product-owned inputs such as library resolution.
[Artifact planning](https://github.com/faberlang/faber/blob/main/crates/radix-program/src/artifact_plan.rs)
decides how each output family maps a package graph to artifacts — including
multi-unit C packages via `plan_c_artifacts` and
[radix-program/src/c.rs](https://github.com/faberlang/faber/blob/main/crates/radix-program/src/c.rs).

For MIR packages,
[the package driver](https://github.com/faberlang/faber/blob/main/crates/radix-program/src/mir/driver.rs)
prepares analysis, links reachable definitions, lowers units, merges identities
and arenas, and validates the result before lending it to a consumer.
[Linking](https://github.com/faberlang/faber/blob/main/crates/radix-program/src/mir/link.rs)
and
[remapping](https://github.com/faberlang/faber/blob/main/crates/radix-program/src/mir/remap.rs)
are first stops for a failure that occurs only across module boundaries. FMIR
assembly/loading lives in
[image.rs](https://github.com/faberlang/faber/blob/main/crates/radix-program/src/mir/image.rs);
its wire contract is owned by `radix-mir-fmir`.

## Crate map

This table covers the core compiler, product, and runtime crates in Faber
1.32.0. Each link is an implementation entry point, not a claim that every
crate is compiled into every feature configuration.

| Crate or runtime package | Responsibility |
| --- | --- |
| [radix-lexer](https://github.com/faberlang/faber/blob/main/crates/radix-lexer/src/lib.rs) | Tokens, lexing, symbols/interner, reader keyword identities (Latin Zone). |
| [radix-syntax](https://github.com/faberlang/faber/blob/main/crates/radix-syntax/src/lib.rs) | Strongly-typed English AST nodes and traversal surface. |
| [radix-parser](https://github.com/faberlang/faber/blob/main/crates/radix-parser/src/lib.rs) | Recursive-descent parsing, syntax recovery, and Seam 2 translation. |
| [radix-diagnostics](https://github.com/faberlang/faber/blob/main/crates/radix-diagnostics/src/lib.rs) | Shared diagnostic transport, flat `[EWI]####` codes, arguments, and source spans. |
| [radix-types](https://github.com/faberlang/faber/blob/main/crates/radix-types/src/lib.rs) | Semantic type/index arenas and definition identity. |
| [radix-intrinsics](https://github.com/faberlang/faber/blob/main/crates/radix-intrinsics/src/lib.rs) | Compiler-owned receiver intrinsic catalog. |
| [radix-semantic](https://github.com/faberlang/faber/blob/main/crates/radix-semantic/src/lib.rs) | Resolution, HIR lowering, typechecking, analyses, locale and diagnostic catalogs. |
| [radix-hir](https://github.com/faberlang/faber/blob/main/crates/radix-hir/src/lib.rs) | HIR nodes, `HirPresentation` sidecar, visitors, and neutral HIR fact carriers. |
| `radix-air*` (`radix-air-nodes`, `radix-air`, `radix-air-bridge`, `radix-air-stablehlo`) | Differentiable array IR, reverse-mode AD (`@ radix backward`), and StableHLO emission. |
| [radix-mir](https://github.com/faberlang/faber/blob/main/crates/radix-mir/src/lib.rs) | MIR nodes, `ValidatedMir` validation, layout/control-flow helpers, dumps, and analysis. |
| [radix-mir-lower](https://github.com/faberlang/faber/blob/main/crates/radix-mir-lower/src/lib.rs) | Analyzed HIR to validated MIR and lowering metadata. |
| `radix-kir*` (`radix-kir`, `radix-kir-lower`, `radix-kir-msl`, `radix-kir-ptx`, `radix-kir-llvm`, `radix-kir-clif`) | Device kernel IR lowering and backend printers (Metal MSL, NVIDIA PTX, AMDGCN LLVM IR, CPU Cranelift). |
| [radix-target](https://github.com/faberlang/faber/blob/main/crates/radix-target/src/lib.rs) | Target identity and feature-gate vocabulary. |
| [radix-codegen-shared](https://github.com/faberlang/faber/blob/main/crates/radix-codegen-shared/src/lib.rs) | HIR emitter trait, text/naming utilities, shared rejection gates. |
| [radix-hir-c](https://github.com/faberlang/faber/blob/main/crates/radix-hir-c/src/lib.rs) | Fail-closed HIR-to-C source emitter. |
| [radix-hir-faber](https://github.com/faberlang/faber/blob/main/crates/radix-hir-faber/src/lib.rs) | Faber source re-emission for formatting and locale conversion. |
| [radix-hir-fhir](https://github.com/faberlang/faber/blob/main/crates/radix-hir-fhir/src/lib.rs) | Analyzed-HIR wire schemas, codecs, integrity checks. |
| [radix-mir-fmir](https://github.com/faberlang/faber/blob/main/crates/radix-mir-fmir/src/lib.rs) | Portable MIR image schemas, text/binary codecs, integrity checks. |
| [radix-mir-values](https://github.com/faberlang/faber/blob/main/crates/radix-mir-values/src/lib.rs) | Shared runtime values, `Host` seam, traps, display, and route dispatch. |
| [radix-mir-interpreter](https://github.com/faberlang/faber/blob/main/crates/radix-mir-interpreter/src/lib.rs) | Opt-in MIR step interpreter (`--features interpreter`, `--device interpreter`). |
| [radix-mir-clif](https://github.com/faberlang/faber/blob/main/crates/radix-mir-clif/src/lib.rs) | Cranelift native-object and default JIT emission (`clif`, `clif-jit`). |
| [faber-host-clif](https://github.com/faberlang/faber/blob/main/runtime/clif/src/lib.rs) (`runtime/clif`) | Host runtime and symbols used by Cranelift output. |
| [radix-runtime-contract](https://github.com/faberlang/faber/blob/main/crates/radix-runtime-contract/src/lib.rs) | Shared runtime display, traps, shape, and scalar contracts. |
| [radix-abi](https://github.com/faberlang/faber/blob/main/crates/radix-abi/src/lib.rs) | Compiler-owned host ABI symbol and wire-code tables. |
| [radix-module](https://github.com/faberlang/faber/blob/main/crates/radix-module/src/lib.rs) | Module driver, services, output dispatch, and leaf re-exports. |
| [radix-program](https://github.com/faberlang/faber/blob/main/crates/radix-program/src/lib.rs) | Package graph analysis, linking, C/Rust/Wasm/MIR builders, and artifact planning. |
| [radix](https://github.com/faberlang/faber/blob/main/crates/radix/src/lib.rs) | Library-only facade over module and program APIs; no binary. |
| [faber](https://github.com/faberlang/faber/blob/main/crates/faber/src/lib.rs) | Product library and CLI package: commands, package policy, tooling, execution. |
| [proba](https://github.com/faberlang/faber/blob/main/crates/proba/src/lib.rs) | Test inventory, selection, and case execution. |
| [faber-leaf](https://github.com/faberlang/faber/blob/main/crates/faber-leaf/src/lib.rs) | Native effects such as filesystem, console, process, clock, and network routes. |
| [handroll](https://github.com/faberlang/faber/blob/main/crates/handroll/src/lib.rs) | Std-only primitives, hashing, entropy, and arbitrary-precision integers. |
| [radix-hygiene](https://github.com/faberlang/faber/blob/main/crates/radix-hygiene/src/lib.rs) | Production-source budget scans, Seam 2 naming ratchets, and structural hygiene checks. |

Outside Cargo crates, [Norma](https://github.com/faberlang/faber/tree/main/lib/norma)
supplies embedded Faber standard library source,
[locale packs](https://github.com/faberlang/faber/tree/main/locale) supply
reader/message data, and
[the C runtime](https://github.com/faberlang/faber/blob/main/runtime/c/faber.h)
supplies header-only support for C output.

## Where to look when something goes wrong

Locate the earliest incorrect representation or missing fact; do not repair an
upstream type or identity failure by guessing in a backend.

| Symptom | First investigation |
| --- | --- |
| Wrong locale, keyword, or literal interpretation | Product locale policy, per-file source selection, lexer, then parser. Compare `faber debug lex` and `faber debug parse` inspections. |
| Incorrect diagnostic location | Source peeling/body offsets and driver line adjustment; then diagnostic conversion/rendering in [radix-module](https://github.com/faberlang/faber/tree/main/crates/radix-module/src/diagnostics). |
| Unresolved definition, wrong type, or invalid inferred shape | Semantic collect/resolve/lower/typecheck and the matching HIR/type arena. |
| Correct semantics but lost comments or changed authored form | `HirPresentation` in `radix-hir/src/presentation.rs`, [presentation witnesses](https://github.com/faberlang/faber/blob/main/crates/radix-module/src/hir/presentation_witness.rs), and `radix-hir-faber`. |
| Checks but cannot lower | MIR lowerer error issue/span, then validator category; distinguish unsupported lowering from malformed produced MIR. `faber check --lower` is the product probe. |
| `E0051` (exit 69) on `faber run` | Cranelift JIT declined the program or an interpreter-only route was requested without `--device interpreter`. Check JIT capability classification in `radix-mir-clif`; there is no silent fallback. |
| Correct MIR but wrong runtime result | Cranelift lowering (`radix-mir-clif`), `runtime/clif`, or (with `--features interpreter`) `radix-mir-interpreter` and `radix-mir-values::Host`; inspect `radix-runtime-contract` for traps/display. |
| Correct single unit but wrong package | Import contracts, package link/remap, merged type/symbol arenas, and metadata carriage. |
| Named target unavailable | Feature forwarding, `Target::is_available`, and [the product gate](https://github.com/faberlang/faber/blob/main/crates/faber/src/package/target_gate.rs), not emitter expression logic. |
| Wrong generated C | C expression/statement/type/naming modules and `runtime/c/faber.h`; compare the focused pinned/rejection fixture before host execution. |
| Correct emitted artifact but build/link failure | Product postprocessing/build orchestration, runtime dependencies, and the external toolchain; not parser recovery. |

**Limits of this manual:** it is a structural guide, not a measured target
coverage matrix. No cross-target equivalence, performance, platform
availability, or complete device execution support is established here. Treat
those as unverified unless the relevant focused tests and host-specific proofs
have run.
