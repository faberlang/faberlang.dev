+++
title = "Start"
section = "start"
order = 0
sources = []
+++

Faber Romanus is written by models, so you install it by handing your model a link.
To do it yourself instead, see [Without a model](#without-a-model).

::agent-pass::

## What your model does {#what-your-model-does}

1. Reads the lobby file at that link, which says what Faber is and where each step lives.
2. Downloads the current release for your machine and verifies its checksum.
3. Installs the `faber` command.
4. Writes a small hello program and runs `faber check` on it.

All of this happens on your own machine, and your model tells you when the
check passes.

## Then ask it for something {#then-ask}

Once the check passes, talk to your model the way you would to a colleague.
Each prompt below has a copy button.

Write a program and have it explained:

```text prompt
Write a small Faber program that prints the first ten square numbers. Check it with faber check, run it with faber run, then explain each line to me.
```

Bring in code you already have:

```text prompt
Here is a function I already have: <paste it here>. Translate it into Faber, check it, then build it for Rust with faber build -t rust and tell me what changed.
```

Read it in another language:

```text prompt
Make a copy of the hello program spelled in Thai with faber convert --to th-TH. Check the copy, then show me both versions side by side.
```

See what a compiler error says:

```text prompt
Break the hello program on purpose by giving a value the wrong type. Run faber check, read me the diagnostic, and use faber explain on its code so I can see what it means.
```

## Without a model {#without-a-model}

You can also install and run Faber yourself. Prebuilt releases exist for macOS
on Apple silicon and Linux on x86-64.

Install with the shell installer (verifies checksums and puts `faber` and the
`fsh` script-runner symlink in `~/.faber/bin`):

```bash
curl -fsSL https://raw.githubusercontent.com/faberlang/faber/main/install.sh | sh
export PATH="$HOME/.faber/bin:$PATH"
faber --version
```

Or install through a package manager:

```bash
brew install faberlang/tap/faber   # Homebrew (macOS / Linux)
npx faberlang --version            # npm (no global install)
uvx faberlang --version            # PyPI / uv
cargo binstall faber               # Cargo prebuilt binary
```

Add the `export` line to your shell profile if you used the shell installer.
Then scaffold a package with `faber init`, or write a single file, check it,
and run it:

```bash
printf 'import from "norma:console"\n\nmain {\n    console.print("Hello, world!")\n}\n' > hello.fab
faber check hello.fab
faber run hello.fab
```

`faber run` executes on the built-in Cranelift JIT and prints `Hello, world!`.
For quick one-liners and executable scripts without creating a package, use the
`fsh` symlink (`faber shell`):

```bash
fsh -c 'assert 6 * 7 ≡ 42'
fsh -e $'import from "norma:console"\nmain { console.print("Hello from fsh!") }'
```

Build a native binary directly with `faber build` — the default backend is
native Cranelift (`clif`), which needs no Rust toolchain:

```bash
faber build hello.fab
```

To inspect generated code for another backend, print it with `faber emit`:

```bash
faber emit --target go hello.fab
faber emit --target ts hello.fab
```

`faber build -t rust hello.fab` builds a Cargo package and requires Cargo and a
current stable Rust toolchain (`rustup update`). Other everyday commands:

- `faber init [dir]` — scaffold a package (`faber.toml` and `src/main.fab`)
- `faber test [path]` — run test cases on the Cranelift JIT
- `faber skill list` — list the embedded agent skills (`faber skill read <name>`)
- `faber doc norma` — list standard-library modules (`faber doc norma:<module>` for signatures)
- `faber cost <path>` — report static runtime-cost classes
- `faber run --device cpu|metal|cuda|amd` — run `@ kernel` / `kernel` compute on a chosen device
- `faber explain <term|code>` — explain any keyword, glyph, built-in type, or diagnostic code

## Read along {#read-along}

You do not need to write Faber to read it. These pages show what your model
writes and why it looks the way it does.

- [Language overview](/language/overview.html): one real program, what the language gives you, and where it compiles.
- [Cheat sheet](/cheatsheet/): short examples of how Faber is written, and the `faber` commands, one page per topic.
- [Terms A–Z](/corpus/az.html): every keyword and term, with examples.
- [Reader locales](/language/reader-locales.html): the same program in thirteen language surfaces.
