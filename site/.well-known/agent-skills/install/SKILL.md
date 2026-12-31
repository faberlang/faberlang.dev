---
name: "install"
description: "Install and verify the current Faber CLI release (faber and fsh) for macOS arm64, Linux x64, or Windows x64."
---

# Install Faber CLI

## Use this skill when

- you need a working `faber` (and `fsh`) binary on `PATH`
- you are verifying a release archive or checksum
- a human gave you https://faberlang.org/install.md or asked you to install Faber

## Current release

- **Version:** 1.45.0
- **Tag:** `faber-v1.45.0`
- **Published:** 2026-12-30
- **Release page:** https://github.com/faberlang/releases/releases/tag/faber-v1.45.0
- **License:** MIT OR Apache-2.0

## Archives

| Platform | Archive | Checksum |
|---|---|---|
| macOS arm64 | https://github.com/faberlang/releases/releases/download/faber-v1.45.0/faber-v1.45.0-aarch64-apple-darwin.tar.gz | https://github.com/faberlang/releases/releases/download/faber-v1.45.0/faber-v1.45.0-aarch64-apple-darwin.tar.gz.sha256 |
| Linux x64 | https://github.com/faberlang/releases/releases/download/faber-v1.45.0/faber-v1.45.0-x86_64-unknown-linux-gnu.tar.gz | https://github.com/faberlang/releases/releases/download/faber-v1.45.0/faber-v1.45.0-x86_64-unknown-linux-gnu.tar.gz.sha256 |
| Windows x64 | https://github.com/faberlang/releases/releases/download/faber-v1.45.0/faber-v1.45.0-x86_64-pc-windows-msvc.tar.gz | https://github.com/faberlang/releases/releases/download/faber-v1.45.0/faber-v1.45.0-x86_64-pc-windows-msvc.tar.gz.sha256 |

The archive ships `bin/faber` (`bin\faber.exe` on Windows); all fourteen reader packs, the embedded skills
and reference corpus, built-in `faber lsp` / `faber mcp serve`, and the Norma
standard library are built into the binary. These are the only three platforms
published (macOS arm64, Linux x64, Windows x64). On any other platform, stop and tell the human.

## Procedure

Prefer a package manager when available:

### Homebrew (recommended on macOS arm64 and Linux x64)

Installs `faber`, `fsh`, and the matching `faber-device-runtime`:

```bash
brew install faberlang/tap/faber
faber --version
faber explain E0877
```

### npm / npx

Exposes `faber` and `fsh`:

```bash
npx faberlang --version
npm install -g faberlang
faber --version
```

### uv / PyPI

Exposes `faberlang` and `fsh`:

```bash
uvx faberlang --version
uv tool install faberlang
faberlang --version
```

### PowerShell (Windows x64)

```powershell
irm https://raw.githubusercontent.com/faberlang/faber/main/install.ps1 | iex
faber --version
```

### Shell installer (backup)

When no package manager is available on macOS or Linux, run the official shell
installer. It downloads the latest release for your platform, verifies SHA-256,
and installs `faber` and `fsh` into `~/.faber/`. It also attempts to install
the matching `faber-device-runtime` when available:

```bash
curl -fsSL https://raw.githubusercontent.com/faberlang/faber/main/install.sh | sh
export PATH="$HOME/.faber/bin:$PATH"
faber --version
faber explain E0877
```

Pass `--version <X.Y.Z>` or `--prefix <DIR>` to `sh -s -- ...` to pin a
version or pick a custom directory.

### Optional external emitters & device runtime

The compiler includes host and GPU emitters. To inspect available targets,
sync optional emitter plugins, or verify your toolchain:

```bash
faber targets
faber update --with-emitters all
# Or install a single plugin:
faber library install @faberlang/faber-emit-metal
faber doctor
```

### Manual install

Use this when you cannot pipe the installer to a shell. On macOS/Linux it
produces a versioned `faber-<version>` binary with `faber` and `fsh -> faber`
symlinks beside it; on Windows it produces a versioned `faber-<version>.exe`
beside `faber.exe` and `fsh.exe` copies (symlinks there need Developer Mode or
an administrator shell). A bare `faber` binary copied onto `PATH` also runs,
but `faber update` and `faber versions` cannot manage it.

1. Detect platform (Darwin arm64, Linux x86_64, or Windows x64). On Windows prefer `install.ps1` above; use the Windows manual block below only when you cannot pipe it to a shell.
2. Download the matching `.tar.gz` and `.sha256`.
3. Verify the checksum by comparing the first hash field from the `.sha256` file to the local archive hash. The published checksum line may name the original build path.
4. Extract, then install `bin/faber` as `faber-<version>` (`bin\faber.exe` as `faber-<version>.exe` on Windows), with a `faber` link and an `fsh` link beside it — symlinks on macOS/Linux, copies on Windows.
5. Run `faber --version` and `faber explain E0877`.
6. Prove it with a first program check (below).

