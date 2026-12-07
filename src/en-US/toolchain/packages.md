+++
title = "Packages and faber.toml"
section = "toolchain"
order = 3
sources = [
  "radix/crates/radix-program/src/manifest.rs",
  "radix/crates/faber/src/package/manifest.rs",
  "radix/crates/faber/src/commands/init.rs",
]
+++

A Faber package is a directory anchored by a `faber.toml` manifest. The `faber`
CLI handles package discovery, manifest validation, embedded standard library
resolution, and local library-home lookup directly — there is no separate
package tool to install.

## Creating a package {#overview}

`faber init` scaffolds a minimal binary package on the English default reader
surface:

```bash
faber init demo
```

It writes three files:

- `demo/faber.toml` — the package manifest (defaulting to edition `balbus`)
- `demo/src/main.fab` — the entry module importing `norma:console`
- `demo/src/main.proba` — a starter test file discovered by `faber test`

`demo/faber.toml`:

```toml
[package]
name = "demo"
version = "0.1.0"
edition = "balbus"

[paths]
source = "src"
entry = "main.fab"

[build]
kind = "bin"
```

`demo/src/main.fab`:

```faber locale=en
import from "norma:console"

main {
    console.print("Hello, world!")
}
```

`demo/src/main.proba`:

```text
test "starter" {
    assert 1 ≡ 1
}
```

`faber init` with no path initializes the current directory (`.`) using
`faber-package` as the placeholder package name. It refuses to overwrite
existing `faber.toml` or `src/main.fab` files.

## Editions {#editions}

Faber uses named, explicitly ordered language editions (named after Roman
surveyors) rather than calendar years:

| Edition | Era | Role |
|---|---|---|
| `balbus` | Faber 1.x (default) | Discovery era; active default when omitted in `faber.toml` or frontmatter |
| `hyginus` | Faber 2.0 | Stabilized era; retires deprecated spellings, legacy glyphs, `@ radix` heads, and legacy `@ kernel fn` heads |

Editions govern frontend surface and semantic rules (lexing, parsing, semantic
analysis) only. MIR, KIR, and all codegen backends are edition-agnostic, so
packages compiled under different editions interoperate cleanly at the canonical
HIR boundary.

You can test a package under another edition without editing `faber.toml` using
`faber check --edition hyginus`, or upgrade source automatically with
`faber migrate --to-edition hyginus --write`.

## Package manifest (`faber.toml`) {#manifest}

Every table in `faber.toml` uses strict schema validation: unknown keys are
rejected (exit status `78`) rather than silently ignored. Only `[package]` is
required; all other tables are optional and carry explicit defaults.

### `[package]`

Package identity used for artifact naming, generated metadata, and edition
selection:

| Key | Type | Notes |
|---|---|---|
| `name` | string (required) | Non-empty ASCII letters, digits, `_`, and `-` |
| `version` | string | Package version (default `"0.1.0"`) |
| `edition` | string | Faber edition: `"balbus"` (default) or `"hyginus"` |

### `[paths]` and `[paths.templates]`

Source layout, library-home override, and named template import mounts:

```toml
[paths]
source = "src"
entry = "main.fab"
library_home = ".."

[paths.templates]
common = "../shared/common"
```

| Key | Type | Notes |
|---|---|---|
| `source` | string | Source root relative to manifest: `"src"` (default) or `"."` |
| `entry` | string | Entry module path relative to `source`; required when `build.kind = "bin"` |
| `library_home` | string | Relative directory holding sibling provider checkouts (e.g. `<home>/gradus/src`, `<home>/triga/src`, `<home>/tela/src`). Overridden by CLI `--library-home` |
| `[paths.templates]` | table | Maps `name = "relative/path"` so source can import `"§name/module"` |

### `[library]`

Required when `[build] kind = "lib"`. Declares the provider prefix used by
downstream `provider:module` imports:

```toml
[library]
provider = "gradus"
```

### `[build]`

Build kind and target declarations:

| Key | Type | Notes |
|---|---|---|
| `kind` | string | `"bin"` (default, executable package) or `"lib"` (source library) |
| `target` | string | Optional default compilation target for `faber build` and `faber check` (without it, `faber build` defaults to `clif`) |
| `targets` | list of strings | Required non-empty for `kind = "lib"`, must be empty for `kind = "bin"`; lists targets the library supports |
| `rust_field_names` | string | Generated Rust struct-field spelling policy: `"preserve"` (default) or `"snake_case"` |

### `[locale]` (alias `[reader]`)

Package-wide reader locale defaults. `[locale]` is canonical; `[reader]` is
accepted as a compatibility alias. This sets the **code surface** locale for
source files in the package, independent of `--diagnostics-locale`:

```toml
[locale]
locale = "en"
# pack = "locale/custom.toml"   # optional package-local reader pack override
```

### `[device]`

Kernel execution policy, device defaults, and optional device-image inputs:

```toml
[device]
device = "auto"          # auto | interpreter | cpu | metal | cuda | amd
providers = "auto"       # auto | none (native routine providers vs KIR-only)
threads = 4              # CPU device worker count (valid when device is omitted or "cpu")
safe = false             # force all kernels to default safety tier
deterministic = false    # forbid FMA contraction and reduction reordering
# stream_chunk_bytes = 67108864
# cuda_libdevice = "..."
# amd_device_libs = "/opt/rocm/amdgcn/bitcode"
```

| Key | Type | Notes |
|---|---|---|
| `device` | string | Default device selection (`"auto"`, `"interpreter"`, `"cpu"`, `"metal"`, `"cuda"`, `"amd"`). CLI `--device` takes precedence |
| `providers` | string | `"auto"` (allow native routines when supported) or `"none"` (KIR implementations only) |
| `inputs` | table | Flat row-major host input buffers keyed by buffer name (`inputs.<name> = [...]`) |
| `threads` | integer | Worker count for `--device cpu` and emitted host targets (`--threads` wins) |
| `safe` | bool | Force every kernel to the default safety tier (ORed with `--safe`) |
| `deterministic` | bool | Enforce deterministic floating-point evaluation per target (ORed with `--deterministic`) |
| `stream_chunk_bytes` | integer | Maximum host/device transfer chunk size in bytes |
| `cuda_libdevice` | string | Optional explicit CUDA math bitcode path |
| `amd_device_libs` | string | Optional explicit ROCm device-library bitcode directory (overrides `ROCM_PATH`) |

### `[target.<name>]`

Per-target build overrides and native binding metadata, keyed by a canonical
target name (for example `[target.rust]`, `[target.go]`, `[target.ts]`):

| Key | Type | Notes |
|---|---|---|
| `bindings` | string | Relative path to a library's target binding manifest (verified by `faber library verify`) |
| `host` | string | Rust runtime host policy (`"native"` links against the native host runtime) |
| `dependencies` | table | Target-specific dependency pins (e.g. `[target.rust.dependencies]`) |
| `build` / `run` | list of strings | Replace the backend recipe's build or run command line |
| `compiler_options` | table | Override keys in the target compiler recipe |
| `flags` | list of strings | Extra tool flags inserted into the recipe's `{flags}` slot |
| `tags` | list of strings | Build tags (e.g. `-tags` for Go) |
| `os` / `arch` | string | Target OS / architecture environment overrides for the build tool |

### `[format]`

Formatting policy for `faber format`:

```toml
[format]
width = 100   # opt-in line wrap width in display columns (CLI --width wins)
```

Without `[format] width` or `--width`, canonical output is not line-wrapped.

### `[check]`

Advisory complexity budgets for `faber check` (kebab-case keys; CLI flags win):

```toml
[check]
complexity-budget = 25
kernel-complexity-budget = 40
```

### `[diagnostics]`

Package-level diagnostic severity overrides mapping named groups (`deprecated`,
`future-incompat`, `perf`, `style`, `all`) or flat catalog codes (`W0064`,
`I0010`, …) to `"allow"`, `"warn"`, or `"deny"`:

```toml
[diagnostics]
deprecated = "warn"
W0064 = "deny"
```

### `[dispatch]`

Explicit additions to native host runtime providers (valid when
`[build] target = "rust"`):

```toml
[dispatch]
providers = ["fs", "http"]
```

### `[product]`

Browser application packaging recipe (separate from compiler targets; used with
TypeScript controllers and libraries such as [Tela](/libraries/tela.html) and
[Triga](/libraries/triga.html)):

```toml
[product]
kind = "browser-app"
emit = "typescript"
out = "dist"
templates = "pages"
styles = "styles"
public = "public"
assets_manifest = "assets.json"
controllers_json = "controllers.json"

[product.shaders]
source = "shaders"   # copies precompiled kernel.wgsl + reflection.json into out/generated/

[product.wasm]
source = "wasm"      # copies prebuilt .wasm modules into out/generated/wasm/
```

### `[dependencies]`

Direct dependency version pins (`name = "version"`):

```toml
[dependencies]
gradus = "0.1.0"
```

## Library resolution and `--library-home` {#library-resolution}

Imports use `provider:module` specifiers (such as `"norma:console"`,
`"norma:fs"`, `"gradus:tensor"`, `"triga:mesh"`, or `"tela:page"`). Resolution
follows one deterministic precedence order across `check`, `build`, `run`,
`shell`, `test`, `format`, `convert`, `doc`, `cost`, `migrate`, `corpus`, and
`perf`:

1. **CLI `--library-home <DIR>`** — parent directory containing library
   checkouts (`<DIR>/gradus/src`, `<DIR>/triga/src`, `<DIR>/tela/src`, …).
2. **Manifest `[paths] library_home`** — relative to the nearest `faber.toml`.
3. **Embedded `norma:*`** — for `norma:*` imports, if no `norma/` checkout is
   present in the resolved library home, `faber` automatically serves the
   version-matched Norma standard library embedded inside the binary.

Inspect what your workspace resolves to with `faber doctor`:

```bash
faber doctor
faber doctor --library-home /path/to/libraries
faber library check gradus
faber library verify -t wgsl-text
```

`faber doctor` prints the resolved library home, how it was selected, and the
availability of `norma` and each sibling provider library on disk.
