+++
title = "Inside Radix"
section = "toolchain"
order = 4
sources = [
  "radix/Cargo.toml",
  "radix/crates/radix/Cargo.toml",
  "radix/crates/radix-cli/src/cli.rs",
  "radix/crates/radix-kir/src/lib.rs",
  "radix/crates/radix-mir-clif/src/lib.rs",
]
+++

## Radix compiler

Radix is the Faber compiler. It is a Rust workspace (`radix/`) containing the
compiler crates, the `faber` CLI product crate (`crates/faber`), the in-tree
runtimes (`runtime/`), the embedded Norma standard library (`lib/norma/`), and
the formal grammar (`grammar/`).

### Pipeline {#pipeline}

Radix lowers Faber source across a **four-IR spine**:

1. **HIR** (High-Level IR, `radix-hir`) — the typed, source-preserving
   semantic core. Reader locale integration, name resolution, typechecking,
   borrow-region analysis, and HIR-direct backends operate here.
2. **AIR** (Autograd / AI IR, `radix-air`, `radix-air-nodes`, `radix-air-bridge`)
   — a pure-functional value graph above MIR for reverse-mode automatic
   differentiation, fusion, and StableHLO emission (`radix-air-stablehlo`);
   transformed functions rejoin MIR.
3. **MIR** (Mid-Level IR, `radix-mir`, `radix-mir-lower`, `radix-mir-values`) —
   the execution-shaped control-flow graph IR. Validated into `ValidatedMir`
   before feeding Cranelift (`radix-mir-clif`), WebAssembly, WGSL, Racket
   S-expressions, or the optional MIR interpreter (`radix-mir-interpreter`).
4. **KIR** (Kernel IR, `radix-kir`, `radix-kir-lower`, `radix-kir-math`) — a
   structured, typed device kernel IR below MIR carrying thread/workgroup IDs,
   memory spaces, alignment facts, fold orders, matrix fragments, and staged
   launches, feeding every device printer (`radix-kir-clif`, `radix-kir-msl`,
   `radix-kir-ptx`, `radix-kir-llvm`).

### Target lanes {#target-lanes}

| Lane | IR | Output / Runtime | Status |
|---|---|---|---|
| Cranelift JIT / AOT | MIR | In-memory `clif-jit` (`run`, `test`, `shell`) and linked native executables (`build -t clif`, default) via `runtime/clif` | Default |
| Application languages | HIR | `rust`, `ts`, `go`, `c`, `python`, `swift`, `haskell`, `faber`, `fhir` | Active (`rust`, `ts`, `go`, `c` have package builds) |
| Device execution (KIR) | KIR | `cpu` (Cranelift), `metal` (MSL), `cuda` (direct PTX, no LLVM/clang), `amd` (AMDGCN/HIP) via `radix-device-*` | Active |
| WebAssembly | MIR | `.wat` + package-aware module set and link manifest | Supported-with-limitations |
| WGSL | MIR | Compute / graphics WGSL source + reflection JSON (`naga` validation) | Supported-with-limitations |
| StableHLO | AIR | StableHLO MLIR text | Emit-only |
| Racket S-expression | MIR | Bounded Racket validation target (`sexp`) | Validation |
| MIR interpreter | MIR | Sequential reference oracle (`radix-mir-interpreter`, `--features interpreter`) | Source builds only |

### Architecture {#architecture}

Radix embeds **Cranelift** directly for zero-dependency host execution
(`clif-jit`), default ahead-of-time native executables (`clif`), and multicore
CPU device kernels (`radix-kir-clif`), and emits **PTX directly** from KIR for
NVIDIA GPUs (`radix-kir-ptx`) with no LLVM or `clang` dependency. For
language-shaped targets and external ecosystems (`rust`, `ts`, `go`, `c`,
`python`, `swift`, `haskell`, `wasm-text`, `wgsl-text`, `metal-text`,
`stablehlo`), Radix emits clean, human-readable artifacts and hands final
compilation to the target's own toolchain.

### Diagnostics {#diagnostics}

Radix uses flat, locale-independent catalog codes of the form **`[EWI]nnnn`**:

- `E0001`–`E18xx` — error diagnostics across lexing, parsing, resolution,
  typechecking, borrow/device gates, and execution (for example, `E0051` for
  refused execution / missing interpreter, `E0087`–`E0088` for invalid
  frontmatter locales, `E0676`/`E0680` for kernel type rules, `E0735` for
  unbuilt borrow-region facts, `E1667` for AIR lane target requirements)
