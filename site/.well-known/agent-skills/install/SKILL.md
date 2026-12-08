---
name: "install"
description: "Install and verify the current Faber CLI release (faber and fsh) for macOS arm64 or Linux x64."
---

# Install Faber CLI

## Use this skill when

- you need a working `faber` (and `fsh`) binary on `PATH`
- you are verifying a release archive or checksum
- a human gave you https://faberlang.dev/install.md or asked you to install Faber

## Current release

- **Version:** 1.34.0
- **Tag:** `faber-v1.34.0`
- **Published:** 2026-12-08
- **Release page:** https://github.com/faberlang/releases/releases/tag/faber-v1.34.0
- **License:** MIT OR Apache-2.0

## Archives

| Platform | Archive | Checksum |
|---|---|---|
| macOS arm64 | https://github.com/faberlang/releases/releases/download/faber-v1.34.0/faber-v1.34.0-aarch64-apple-darwin.tar.gz | https://github.com/faberlang/releases/releases/download/faber-v1.34.0/faber-v1.34.0-aarch64-apple-darwin.tar.gz.sha256 |
| Linux x64 | https://github.com/faberlang/releases/releases/download/faber-v1.34.0/faber-v1.34.0-x86_64-unknown-linux-gnu.tar.gz | https://github.com/faberlang/releases/releases/download/faber-v1.34.0/faber-v1.34.0-x86_64-unknown-linux-gnu.tar.gz.sha256 |

The archive ships one file, `bin/faber`; all thirteen reader packs, the
embedded skills and corpus, and the Norma standard library are built into the
binary. These are the only two archives published. On any other platform, stop
and tell the human.

## Procedure

Install with the official installer. It downloads the archive for your
platform, verifies the checksum, and installs a versioned `faber-<version>`
binary alongside both the `faber` link (managed by `faber update` and
`faber versions`) and the `fsh -> faber` script-runner symlink:

```bash
curl -fsSL https://raw.githubusercontent.com/faberlang/faber/4d2996b85b6667dc6f27c67eba90667b49c4f5f7/install.sh \
  | sh -s -- --version 1.34.0
export PATH="$HOME/.faber/bin:$PATH"
faber --version
faber explain E0877
```

`faber --version` prints the CLI version and `faber explain E0877` (or
`faber explain fn`) prints a reference entry. If `faber` is not found,
`~/.faber/bin` is not on `PATH`; add the `export` line to your shell profile.
Pass `--prefix <DIR>` to the installer (`sh -s -- --prefix <DIR>`) to install
somewhere else.

### Other install channels

Prebuilt binaries are also distributed through:

- **Homebrew** (macOS Apple silicon / Linux x64): `brew install faberlang/tap/faber`
- **npm** (exposes `faber` and `fsh`): `npx faberlang --version` or `npm install -g faberlang`
- **PyPI**: `uvx faberlang --version`
- **Cargo binstall**: `cargo binstall faber`

### Manual install

Use this when you cannot pipe the installer to a shell. It produces the same
layout: a versioned `faber-<version>` binary, a `faber` link, and an
`fsh -> faber` symlink beside it. A bare `faber` binary copied onto `PATH` also
runs, but `faber update` and `faber versions` cannot manage it.

1. Detect platform (Darwin arm64 vs Linux x86_64).
2. Download the matching `.tar.gz` and `.sha256`.
3. Verify the checksum by comparing the first hash field from the `.sha256` file to the local archive hash. The published checksum line may name the original build path.
4. Extract, then install `bin/faber` as `faber-<version>` with `faber` and `fsh` symlinks.
5. Run `faber --version` and `faber explain E0877`.
6. Prove it with a first program check (below).

### macOS arm64