### macOS arm64

```bash
curl -fsSL -o faber.tgz \
  https://github.com/faberlang/releases/releases/download/faber-v1.45.0/faber-v1.45.0-aarch64-apple-darwin.tar.gz
curl -fsSL -o faber.tgz.sha256 \
  https://github.com/faberlang/releases/releases/download/faber-v1.45.0/faber-v1.45.0-aarch64-apple-darwin.tar.gz.sha256
expected=$(awk '{print $1}' faber.tgz.sha256)
actual=$(shasum -a 256 faber.tgz | awk '{print $1}')
test -n "$expected" && test "$actual" = "$expected" || { echo "SHA-256 mismatch" >&2; exit 1; }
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
  https://github.com/faberlang/releases/releases/download/faber-v1.45.0/faber-v1.45.0-x86_64-unknown-linux-gnu.tar.gz
curl -fsSL -o faber.tgz.sha256 \
  https://github.com/faberlang/releases/releases/download/faber-v1.45.0/faber-v1.45.0-x86_64-unknown-linux-gnu.tar.gz.sha256
expected=$(awk '{print $1}' faber.tgz.sha256)
actual=$(sha256sum faber.tgz | awk '{print $1}')
test -n "$expected" && test "$actual" = "$expected" || { echo "SHA-256 mismatch" >&2; exit 1; }
tar -xzf faber.tgz
version=$(bin/faber --version | awk '{print $2}')
mkdir -p "$HOME/.faber/bin"
mv bin/faber "$HOME/.faber/bin/faber-$version"
ln -sf "faber-$version" "$HOME/.faber/bin/faber"
ln -sf "faber" "$HOME/.faber/bin/fsh"
export PATH="$HOME/.faber/bin:$PATH"
faber --version
```

### Windows x64

In PowerShell 5.1 or later (`tar.exe` ships with Windows 10 and later):

```powershell
Invoke-WebRequest -UseBasicParsing -Uri https://github.com/faberlang/releases/releases/download/faber-v1.45.0/faber-v1.45.0-x86_64-pc-windows-msvc.tar.gz -OutFile faber.tgz
Invoke-WebRequest -UseBasicParsing -Uri https://github.com/faberlang/releases/releases/download/faber-v1.45.0/faber-v1.45.0-x86_64-pc-windows-msvc.tar.gz.sha256 -OutFile faber.tgz.sha256
$expected = ((Get-Content faber.tgz.sha256 -Raw).Trim() -split '\s+')[0].ToLowerInvariant()
$actual = (Get-FileHash faber.tgz -Algorithm SHA256).Hash.ToLowerInvariant()
if ($actual -ne $expected) { throw "SHA-256 mismatch for faber.tgz (expected $expected, got $actual)" }
tar.exe -xzf faber.tgz
if ($LASTEXITCODE -ne 0) { throw "tar.exe failed extracting faber.tgz" }
$version = if ((& .\bin\faber.exe --version) -match '(\d+\.\d+\.\d+)') { $Matches[1] } else { throw "could not parse faber --version output" }
$binDir = Join-Path (Join-Path $HOME ".faber") "bin"
New-Item -ItemType Directory -Path $binDir -Force | Out-Null
Copy-Item .\bin\faber.exe (Join-Path $binDir "faber-$version.exe") -Force
Copy-Item (Join-Path $binDir "faber-$version.exe") (Join-Path $binDir "faber.exe") -Force
Copy-Item (Join-Path $binDir "faber-$version.exe") (Join-Path $binDir "fsh.exe") -Force
$userPath = [Environment]::GetEnvironmentVariable("Path", "User")
$pathEntries = @($userPath -split ";" | Where-Object { $_ })
if ($pathEntries -notcontains $binDir) {
    $newUserPath = if ($userPath) { "$binDir;$userPath" } else { $binDir }
    [Environment]::SetEnvironmentVariable("Path", $newUserPath, "User")
}
$env:Path = "$binDir;$env:Path"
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

In Bash, you can also evaluate an inline program directly through `fsh` (`faber shell`)
on the Cranelift JIT (Faber is semicolon-free, so separate lines with `\n`):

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
- Prefer prebuilts. Building from https://github.com/faberlang/faber (`cargo build --release --locked -p faber`) builds the open-source compiler, Cranelift JIT/AOT, AIR/KIR lowering, Norma stdlib, and LSP/MCP servers (add `--features interpreter` if you need the MIR interpreter or `repl`). External emitter plugins and `faber-device-runtime` are distributed through `faberlang/releases`.
- Write the verify commands as shown. Do not run the archive's contents before the checksum passes.
- After install, use `faber skill read faber` or fetch https://faberlang.org/agents/index.md and follow only the links that page names.

## Related

- https://faberlang.org/install.md
- https://faberlang.org/agents/index.md
- skill: `language`
- skill: `packages`