- `W00xx` — warning diagnostics (for example, `W0059` retired import binding
  form, `W0064` deprecated bare I/O statement)
- `I0001`–`I0010` — advisory info diagnostics (device serialization/placement
  reports `I0001`–`I0007`, deprecation advisories `I0008`–`I0010`)

Every registered code can be inspected with `faber explain <code>` or listed
with `faber explain --codes`.

## Radix compiler architecture

**Repository:** `faberlang/radix`
**Compiler package:** `radix` 0.84.0 / `faber` 1.32.0

This section describes the Radix compiler as it exists in the live source tree,
separating:

1. the stable compiler contracts that downstream phases consume;
2. the current implementation of those contracts; and
3. target surfaces that deliberately stop at emitted text or validation rather
   than claiming a complete product runtime.

### Executive model

Radix is a typed, source-preserving compiler with one shared frontend and a
four-IR spine (**HIR → AIR / MIR → KIR**):

- **HIR-direct / application lane:** preserve source-level structure and emit
  language-shaped output (`rust`, `faber`, `ts`, `go`, `c`, `python`, `swift`,
  `haskell`, `fhir`). No target is the semantic center — HIR is.
- **AIR detour:** a pure-functional value graph above MIR for explicit
  `@ faber lane "air"` functions, performing reverse-mode automatic
  differentiation and fusion before rejoining MIR (or emitting `stablehlo`).
- **MIR-backed / systems lane:** lower the analyzed unit to a validated
  control-flow graph (`ValidatedMir`) feeding Cranelift (`clif` / `clif-jit`),
  WebAssembly, WGSL, Racket S-expressions, and the opt-in MIR interpreter.
- **KIR / device lane:** lower device kernels from MIR into structured Kernel
  IR (`radix-kir`) and print to CPU Cranelift lanes, Metal MSL, direct NVIDIA
  PTX, or AMD AMDGCN/HIP.

```mermaid
flowchart LR
    Source["Faber source + frontmatter"] --> Frontend["Lex → parse → AST"]
    Frontend --> Semantic["Collect → resolve → HIR lower → typecheck → analysis"]
    Semantic --> Snapshot["AnalyzedModule\nHIR + TypeTable + DefIds + side tables"]

    Snapshot --> HIR["HIR-direct route"]
    HIR --> Rust["Rust / TS / Go / C\npackage targets"]
    HIR --> OtherHIR["Faber / Python / Swift / Haskell / FHIR"]

    Snapshot --> MIRLower["HIR → MIR lowering"]
    MIRLower --> Validated["ValidatedMir\nproof-carrying MIR"]
    Validated --> Clif["Cranelift\nclif-jit + clif AOT"]
    Validated --> Interp["MIR interpreter\nopt-in feature"]
    Validated --> Wasm["Wasm / WAT"]
    Validated --> WGSL["WGSL compute or graphics text"]
    Validated --> Sexp["Racket S-expression text"]

    Validated --> KIRLower["MIR → KIR lowering"]
    KIRLower --> KIR["KIR Program\nvalidated device IR"]
    KIR --> KCPU["CPU device\nradix-kir-clif"]
    KIR --> KMetal["Metal MSL\nradix-kir-msl"]
    KIR --> KPTX["CUDA direct PTX\nradix-kir-ptx"]
    KIR --> KAMD["AMD HIP\nradix-kir-llvm"]

    Snapshot -. "@ faber lane air" .-> AIR["Typed HIR → AIR\nreverse AD / fusion"]
    AIR --> StableHLO["StableHLO MLIR"]
    AIR --> AIRMIR["AIR → MIR replacement + companions"]
    AIRMIR --> Validated
```

Every route begins from one coherent semantic snapshot (`AnalyzedModule`).
Backends consume upstream facts; they must never re-resolve names, infer
missing types, or silently substitute an unsupported target representation.

### Repository and ownership

The `radix` workspace holds the compiler crates, the `faber` CLI crate
(`crates/faber`), in-tree runtimes (`runtime/`), Norma (`lib/norma/`), and the
grammar (`grammar/`).

```mermaid
flowchart TB
    Radix["radix\ncompiler workspace"]
    Faber["faber\npackage & execution CLI"]
    ClifRT["runtime/clif\nCranelift host runtime"]
    RustRT["runtime/rust\nfaber-runtime carriers"]
    HostRT["runtime/c, go, swift, ts, wasm\ntarget runtimes"]
    Norma["lib/norma\nembedded stdlib source"]
    Workloads["proof & demos\nreal-world workloads"]

    Faber --> Radix
    Faber --> ClifRT
    Faber --> RustRT
    Faber --> HostRT
    Faber --> Norma
    Radix --> ClifRT
    Workloads --> Faber
```