```bash
curl -fsSL -o faber.tgz \
  https://github.com/faberlang/releases/releases/download/faber-v1.34.0/faber-v1.34.0-aarch64-apple-darwin.tar.gz
curl -fsSL -o faber.tgz.sha256 \
  https://github.com/faberlang/releases/releases/download/faber-v1.34.0/faber-v1.34.0-aarch64-apple-darwin.tar.gz.sha256
expected=$(awk '{print $1}' faber.tgz.sha256)
actual=$(shasum -a 256 faber.tgz | awk '{print $1}')
test "$actual" = "$expected"
tar -xzf faber.tgz
version=$(bin/faber --version | awk '{print $2}')
mkdir -p "$HOME/.faber/bin"
mv bin/faber "$HOME/.faber/bin/faber-$version"
ln -sf "faber-$version" "$HOME/.faber/bin/faber"
ln -sf "faber" "$HOME/.faber/bin/fsh"
export PATH="$HOME/.faber/bin:$PATH"
faber --version
```

### Linux x64

```bash
curl -fsSL -o faber.tgz \
  https://github.com/faberlang/releases/releases/download/faber-v1.34.0/faber-v1.34.0-x86_64-unknown-linux-gnu.tar.gz
curl -fsSL -o faber.tgz.sha256 \
  https://github.com/faberlang/releases/releases/download/faber-v1.34.0/faber-v1.34.0-x86_64-unknown-linux-gnu.tar.gz.sha256
expected=$(awk '{print $1}' faber.tgz.sha256)
actual=$(sha256sum faber.tgz | awk '{print $1}')
test "$actual" = "$expected"
tar -xzf faber.tgz
version=$(bin/faber --version | awk '{print $2}')
mkdir -p "$HOME/.faber/bin"
mv bin/faber "$HOME/.faber/bin/faber-$version"
ln -sf "faber-$version" "$HOME/.faber/bin/faber"
ln -sf "faber" "$HOME/.faber/bin/fsh"
export PATH="$HOME/.faber/bin:$PATH"
faber --version
```

## First program check

With the CLI on `PATH`, write a small program to a temporary file, type-check
it, and run it on the Cranelift JIT. `norma:*` resolves from the Norma library
embedded in the binary, so this needs no other download.

```bash
tmp=$(mktemp -d)
cat << 'EOF' > "$tmp/hello.fab"
import from "norma:console"

main {
    console.print("Hello, world!")
}
EOF
faber check "$tmp/hello.fab"
faber run "$tmp/hello.fab"
```

You can also evaluate an inline program directly through `fsh` (`faber shell`) on the
Cranelift JIT (Faber is semicolon-free, so separate lines with `\n`):

```bash
fsh -e $'import from "norma:console"\nmain { console.print("Hello, world!") }'
```

`faber run` prints `Hello, world!`. The install is done when `faber --version`
prints and both commands pass.

## Next steps for LLM agents

Once installed, read the version-matched docs embedded in the binary before
writing code:

```bash
faber skill list
faber skill read faber
faber doc norma
faber corpus search <words>
```

For a real package (manifest, dependencies, `--library-home`), use the
`packages` skill.

## Notes

- **Cranelift JIT vs. MIR interpreter:** Official release binaries execute `faber run`, `faber test`, and `fsh` (`faber shell`) on the **Cranelift JIT (`clif-jit`)** and omit the MIR interpreter. `--device interpreter`, `faber repl`, and `faber -c` require a source build with `--features interpreter`; on release binaries, use `fsh -c` or `fsh -e` for inline snippets.
- Prefer prebuilts. Building from https://github.com/faberlang/faber (`cargo build --release -p faber`) gives the open-source compiler front end and MIR runner (add `--features interpreter` if you need the interpreter or `repl`). The release binaries also include the Cranelift JIT and target code generators.
- Write the verify commands as shown. Do not run the archive's contents before the checksum passes.
- After install, use `faber skill read faber` or fetch https://faberlang.dev/agents/index.md and follow only the links that page names.

## Related

- https://faberlang.dev/install.md
- https://faberlang.dev/agents/index.md
- skill: `language`
- skill: `packages`
