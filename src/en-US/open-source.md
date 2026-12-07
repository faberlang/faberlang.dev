+++
title = "Open source"
section = "open-source"
order = 6
sources = [
  "github.com/faberlang",
]
+++

Faber's source is open. The compiler front end, Cranelift and C code generators,
kernel IR crates, standard library (Norma), grammar, thirteen locale packs, and
corpus live in [faberlang/faber](https://github.com/faberlang/faber) under
`MIT OR Apache-2.0`. The repository builds a working `faber` that checks,
formats, compiles, tests, and runs programs.

**Faber is experimental through version 1.** The language changes constantly,
and breaking changes ship in minor releases. Pin an exact version and read the
release notes before you upgrade.

## What is open {#what-is-open}

| Component | What it is |
|---|---|
| **Compiler front end and middle** | Lexer, parser, semantic analysis, typed intermediate representations (HIR and MIR), and the static checks that run on them |
| **Cranelift (`clif` / `clif-jit`) and C (`radix-hir-c`) codegens** | Native objects and in-memory JIT execution through Cranelift, plus readable C from checked HIR — both open source and active by default |
| **Kernel IR (`radix-kir`, `radix-kir-math`, `radix-kir-lower`)** | Device-neutral kernel intermediate representation, math intrinsics, and lowering shared across CPU and GPU backends |
| **MIR interpreter (opt-in source build)** | Sequential reference interpreter compiled when building from source with `--features interpreter`; omitted from official release binaries (which run on `clif-jit`) |
| **FHIR package envelope** | Portable serialized analyzed HIR package format (`faber build --target fhir`) |
| **The `faber` CLI and `fsh`** | `init`, `check`, `build`, `run`, `shell` (`fsh`), `test`, `format`, `convert`, `emit`, `doc`, `explain`, `skill`, `cost`, `library`, `corpus`, `perf`, `targets`, `doctor`, `host`, `model`, `worker`, `update`, `versions`, `uninstall` |
| **Norma** | The standard library (`norma:*`): console, files, processes, time, text, JSON, TOML, CSV, HTTP, WebSocket, TCP, crypto, SQLite (`norma:db`), math, tensors, and more |
| **Grammar and locale packs** | The formal grammar and all thirteen reader-locale packs (`en`, `la`, `ar`, `de`, `es`, `fr`, `hi`, `pt-BR`, `ru`, `th-TH`, `vi`, `zh-Hans`, `zh-Hant`) |
| **Corpus** | Verified runnable and reject programs with inline `+++` expectation sections, and the suites that check them |
| **Embedded agent skills** | Eight skills shipped inside the binary (`faber skill list`): `faber`, `canonical-faber`, `faber-collections`, `faber-errors`, `faber-kernels`, `faber-norma`, `faber-packages`, and `faber-types` |
| **Documentation** | This site, its Markdown sources, and the generator that renders it |

## What is not in the public source {#what-is-closed}

The official `faber` release also carries code generators and device runtimes
that are not part of the public source: Rust, Go, TypeScript, Swift, Python,
Haskell, WebAssembly, StableHLO, S-expression, and the GPU backends (Metal,
CUDA/PTX, AMD/HIP, WGSL). Installing a release, not building the public tree,
is the way to get every target. See the
[target matrix](/toolchain/target-matrix.html) for what each target covers.

## Public repositories {#public-repositories}

Everything below lives under the [faberlang](https://github.com/faberlang)
organisation. Each repository's README states its own status and licence.

| Repository | Description |
|---|---|
| [faber](https://github.com/faberlang/faber) | The open-source core: compiler front end, Cranelift/C codegens, kernel IR, standard library, grammar, locale packs |
| [releases](https://github.com/faberlang/releases) | Tagged CLI release assets and prebuilt archives |
| [gradus](https://github.com/faberlang/gradus) | Autograd and ML library: gradients, loss, optimizers, NN primitives, training |
| [proof](https://github.com/faberlang/proof) | Real-world Faber benchmarks, simulations, inference/training workloads, and whitepaper |
| [demos](https://github.com/faberlang/demos) | Standalone example applications and interactive demos in Faber |
| [triga](https://github.com/faberlang/triga) | Graphics and geometry library |
| [tela](https://github.com/faberlang/tela) | UI and view library |
| [tree-sitter-faber](https://github.com/faberlang/tree-sitter-faber) | Tree-sitter grammar and editor packaging for syntax highlighting |
| [faberlang.dev](https://github.com/faberlang/faberlang.dev) | This website |

Three archived repositories are kept for history: `faber-1.x` held Faber 1.0 to
1.12 (its version tags were carried into `faber`, so a project pinned to a 1.x
tag keeps resolving), and `norma` and `hosts` are superseded. The standard
library now lives in `faber` under `lib/norma`.

## Reporting issues {#reporting-issues}

GitHub Issues is the fastest way to reach the project. The repositories do not
take outside pull requests.

| Problem | Where to report |
|---|---|
| Compiler or CLI behaviour (bugs, diagnostics, crashes) | [faberlang/faber · Issues](https://github.com/faberlang/faber/issues) |
| Standard library | [faberlang/faber · Issues](https://github.com/faberlang/faber/issues) |
| Documentation or website problems | [faberlang/faberlang.dev · Issues](https://github.com/faberlang/faberlang.dev/issues) |
| A library or tool | The matching repository above |

Include the `faber` version and a minimal reproducing package.

## Maintainer {#maintainer}

Faber is designed and maintained by **Ian Zepp**.

| | |
|---|---|
| **Email** | [ian.zepp@protonmail.com](mailto:ian.zepp@protonmail.com) |
| **X / Twitter** | [@faberlang](https://x.com/faberlang) |
| **GitHub** | [github.com/faberlang](https://github.com/faberlang) |

For anything reproducible — a bug, a broken page, a package that will not
build — an issue on the owning repository will get a faster and more useful
answer than email, because it lands next to the code and stays searchable for
whoever hits it next.