The package boundary is deliberate:

- `radix` compiles a single source unit and exposes developer phase-inspection
  commands (`radix` binary in `crates/radix-cli`). It does not own package
  discovery, import-graph assembly, or standard-library binding.
- `faber` (`crates/faber`) assembles packages, resolves manifests and
  `--library-home` / embedded `norma:*`, drives `clif-jit` and device sessions,
  and owns `init`, `check`, `build`, `run`, `shell`/`fsh`, `test`, `format`,
  `convert`, `doc`, `explain`, `skill`, `cost`, `migrate`, `corpus`, `perf`,
  and update workflows.
- `runtime/clif` is the native host runtime linked into `clif` builds and
  registered in-process for `clif-jit`.
- `runtime/rust` (`faber-runtime`, crate name `faber`) serves generated Rust
  packages; `runtime/c`, `runtime/go`, `runtime/swift`, `runtime/typescript`,
  and `runtime/wasm` serve their respective targets.
- `radix-abi` owns the compiler-emitted host ABI contract (`radix abi` /
  `faber debug abi`).

Useful entry points:

- `crates/radix/src/lib.rs` — public compiler façade
- `crates/radix-module/src/driver/mod.rs` — phase ordering and target dispatch
- `crates/radix-program/src/` — whole-program package compilation
- `crates/radix-cli/src/lib.rs` — developer `radix` binary
- `crates/faber/src/` — the `faber` product CLI
- `runtime/clif/` and `runtime/rust/` — core host runtimes
- `lib/norma/src/` — embedded standard library source

### Crate topology

The workspace is split into focused leaf crates. `radix` is a thin façade over
`radix-module` (single-unit driver, target dispatch, HIR→AIR lowering) and
`radix-program` (package compilation); the `radix` binary lives in `radix-cli`.

```mermaid
flowchart TB
    Facade["radix\nthin façade"]
    Module["radix-module\ndriver, dispatch, HIR→AIR"]
    Program["radix-program\npackage compilation"]
    CLI["radix-cli\nradix binary"]

    Front["radix-lexer / syntax / parser / types / hir"]
    Semantic["radix-semantic\nanalysis, AST→HIR"]
    AIR["radix-air / air-nodes / air-bridge / air-oracle / air-stablehlo"]
    MIR["radix-mir / mir-lower / mir-values / mir-coverage"]
    KIR["radix-kir / kir-lower / kir-math / kir-oracle"]
    Shared["radix-codegen-shared / radix-clif-shared / radix-target / radix-diagnostics"]

    HIRBackends["radix-hir-rust / faber / ts / go / c / swift / python / haskell / fhir"]
    MIRBackends["radix-mir-clif / wasm / wgsl / sexp / interpreter"]
    KIRPrinters["radix-kir-clif / msl / ptx / llvm"]
    Devices["radix-device-core / cpu / metal / cuda / amd / cluster"]
    ABI["radix-abi + radix-runtime-contract"]

    CLI --> Facade
    Facade --> Module
    Facade --> Program
    Program --> Module
    Module --> Semantic
    Module --> Front
    Module --> AIR
    Module --> MIR
    Module --> KIR
    Module --> Shared
    Semantic --> Front
    AIR --> Front
    AIR --> MIR
    MIR --> ABI
    KIR --> Front
    HIRBackends --> Front
    MIRBackends --> MIR
    KIRPrinters --> KIR
    Devices --> KIRPrinters
```

Ownership across workspace crates:

| Concern | Owner crates | Boundary |
|---|---|---|
| Tokens, spans, interning, reader spelling | `radix-lexer` | raw source to tokens |
| Source-shaped AST and `KernelTier` | `radix-syntax` | tokens to untyped syntax |
| Predictive parser and recovery | `radix-parser` | tokens to `Program` |
| Semantic types, indices, widths, `DefId` | `radix-types` | type facts independent of HIR/codegen |
| Target metadata and capability descriptors | `radix-target` | target vocabulary and capability flags |
| Diagnostics and editions (`balbus`, `hyginus`) | `radix-diagnostics` | flat `[EWI]nnnn` catalog and edition rules |
| HIR nodes and visitors | `radix-hir` | source-shaped semantic IR |
| Collection, resolution, AST→HIR, typecheck, analyses | `radix-semantic` | resolver, borrow-region, and semantic passes |
| Driver, target dispatch, HIR→AIR lowering | `radix-module` | analyzed module to target output |
| Whole-program package compilation | `radix-program` | manifest, import graph, multi-unit lowering |
| AIR model, AD, fusion, oracle, StableHLO | `radix-air`, `radix-air-nodes`, `radix-air-bridge`, `radix-air-oracle`, `radix-air-stablehlo` | pure value graph and transforms |
| MIR nodes, validation, values, lowering | `radix-mir`, `radix-mir-lower`, `radix-mir-values`, `radix-mir-coverage` | execution-shaped CFG IR and proof wrapper |
| Cranelift host & shared lane ABI | `radix-mir-clif`, `radix-clif-shared`, `runtime/clif` | `clif` AOT objects and `clif-jit` in-memory execution |
| MIR interpreter (opt-in `--features interpreter`) | `radix-mir-interpreter` | sequential MIR reference oracle |
| KIR model, lowering, math, oracle | `radix-kir`, `radix-kir-lower`, `radix-kir-math`, `radix-kir-oracle` | structured device kernel IR |
| KIR device printers | `radix-kir-clif`, `radix-kir-msl`, `radix-kir-ptx`, `radix-kir-llvm` | KIR to CPU Cranelift, Metal MSL, direct PTX, AMDGCN |
| Device session runtimes & cluster | `radix-device-core`, `radix-device-cpu`, `radix-device-metal`, `radix-device-cuda`, `radix-device-amd`, `radix-device-cluster` | physical device execution and worker orchestration |
| HIR-language emitters | `radix-hir-rust`, `radix-hir-faber`, `radix-hir-ts`, `radix-hir-go`, `radix-hir-c`, `radix-hir-swift`, `radix-hir-python`, `radix-hir-haskell`, `radix-hir-fhir` | typed HIR to source/envelope artifacts |
| Other MIR emitters | `radix-mir-wasm`, `radix-mir-wgsl`, `radix-mir-sexp` | validated MIR to target text |
| Host ABI and runtime contracts | `radix-abi`, `radix-runtime-contract` | shared ABI and trap tables |

### The frontend

#### Source loading and frontmatter

The driver peels raw source and frontmatter. A file frontmatter `locale` key
selects a reader pack; otherwise the package manifest `[locale]` or the product
default **`en`** (English) is used. The selected pack threads through lexing
and semantic type spelling so locale surfaces remain strictly sealed against
each other (no silent English fallback for an invalid frontmatter locale).

#### Lexer

The lexer (`crates/radix-lexer/src/lib.rs`) is a single-pass, error-resilient
boundary from UTF-8 source to tokens. It owns byte-offset spans, literal
representations, symbol interning, reader-pack keyword lookup, Unicode
identifier normalization, and structured lexical diagnostics. A lexical error
stops AST construction rather than feeding a poisoned token stream downstream.

#### Parser and AST

The parser (`crates/radix-parser/src/lib.rs`, `crates/radix-syntax/src/`) is
handwritten predictive recursive descent with recovery at statement and block
boundaries. It allocates parse-order node IDs and records syntax without making
semantic decisions (name resolution, type validity, and target capability checks
all belong downstream).

```mermaid
sequenceDiagram
    participant D as Driver
    participant L as Lexer
    participant P as Parser
    participant A as AST Program
    participant S as Semantic pipeline

    D->>L: raw source body + reader pack
    L-->>D: tokens, interner, lexical diagnostics
    D->>P: successful token stream
    P-->>D: Program, parse diagnostics, interner
    D->>S: Program + interner + package interfaces
    Note over L,P: Lexer errors stop AST construction — parser errors are recovered and accumulated.
```

### Semantic analysis and the analyzed snapshot

Semantic analysis creates one `TypeTable`, one `Resolver`, and one identity
space for the source unit:

1. register builtins and reader-pack type spellings;
2. collect declarations and seed the resolver and type table;
3. predeclare `@ faber backward` companions so calls resolve;
4. install imported typed interfaces and namespace exports;
5. validate kernel namespaces and import paths;
6. resolve names and `DefId`s;
7. collect `@ faber lane` and `@ faber backward` metadata;
8. collect annotation contracts and applications;
9. stop on fatal collection, resolution, annotation, or import errors;
10. lower the resolved AST to HIR;
11. attach typed companion signatures before typechecking;
12. typecheck HIR and populate expression/local `TypeId`s;
13. enforce AIR purity for AIR-lane functions;
14. run target-neutral ownership and total borrow-region analysis (failing
    closed with `E0735` on unbuilt constructs);
15. run definite assignment, exhaustiveness, return-path, and live cursor
    escape analyses; and
16. run visibility checks and lints.

```mermaid
flowchart TD
    Collect["Collect declarations\nseed Resolver + TypeTable"] --> Predeclare["Predeclare backward companions"]
    Predeclare --> Imports["Install imports, interfaces, contracts"]
    Imports --> Resolve["Resolve names and DefIds"]
    Resolve --> Lanes["Collect lane metadata"]
    Lanes --> LowerHIR["AST → HIR"]
    LowerHIR --> CompanionSig["Attach typed companion signatures"]
    CompanionSig --> Typecheck["Typecheck HIR\npopulate TypeIds"]
    Typecheck --> Purity["AIR purity gate"]
    Purity --> Modes["Borrow-region & ownership analysis"]
    Modes --> DefAssign["Definite assignment"]
    DefAssign --> Exhaustive["Exhaustiveness"]
    Exhaustive --> Returns["Return-path analysis"]
    Returns --> Cursor["Cursor escape analysis"]
    Cursor --> Lint["Visibility + lint"]
    Lint --> Snapshot["AnalyzedModule"]

    Collect -. "fatal" .-> Stop["Return diagnostics; no HIR"]
    Resolve -. "fatal" .-> Stop
    LowerHIR -. "fatal" .-> Stop
```

#### Semantic type identity

`radix-types` owns the type model independently of HIR, parser, and codegen.
A `TypeId` is meaningful only with its owning `TypeTable`. `T ∪ none`
normalizes to an option type, indexed shapes carry semantic index expressions,
and MIR wraps `TypeId` in `MirType` with optional physical layout handles so
semantic identity and physical carrier remain orthogonal.

#### HIR lowering and `AnalyzedModule`

AST→HIR lowering (`crates/radix-semantic/src/lower/`) preserves source spans
and resolved `DefId`s while keeping control forms expression-shaped so
language-shaped backends can emit idiomatic output. The driver seals the
semantic result in `AnalyzedModule` (HIR, `TypeTable`, resolver, import
provenance, effect/capture facts, lane metadata, CLI metadata, graphics facts,
and pre-codegen diagnostics).

### Lanes and route selection

#### HIR-direct route

```text
AnalyzedModule → reject HIR recovery nodes → target HIR emitter → source / envelope artifact
```

Dispatches to `radix-hir-rust`, `radix-hir-faber`, `radix-hir-ts`,
`radix-hir-go`, `radix-hir-c`, `radix-hir-swift`, `radix-hir-python`,
`radix-hir-haskell`, and `radix-hir-fhir`. Each emitter owns its target naming,
carrier, failable-call, and runtime mapping policy.

#### MIR-backed route

```text
AnalyzedModule → HIR→MIR lowering → MIR validation → ValidatedMir → target emit / Cranelift / KIR
```

MIR lowering (`crates/radix-mir-lower`) builds whole-unit function tables,
struct/enum metadata, closure environments, monomorphization facts, and
explicit CFG blocks ending in one terminator (`Return`, `ErrorReturn`,
`TryCall`, `Goto`, `Branch`, `Switch`, `Unreachable`). `radix-mir` validates
all IDs, types, projections, and intrinsics into an immutable `ValidatedMir`
proof token.

#### AIR detour

AIR (`radix-air-nodes`, `radix-air`, `radix-air-bridge`) is a pure-functional
value graph of ordered immutable bindings. For `@ faber lane "air"` functions:

```mermaid
flowchart TD
    HIRTyped["Typed HIR + TypeTable"] --> Purity["AIR purity policy"]
    Purity --> AirLower["HIR → AIR\nonly AIR-lane functions"]
    AirLower --> AirValidate["AIR structural validation\nordering + single assignment"]
    AirValidate --> Stable["Optional -t stablehlo\nradix-air-stablehlo"]
    AirValidate --> Backward{"@ faber backward?"}
    Backward -- "no" --> RegularMIR["Ordinary HIR → MIR path\nAIR purity still enforced"]
    Backward -- "yes" --> CallGraph["Build reachable AIR call graph"]
    CallGraph --> Toposort["Leaf-first topological order"]
    Toposort --> AD["Reverse-mode companions"]
    AD --> Fusion["Optional fusion table"]
    Fusion --> AirMIR["AIR → MIR\nmaterialize AIR values as MIR locals"]
    RegularMIR --> Validate["MIR validation"]
    AirMIR --> Replace["Replace AIR-lane primal MIR\nadd generated companions"]
    Replace --> Revalidate["Rebuild ValidatedMir"]
    Revalidate --> Backend["Shared MIR backend family"]
    Validate --> Backend
```

Call-graph AD builds a leaf-first topological order over reachable AIR callees,
rejects recursive cycles (strongly connected components), generates reverse-mode
companions (`callee_primal_parameters, residual, upstream → gradient_tuple`),
optionally applies AIR fusion, and revalidates the complete MIR program.

```mermaid
sequenceDiagram
    participant Driver
    participant Graph as AIR call graph
    participant AD as Reverse AD
    participant Proof as AIR/MIR proof gates
    participant MIR as MIR program

    Driver->>Graph: AIR program + annotated primal DefIds
    Graph->>Graph: reachability + Kahn topological sort
    Graph-->>Driver: leaves-first order or SCC cycle error
    loop each reachable function, leaves first
        Driver->>AD: function + known callee companions
        AD-->>Driver: generated companion + relation
    end
    Driver->>Proof: AIR-to-MIR validation
    Proof->>Proof: result contract + gradient eligibility + admission
    Proof-->>Driver: accepted companion MIR
    Driver->>MIR: replace primal AIR-lane bodies
    Driver->>MIR: append annotated and unannotated companions
    Driver->>MIR: validate complete program again
```

### MIR as the convergence layer

```mermaid
flowchart LR
    HIR["HIR\nsource-shaped, expression-oriented"] --> Lower["MirLowerer\nwhole-program lowering"]
    AIR["AIR\nimmutable value graph"] --> AirBridge["AIR-to-MIR bridge"]
    AirBridge --> Lowered["MIR functions"]
    Lower --> Lowered
    Lowered --> Validate["ValidatedMir"]

    Validate --> Clif["radix-mir-clif\nclif AOT + clif-jit"]
    Validate --> Wasm["radix-mir-wasm / wgsl / sexp"]
    Validate --> Interp["radix-mir-interpreter\nopt-in feature"]
    Validate --> KIR["radix-kir-lower → KIR"]
```

#### Cranelift host backend (`radix-mir-clif`) and MIR interpreter (`radix-mir-interpreter`)

- **`radix-mir-clif`** consumes `ValidatedMir` and emits either a relocatable
  host object (`emit_object`, linked against `runtime/clif` by `faber build`)
  or finalized executable memory (`emit_jit`, invoked directly by `faber run`,
  `faber test`, and `faber shell` / `fsh`). Capability checks run up front and
  refuse unsupported constructs fail-closed (`E0051`).
- **`radix-mir-interpreter`** (with shared value carriers in
  `radix-mir-values`) executes `ValidatedMir` sequentially as the reference
  oracle. It is compiled only when Cargo feature `interpreter` is enabled and
  is omitted from official release binaries.

### KIR and device execution architecture

KIR (`crates/radix-kir`) decouples kernel lowering from device printers and
runtimes: `radix-kir` has **no dependency on `radix-mir`**, and `radix-mir`
never depends on KIR. `radix-kir-lower` translates device MIR and recipes into
a validated KIR `Program` (ordered launch stages over shared scratch, typed
buffer/extent/scalar/range parameters, structured statements, pure expressions,
safety tier, and `Bounded` vs `Deterministic` policy).

```mermaid
flowchart TD
    HIR["Typed HIR + kernel declarations"] --> MIR["HIR → MIR → ValidatedMir"]
    MIR --> KIRLower["radix-kir-lower\nrecipes + lane kernels"]
    KIRLower --> KIR["radix-kir\nvalidated Program + ExtentMap"]
    KIR --> KClif["radix-kir-clif\nCranelift CPU lanes"]
    KIR --> KMSL["radix-kir-msl\nMetal Shading Language"]
    KIR --> KPTX["radix-kir-ptx\ndirect NVIDIA PTX (no LLVM)"]
    KIR --> KLLVM["radix-kir-llvm\nAMDGCN IR (HIP)"]
    KClif --> DCPU["radix-device-cpu"]
    KMSL --> DMetal["radix-device-metal"]
    KPTX --> DCUDA["radix-device-cuda"]
    KLLVM --> DAMD["radix-device-amd"]
```

- **`radix-device-core`** defines the platform-neutral `DeviceRuntime`,
  `DeviceRegistry`, coordinator identity, discovery, and partition vocabulary.
- **`radix-device-cpu`** runs Cranelift lane code from `radix-kir-clif` on a
  shared worker pool (`--threads`, `--partitions`).
- **`radix-device-metal`** compiles MSL from `radix-kir-msl` and launches
  in-process on Apple GPUs.
- **`radix-device-cuda`** dynamically loads `libcuda` and passes direct PTX
  from `radix-kir-ptx` straight to `cuModuleLoadData` — no LLVM or `clang`
  required.
- **`radix-device-amd`** dynamically loads `libamdhip64` and launches gfx942
  code objects compiled from `radix-kir-llvm`.
- **`radix-device-cluster`** coordinates multi-worker execution (`faber worker`
  and `faber run --cluster`).

Separately, **WGSL** (`radix-mir-wgsl`) consumes validated MIR plus
`GraphicsSourceFacts` (for `@ vertex` / `@ fragment` / [Triga](/libraries/triga.html)
pipelines) to emit compute or graphics WGSL text and JSON reflection for
external WebGPU hosts.

### Current target matrix

| Target | Route | `radix` surface | `faber` package/run surface | Current contract |
|---|---|---|---|---|
| `clif` | MIR (Cranelift) | check/emit | default `faber build`; `clif-jit` default `run`/`test`/`shell` | Native host object linked with `runtime/clif`, or in-memory JIT. |
| `rust` | HIR-direct | check/emit | check/build/package | Full Cargo project build using `faber-runtime`. |
| `ts` | HIR-direct | check/emit | check/build/run/package | Self-contained Node/TypeScript project (`tsc` + `node`). |
| `go` | HIR-direct | check/emit | check/build/run/package | Self-contained Go module (`go`); borrow modes erased. |
| `c` | HIR-direct | check/emit | check/build/run/package | Readable C11 translation units compiled with host C compiler. |
| `python` | HIR-direct | check/emit | check/build/run | Self-contained Python emission and run. |
| `swift` | HIR-direct | check/emit | check/build/run | Swift source emission and run. |
| `haskell` | HIR-direct | check/emit | check/build | Haskell source emission (subset). |
| `faber` | HIR-direct | check/emit | `format`, `convert` | Canonical Faber HIR re-emission. |
| `fhir` | HIR-direct | hidden | build/package | Portable HIR package envelope. |
| `wasm` / `wasm-text` | MIR-backed | check/emit | build/package | WAT and package module set + link manifest (external host). |
| `metal-text` | MIR / KIR | check/emit | device run via `faber run --device metal` | Metal Shading Language compute source + Apple GPU execution. |
| `ptx-text` | KIR | emit only | device run via `faber run --device cuda` | Direct NVIDIA PTX emission + CUDA Driver API execution. |
| `wgsl-text` | MIR-backed | check/emit | check/build | Device-safe WGSL compute/graphics text + reflection JSON. |
| `stablehlo` | AIR-backed | check/emit | check/emit | Pure-functional StableHLO MLIR text. |
| `sexp` | MIR-backed | check/emit | check/build | Bounded Racket validation target. |
| `hir` / `mir` / `kir` | IR documents | `emit` / `debug` | emit only | Canonical S-expression IR inspection surfaces. |

Default-off novelty/experimental targets (`pascal`, `cobol`, `fortran`,
`basic`, `evm`) are excluded from default release builds (`available=no` in
`faber targets`).

### Runtime, ABI, and host boundaries

```mermaid
flowchart LR
    Source["Faber source"] --> Radix["Radix analysis + lowering"]
    Radix --> ClifObj["Cranelift JIT / object"]
    Radix --> LangSrc["Rust / TS / Go / C / Python / Swift source"]
    Radix --> KIRDev["KIR device programs"]
    Radix --> ExtText["Wasm / WGSL / StableHLO text"]

    ClifObj --> ClifRT["runtime/clif"]
    LangSrc --> TargetRT["runtime/{rust,ts,go,c,swift} + target toolchain"]
    KIRDev --> DeviceRT["radix-device-{cpu,metal,cuda,amd,cluster}"]
    ExtText --> ExternalHost["external verifier / browser / XLA host"]
    ExternalHost --> ABI["radix-abi contract"]
```

- **Compiler (`radix-*`):** semantic correctness, HIR/AIR/MIR/KIR lowering,
  capability gates, emitted source/IR, and flat `[EWI]nnnn` diagnostics.
- **`runtime/clif`:** native runtime backing `clif` and `clif-jit`.
- **`runtime/{rust,c,go,swift,typescript,wasm}`:** per-target carrier and I/O
  runtimes.
- **`radix-device-*`:** in-process CPU and GPU session execution.
- **`radix-abi` & `radix-runtime-contract`:** compiler-owned ABI fingerprint
  and shared runtime trap contract.

### Diagnostics and invariants

Radix fails closed at every phase boundary:

1. lexical errors stop AST construction;
2. parser recovery nodes never reach codegen as valid expressions;
3. collection, resolution, and lowering errors prevent downstream phases from
   guessing identities;
4. missing HIR type facts are upstream errors, never backend inference prompts;
5. total borrow-region analysis refuses unbuilt constructs (`E0735`);
6. `ValidatedMir` must succeed before any MIR consumer runs;
7. Cranelift refuses unsupported shapes (`E0051`) instead of silently falling
   back to an interpreter;
8. KIR validates device types, alignment, determinism, and safety tiers before
   printing; and
9. explicit GPU device requests fail closed rather than falling back to CPU.

### Developer inspection surfaces

The developer `radix` binary (`crates/radix-cli/src/cli.rs`) exposes exactly
**9 subcommands** for single-file phase inspection:

| Command | What it exposes |
|---|---|
| `radix lex <file>` | Lexed token stream as JSON |
| `radix parse <file>` | Parsed AST as JSON |
| `radix hir <file>` | AST→HIR inspection as JSON (or `--load <FILE>` from a `+++ sexp hir` document) |
| `radix mir <file>` | Checked HIR→MIR deterministic text dump |
| `radix cli-ir <file>` | Normalized CLI IR as JSON |
| `radix check <file>` | Single-file semantic diagnostics |
| `radix emit -t <target> <file>` | Target emission (including `--reflection` for GPU reflection JSON) |
| `radix targets` | Discoverable target rows and capability notes |
| `radix abi` | Compiler-emitted host ABI contract (`--format json\|rust`) |

Package workflows and execution belong to `faber`:

```bash
faber check <package>
faber build <package>               # default: clif native executable
faber run <package>                 # default: clif-jit in-memory native execution
faber test <package>                # clif-jit per-process test runner
faber shell -c 'let int n ← 1 + 2'  # or `fsh`
faber targets
```

For implementation archaeology, start at the driver and walk outward:

1. `crates/radix-module/src/driver/mod.rs`
2. `crates/radix-semantic/src/lib.rs` and `crates/radix-semantic/src/lower/mod.rs`
3. `crates/radix-mir-lower/src/lower.rs` and `crates/radix-mir/src/validate.rs`
4. `crates/radix-mir-clif/src/lib.rs`
5. `crates/radix-module/src/air/lower.rs` and `crates/radix-air/`
6. `crates/radix-kir/src/lib.rs` and `crates/radix-kir-lower/`
7. target leaf crates under `crates/radix-hir-*`, `crates/radix-mir-*`,
   `crates/radix-kir-*`, and `crates/radix-device-*`.

### Terminology

| Term | Meaning in this architecture |
|---|---|
| AST / `Program` | Parsed source-shaped syntax tree (`radix-syntax`). |
| HIR | Typed, source-preserving semantic IR with resolved `DefId`s (`radix-hir`). |
| `TypeTable` / `TypeId` | Shared semantic type arena valid within one analysis (`radix-types`). |
| `AnalyzedModule` | Coherent driver snapshot containing HIR, types, resolver, side tables, and diagnostics. |
| AIR | Pure-functional immutable value graph for reverse AD, fusion, and StableHLO (`radix-air`). |
| MIR | Execution-shaped CFG IR with explicit places, calls, layouts, and error edges (`radix-mir`). |
| `ValidatedMir` | Immutable proof wrapper produced by MIR validation. |
| KIR | Structured, typed device kernel IR below MIR feeding CPU/Metal/CUDA/AMD printers (`radix-kir`). |
| `clif` / `clif-jit` | Cranelift AOT native build target (`clif`) and default in-memory JIT (`clif-jit`). |
| HIR-direct | Target route emitting directly from typed HIR. |
| MIR-backed | Target route consuming `ValidatedMir`. |
| AIR detour | HIR→AIR transform route rejoining MIR (or emitting `stablehlo`). |
| Reflection | Structured JSON ABI metadata emitted alongside GPU shader source. |
